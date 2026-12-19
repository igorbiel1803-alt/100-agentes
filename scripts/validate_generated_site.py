#!/usr/bin/env python3
"""Independent static QA for the generated site. No browser tests are implied."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "client-site" / "index.html"
REPORTS = ROOT / "agent-reports"
REPORTS.mkdir(exist_ok=True)

class Audit(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.images = set(), [], []
        self.duplicates, self.errors = [], []
        self.title_depth = 0
        self.title_text = []
        self.headings = []
        self.in_heading = False
        self.heading_text = []
        self.main_count = 0
        self.nav_count = 0
        self.button_count = 0
        self.labels = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids: self.duplicates.append(a["id"])
            self.ids.add(a["id"])
        if tag == "a" and a.get("href", "").startswith("#"):
            self.links.append(a["href"][1:])
        if tag == "img":
            self.images.append(a)
        if tag == "main": self.main_count += 1
        if tag == "nav": self.nav_count += 1
        if tag == "button":
            self.button_count += 1
            if not (a.get("aria-label") or a.get("aria-labelledby") or a.get("type") == "submit" or a.get("aria-controls")):
                self.errors.append("botão sem nome/acessibilidade verificável")
        if re.fullmatch(r"h[1-6]", tag):
            self.in_heading = True
            self.heading_text = []
    def handle_endtag(self, tag):
        if re.fullmatch(r"h[1-6]", tag) and self.in_heading:
            self.headings.append((tag, "".join(self.heading_text).strip()))
            self.in_heading = False
    def handle_data(self, data):
        if self.in_heading: self.heading_text.append(data)

if not SITE.is_file() or SITE.stat().st_size < 500:
    raise SystemExit("BLOQUEADO: client-site/index.html ausente ou muito pequeno.")
source = SITE.read_text(encoding="utf-8")
audit = Audit()
audit.feed(source)
checks = {
    "doctype": source.lstrip().lower().startswith("<!doctype html>"),
    "lang_pt_br": bool(re.search(r'<html[^>]+lang=["\\']pt-br["\\']', source, re.I)),
    "viewport": bool(re.search(r'<meta[^>]+name=["\\']viewport["\\']', source, re.I)),
    "title": bool(re.search(r"<title>\\s*[^<]+\\s*</title>", source, re.I)),
    "meta_description": bool(re.search(r'<meta[^>]+name=["\\']description["\\']', source, re.I)),
    "one_main": audit.main_count == 1,
    "navigation": audit.nav_count >= 1,
    "h1": sum(1 for tag, text in audit.headings if tag == "h1" and text) == 1,
    "unique_ids": not audit.duplicates,
    "internal_links_resolve": all(link in audit.ids for link in audit.links),
    "images_have_alt": all("alt" in image for image in audit.images),
    "no_unresolved_tokens": not re.search(r"@[A-Z_]{2,30}@", source),
}
failures = [name for name, passed in checks.items() if not passed]
if audit.duplicates: failures.append("IDs duplicados: " + ", ".join(audit.duplicates))
if audit.errors: failures.extend(audit.errors)
report = {
    "status": "passed" if not failures else "blocked",
    "checks": checks,
    "failures": failures,
    "site_bytes": SITE.stat().st_size,
    "browser_tests": "not_run",
    "ai_review": "not_run",
    "human_approval": "not_run",
}
(REPORTS / "generated-site-qa.json").write_text(
    json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
if failures:
    raise SystemExit("QA BLOQUEOU a prévia: " + "; ".join(failures))
(REPORTS / "site-preview-ready").write_text(
    "Aprovado somente nos critérios de QA estático automatizado. Testes de navegador, revisão por IA e aprovação humana não executados.\\n",
    encoding="utf-8"
)
print("QA estático aprovado. Testes de navegador e revisão humana continuam pendentes.")
