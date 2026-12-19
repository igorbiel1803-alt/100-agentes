#!/usr/bin/env python3
"""Validação estrutural da Central de 100 Agentes antes de publicar."""
import json
import re
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class MarkupCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.ids = set()
        self.duplicates = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "h1":
            self.h1 += 1
        element_id = attrs.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.append(element_id)
            self.ids.add(element_id)

def require(condition, message):
    if not condition:
        raise SystemExit("VALIDATION FAILED: " + message)

catalog = json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))
ids = [item.get("id") for item in catalog]
require(len(catalog) == 100, f"expected 100 agents, found {len(catalog)}")
require(sorted(ids) == list(range(1, 101)), "agent IDs must be unique and cover 1..100")
require(len({item.get("name") for item in catalog}) == 100, "agent names must be unique")
for agent in catalog:
    for field in ("name", "department", "mission", "system_prompt", "operating_instruction"):
        require(bool(agent.get(field)), f"agent #{agent.get('id')} missing {field}")
    require(agent.get("operating_contract_version") == "2026.12-ultra-premium",
            f"agent #{agent['id']} missing master operating contract")
director = next(agent for agent in catalog if agent["id"] == 100)
require("Diretor-geral" in director["name"], "agent #100 must remain the general director")

for source in ("agent_runtime.py", "offline_site_builder.py", "scripts/validate_generated_site.py", "scripts/run_specialist_workers.py", "scripts/generate_quality_governance_reports.py"):
    compile((ROOT / source).read_text(encoding="utf-8"), source, "exec")

html = (ROOT / "index.html").read_text(encoding="utf-8")
parser = MarkupCheck()
parser.feed(html)
require(parser.h1 == 1, f"expected one H1, found {parser.h1}")
require(not parser.duplicates, f"duplicate HTML IDs: {parser.duplicates}")
script_match = re.search(r"<script>(.*?)</script>", html, re.S | re.I)
require(bool(script_match), "panel JavaScript missing")
with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as js_file:
    js_file.write(script_match.group(1))
    js_file.flush()
    node_check = subprocess.run(["node", "--check", js_file.name], capture_output=True, text=True)
require(node_check.returncode == 0, "panel JavaScript syntax invalid: " + node_check.stderr[:1200])
require('id="project-brief"' in html and 'id="command-submit"' in html, "one-step briefing controls missing")
require("dispatch-site" in html, "secure dispatch endpoint missing")
require("turnstile" in html.lower(), "anti-abuse protection missing")
require((ROOT / "VOLUME_6_SITE_DO_VIDEO.md").is_file(), "Volume 6 standard missing")
require("VOLUME_6_SITE_DO_VIDEO.md" in html, "Volume 6 link missing from panel")
require("issues:" in (ROOT / ".github/workflows/run-agents.yml").read_text(encoding="utf-8"),
        "automatic issue trigger missing")
require((ROOT / ".github/ISSUE_TEMPLATE/site-request.yml").is_file(), "site request form missing")
require((ROOT / "scripts/run_specialist_workers.py").is_file(), "specialist worker engine missing")
require("AGENCY_PLAYBOOK.md" in html or (ROOT / "AGENCY_PLAYBOOK.md").exists(),
        "agency playbook missing")
for path in ("PREMIUM_STANDARD.md", "AGENCY_PLAYBOOK.md", "CURRICULUM.md", "README.md", "MASTER_OPERATIONS_MANUAL.md", "ERROR_BOOK.md", "MASTER_QA_CHECKLIST.md"):
    require((ROOT / path).is_file(), f"required published file missing: {path}")
print("VALIDATION PASSED: 100 agents, IDs 1–100, master prompts, governance manuals, one H1, unique IDs and terminal command.")
