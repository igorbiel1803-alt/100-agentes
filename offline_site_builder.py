#!/usr/bin/env python3
"""Gera uma prévia demonstrativa local a partir do briefing, sem chamadas de IA ou rede."""
import html
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BRIEF = os.getenv("PROJECT_BRIEF", "").strip()
if not BRIEF:
    raise SystemExit("ERRO: informe um briefing para gerar a prévia.")

def project_name(brief):
    patterns = [
        r"(?im)^\s*(?:nome do negócio|nome da empresa|nome da marca|marca|empresa|nome do projeto|projeto)\s*[:=-]\s*(.+?)\s*$"
    ]
    for pattern in patterns:
        match = re.search(pattern, brief)
        if match:
            return match.group(1).strip()[:90]
    first = next((line.strip() for line in brief.splitlines() if line.strip()), "")
    return first[:90] if first else "Projeto digital"

name = project_name(BRIEF)
safe_name = html.escape(name)
safe_brief = html.escape(BRIEF)
description = html.escape("Uma primeira versão navegável estruturada a partir das informações fornecidas no briefing.")
page = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101827">
<meta name="description" content="{description}">
<title>{safe_name} | Prévia do projeto</title>
<style>
:root{{--bg:#0b1220;--panel:#121e31;--text:#f4f7fb;--muted:#aab8ca;--accent:#78e0bd;--line:#26364d}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;background:radial-gradient(ellipse at 80% 0%,#18334a 0,transparent 38%),var(--bg);color:var(--text);font:16px/1.6 Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,sans-serif}}
.wrap{{width:min(1100px,calc(100% - 40px));margin:auto}}header{{padding:22px 0;border-bottom:1px solid var(--line)}}.nav{{display:flex;justify-content:space-between;align-items:center;gap:20px}}.brand{{font-weight:800;letter-spacing:.02em}}.nav a,.button{{color:var(--bg);background:var(--accent);padding:10px 16px;border-radius:999px;text-decoration:none;font-weight:800;font-size:14px}}
.notice{{display:inline-flex;margin:26px 0 0;padding:7px 11px;border:1px solid #8b7440;border-radius:999px;color:#f4d99b;font-size:11px;font-weight:800;letter-spacing:.08em}}
.hero{{padding:82px 0 76px;max-width:850px}}.eyebrow{{color:var(--accent);font-size:12px;font-weight:800;letter-spacing:.18em;text-transform:uppercase}}h1{{font-size:clamp(42px,8vw,78px);line-height:1.02;letter-spacing:-.055em;margin:18px 0}}.lead{{font-size:clamp(18px,2.4vw,22px);color:var(--muted);max-width:700px}}.actions{{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}}.secondary{{color:var(--text);border:1px solid var(--line);padding:10px 16px;border-radius:999px;text-decoration:none;font-weight:700}}
section{{padding:34px 0 60px}}.section-head{{max-width:650px;margin-bottom:22px}}h2{{font-size:clamp(27px,4vw,40px);line-height:1.12;letter-spacing:-.035em;margin:8px 0 12px}}.muted{{color:var(--muted)}}.grid{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}}.card{{background:linear-gradient(145deg,#17263a,#101a2a);border:1px solid var(--line);border-radius:18px;padding:22px;min-height:170px}}.card strong{{display:block;font-size:18px;margin-bottom:8px}}.brief{{white-space:pre-wrap;overflow-wrap:anywhere;background:#0e1929;border:1px solid var(--line);border-radius:18px;padding:22px;color:#dce6f2}}
footer{{border-top:1px solid var(--line);padding:25px 0 38px;color:var(--muted);font-size:13px}}
@media(max-width:700px){{.wrap{{width:min(100% - 28px,1100px)}}.hero{{padding:55px 0}}.grid{{grid-template-columns:1fr}}.nav{{align-items:flex-start}}.nav a{{font-size:12px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
</style>
</head>
<body>
<header><div class="wrap nav"><div class="brand">{safe_name}</div><a href="#briefing">Ver briefing</a></div></header>
<main class="wrap">
<div class="notice">PRÉVIA AUTOMÁTICA · NÃO REVISADA POR IA</div>
<section class="hero">
<div class="eyebrow">Projeto digital em desenvolvimento</div>
<h1>{safe_name}</h1>
<p class="lead">{description}</p>
<div class="actions"><a class="button" href="#briefing">Explorar projeto</a><a class="secondary" href="#estrutura">Ver estrutura</a></div>
</section>
<section id="estrutura">
<div class="section-head"><div class="eyebrow">Estrutura inicial</div><h2>Uma base navegável para evoluir o projeto.</h2><p class="muted">Esta versão organiza o briefing em uma página responsiva. Textos comerciais, imagens, serviços, preços e contatos só devem ser adicionados quando forem confirmados.</p></div>
<div class="grid">
<article class="card"><strong>Apresentação</strong><span class="muted">Área reservada à proposta de valor e à identidade do negócio, conforme os dados confirmados.</span></article>
<article class="card"><strong>Conteúdo e serviços</strong><span class="muted">Seção preparada para inserir produtos, serviços e diferenciais reais, sem inventar informações.</span></article>
<article class="card"><strong>Contato</strong><span class="muted">Canais de atendimento serão adicionados quando os dados oficiais forem fornecidos.</span></article>
</div>
</section>
<section id="briefing"><div class="section-head"><div class="eyebrow">Fonte do conteúdo</div><h2>Briefing recebido</h2><p class="muted">O texto abaixo foi preservado para orientar a próxima etapa de implementação.</p></div><div class="brief">{safe_brief}</div></section>
</main>
<footer><div class="wrap">Prévia técnica gerada automaticamente no modo offline. Não representa aprovação de IA, teste completo de navegador ou validação de dados comerciais.</div></footer>
</body>
</html>
"""
site_dir = ROOT / "client-site"
reports_dir = ROOT / "agent-reports"
site_dir.mkdir(parents=True, exist_ok=True)
reports_dir.mkdir(parents=True, exist_ok=True)
target = site_dir / "index.html"
target.write_text(page, encoding="utf-8")
if "<!doctype html>" not in page.lower() or "<main" not in page or "</html>" not in page.lower():
    raise SystemExit("ERRO: a prévia gerada não passou na validação estrutural.")
(reports_dir / "site-preview-ready").write_text(
    "Prévia gerada por template determinístico offline. Não foi criada por IA nem aprovada pelo Diretor-geral.\n",
    encoding="utf-8",
)
(reports_dir / "offline-site-build.json").write_text(
    json.dumps({"mode":"offline_template","site":"client-site/index.html","ai_generated":False,"ai_reviewed":False,"status":"preview_ready"}, indent=2, ensure_ascii=False)+"\n",
    encoding="utf-8",
)
print(f"Prévia funcional criada: {target}")
print("Aviso: versão automática baseada no briefing; não é criação nem aprovação por IA.")
