#!/usr/bin/env python3
"""Build a useful, responsive first site from a plain-text brief without paid APIs.

This is deterministic software, not an AI-agent simulation. It only publishes
facts explicitly present in the brief and records unresolved content as pending.
"""
import html
import json
import os
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
BRIEF = os.getenv("PROJECT_BRIEF", "").strip()
if not BRIEF:
    raise SystemExit("ERRO: informe um briefing para gerar o site.")

def field(*labels):
    for label in labels:
        inline = re.search(
            r"(?im)^\s*(?:#{1,6}\s*)?" + re.escape(label) + r"\s*[:=-]\s*(.+?)\s*$",
            BRIEF,
        )
        if inline:
            return inline.group(1).strip()
        section = re.search(
            r"(?ims)^\s*#{1,6}\s*" + re.escape(label) + r"\s*\r?\n(.*?)(?=^\s*#{1,6}\s+|\Z)",
            BRIEF,
        )
        if section:
            return section.group(1).strip()
    return ""

def safe(value):
    return html.escape(value or "", quote=True)

name = field("nome do negócio", "nome da empresa", "nome da marca", "marca", "empresa", "nome do projeto", "projeto")
if not name:
    name = next((line.strip() for line in BRIEF.splitlines() if line.strip()), "Projeto")
name = name[:90]
business_type = field("ramo de atividade", "ramo", "segmento", "tipo de negócio")
city = field("cidade/região", "cidade", "região", "localização")
objective = field("objetivo principal do site", "objetivo principal", "objetivo", "meta do site")
audience = field("público-alvo", "publico-alvo", "público", "audiencia")
whatsapp_raw = field("whatsapp oficial", "whatsapp", "telefone", "contato")
instagram_raw = field("instagram oficial", "instagram", "instagram da empresa")
address = field("endereço oficial", "endereço", "endereco", "localização", "localizacao")
hours = field("horários de funcionamento", "horários", "horarios", "horário de funcionamento", "horario de funcionamento")
description = field("descrição do negócio", "descrição", "descricao", "sobre", "apresentação", "apresentacao")
if not description:
    description = ("Site oficial" + (f" de {business_type.lower()}" if business_type else "") +
                   (f" em {city}" if city else "") + ".")
if not objective:
    objective = "Apresentar informações confirmadas e facilitar o contato com o negócio."

def list_items(*labels):
    for label in labels:
        patterns = [
            r"(?ims)^\s*" + re.escape(label) + r"\s*[:=-]\s*(.*?)(?=^\s*[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^:\n]{1,45}\s*[:=-]|\Z)",
            r"(?ims)^\s*#{1,6}\s*" + re.escape(label) + r"\s*\r?\n(.*?)(?=^\s*#{1,6}\s+|\Z)",
        ]
        match = None
        for pattern in patterns:
            match = re.search(pattern, BRIEF)
            if match:
                break
        if match:
            raw = match.group(1)
            values = []
            for line in raw.splitlines():
                line = re.sub(r"^\s*(?:[-*•]|\d+[.)])\s*", "", line).strip()
                if line and not line.startswith("#"):
                    values.append(line[:180])
            if not values:
                values = [x.strip()[:180] for x in re.split(r"[;|]", raw) if x.strip()]
            return values[:9]
    return ""

items = list_items("produtos e serviços", "produtos e servicos", "serviços", "servicos", "produtos", "cardápio", "cardapio", "especialidades", "o que oferece")
if not items:
    items = list_items("diferenciais", "benefícios", "beneficios")
digits = re.sub(r"\D", "", whatsapp_raw)
whatsapp_ok = digits if digits.startswith("55") and len(digits) in (12, 13) else ""
wa_url = "https://wa.me/" + whatsapp_ok + "?text=" + quote("Olá! Gostaria de saber mais sobre " + name + ".") if whatsapp_ok else ""
instagram = instagram_raw.strip()
if instagram.startswith("@"):
    instagram = "https://instagram.com/" + instagram[1:]
elif instagram and not instagram.startswith(("https://", "http://")):
    instagram = "https://instagram.com/" + instagram.lstrip("/")
if instagram and not re.match(r"^https?://(www\.)?instagram\.com/[A-Za-z0-9_.]+/?$", instagram):
    instagram = ""

cards = "".join(
    '<article class="service-card"><span class="card-index">' + f"{i:02d}" +
    '</span><h3>' + safe(item) + '</h3></article>'
    for i, item in enumerate(items, 1)
)
if not cards:
    cards = '<article class="service-card"><span class="card-index">01</span><h3>Informações em atualização</h3><p>Os serviços e produtos serão apresentados quando forem confirmados no briefing.</p></article>'

contact_links = []
if wa_url:
    contact_links.append('<a class="button" href="' + safe(wa_url) + '" target="_blank" rel="noopener noreferrer">Conversar pelo WhatsApp</a>')
if instagram:
    contact_links.append('<a class="text-link" href="' + safe(instagram) + '" target="_blank" rel="noopener noreferrer">Instagram ↗</a>')
if address:
    contact_links.append('<p><strong>Endereço</strong><br>' + safe(address) + '</p>')
if hours:
    contact_links.append('<p><strong>Horários</strong><br>' + safe(hours) + '</p>')
if city and not address:
    contact_links.append('<p><strong>Região</strong><br>' + safe(city) + '</p>')
contact_html = "\n".join(contact_links) if contact_links else '<p>Os canais de contato serão incluídos quando os dados oficiais forem informados.</p>'

meta_description = safe((description[:150] or "Conheça " + name))
page = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#101b19">
<meta name="description" content="@META@">
<meta property="og:type" content="website">
<meta property="og:title" content="@NAME@">
<meta property="og:description" content="@META@">
<title>@NAME@ | Site oficial</title>
<style>
:root{color-scheme:dark;--bg:#101b19;--surface:#182622;--surface2:#20332d;--ink:#f3f0e8;--muted:#b6c3b8;--accent:#c5e0a5;--line:#35483f;--max:1160px}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:90px}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif}a{color:inherit}a:focus-visible,button:focus-visible{outline:3px solid var(--accent);outline-offset:4px}.wrap{width:min(var(--max),calc(100% - 48px));margin:auto}
header{position:sticky;top:0;z-index:5;background:#101b19ed;border-bottom:1px solid var(--line);backdrop-filter:blur(14px)}.nav{min-height:76px;display:flex;align-items:center;justify-content:space-between;gap:24px}.brand{font-size:19px;font-weight:850;letter-spacing:-.04em;text-decoration:none}.nav-links{display:flex;align-items:center;gap:26px}.nav-links a{text-decoration:none;color:var(--muted);font-size:14px}.nav-links a:hover{color:var(--accent)}.menu-toggle{display:none;background:none;border:1px solid var(--line);color:var(--ink);border-radius:9px;padding:9px 12px}
.hero{padding:clamp(76px,12vw,150px) 0 100px;position:relative;overflow:hidden}.hero:after{content:"";position:absolute;width:520px;height:520px;border:1px solid #8cae7930;border-radius:50%;right:-170px;top:-120px;box-shadow:0 0 0 60px #8cae7910,0 0 0 120px #8cae7908;pointer-events:none}.eyebrow{font-size:12px;font-weight:800;letter-spacing:.19em;text-transform:uppercase;color:var(--accent)}h1{max-width:900px;margin:20px 0;font-size:clamp(46px,8.5vw,104px);line-height:.98;letter-spacing:-.075em;font-weight:780}.lead{max-width:650px;color:var(--muted);font-size:clamp(18px,2.1vw,22px)}.hero-actions{display:flex;flex-wrap:wrap;align-items:center;gap:18px;margin-top:34px}.button{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:12px 20px;border-radius:4px;background:var(--accent);color:#142019;text-decoration:none;font-weight:800}.text-link{font-weight:750;text-decoration-thickness:1px;text-underline-offset:5px}.section{padding:86px 0;border-top:1px solid var(--line)}.section-head{max-width:720px;margin-bottom:34px}h2{font-size:clamp(34px,5vw,58px);line-height:1.05;letter-spacing:-.06em;margin:12px 0 16px}.muted{color:var(--muted)}.intro-grid{display:grid;grid-template-columns:1fr 1fr;gap:50px;align-items:start}.intro-copy{font-size:19px;color:var(--muted);max-width:600px}.objective{padding:24px;border:1px solid var(--line);background:var(--surface);border-radius:6px}.objective strong{display:block;color:var(--accent);font-size:12px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px}.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.service-card{min-height:190px;padding:25px;background:var(--surface);border:1px solid var(--line);border-radius:5px}.card-index{font-size:12px;color:var(--accent);letter-spacing:.12em}.service-card h3{font-size:21px;line-height:1.2;margin:32px 0 0;overflow-wrap:anywhere}.contact-panel{padding:clamp(28px,5vw,58px);background:var(--surface2);border:1px solid var(--line);border-radius:6px;display:flex;justify-content:space-between;align-items:flex-start;gap:35px}.contact-details{display:grid;gap:8px;color:var(--muted)}.contact-details p{margin:0 0 10px}.contact-actions{display:flex;flex-wrap:wrap;align-items:center;gap:20px}.foot{padding:28px 0 42px;border-top:1px solid var(--line);color:var(--muted);font-size:13px}.foot-row{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
@media(max-width:760px){.wrap{width:calc(100% - 32px)}.menu-toggle{display:block}.nav-links{display:none;position:absolute;top:76px;left:0;right:0;padding:18px 16px 24px;background:var(--bg);border-bottom:1px solid var(--line);flex-direction:column;align-items:flex-start}.nav-links.open{display:flex}.hero{padding:76px 0 70px}.hero:after{width:300px;height:300px;right:-180px;top:-30px}.intro-grid{grid-template-columns:1fr;gap:22px}.cards{grid-template-columns:1fr}.service-card{min-height:130px}.service-card h3{margin-top:18px}.section{padding:64px 0}.contact-panel{flex-direction:column}.nav-links a{padding:7px 0}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}}
</style>
</head>
<body>
<header><div class="wrap nav"><a class="brand" href="#inicio">@NAME@</a><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu">Menu</button><nav class="nav-links" id="site-menu" aria-label="Navegação principal"><a href="#sobre">Sobre</a><a href="#ofertas">O que oferecemos</a><a href="#contato">Contato</a></nav></div></header>
<main id="inicio">
<section class="hero wrap"><div class="eyebrow">Apresentação oficial</div><h1>@NAME@</h1><p class="lead">@DESCRIPTION@</p><div class="hero-actions">@HERO_ACTION@<a class="text-link" href="#ofertas">Conhecer mais ↓</a></div></section>
<section class="section" id="sobre"><div class="wrap intro-grid"><div class="section-head"><div class="eyebrow">Sobre o negócio</div><h2>Uma experiência clara, feita para você.</h2></div><div><p class="intro-copy">@DESCRIPTION@</p><div class="objective"><strong>Objetivo deste site</strong>@OBJECTIVE@</div></div></div></section>
<section class="section" id="ofertas"><div class="wrap"><div class="section-head"><div class="eyebrow">Soluções e informações</div><h2>O que oferecemos.</h2><p class="muted">Conteúdo organizado a partir dos dados fornecidos no briefing.</p></div><div class="cards">@CARDS@</div></div></section>
<section class="section" id="contato"><div class="wrap"><div class="section-head"><div class="eyebrow">Próximo passo</div><h2>Vamos conversar?</h2><p class="muted">Consulte os canais e informações oficiais disponíveis.</p></div><div class="contact-panel"><div class="contact-details">@CONTACT@</div><div class="contact-actions">@CONTACT_ACTIONS@</div></div></div></section>
</main>
<footer class="foot"><div class="wrap foot-row"><span>@NAME@</span><span>Prévia técnica gerada a partir do briefing fornecido.</span></div></footer>
<script>
const toggle=document.querySelector('.menu-toggle');const menu=document.querySelector('#site-menu');toggle.addEventListener('click',()=>{const open=toggle.getAttribute('aria-expanded')!=='true';toggle.setAttribute('aria-expanded',String(open));menu.classList.toggle('open',open)});menu.querySelectorAll('a').forEach(link=>link.addEventListener('click',()=>{toggle.setAttribute('aria-expanded','false');menu.classList.remove('open')}));
</script>
</body>
</html>
"""
hero_action = '<a class="button" href="' + safe(wa_url) + '" target="_blank" rel="noopener noreferrer">Falar no WhatsApp</a>' if wa_url else '<a class="button" href="#contato">Ver contato</a>'
contact_actions = '<a class="button" href="' + safe(wa_url) + '" target="_blank" rel="noopener noreferrer">Chamar no WhatsApp</a>' if wa_url else ""
if instagram:
    contact_actions += '<a class="text-link" href="' + safe(instagram) + '" target="_blank" rel="noopener noreferrer">Instagram ↗</a>'
replacements = {
    "@META@": meta_description, "@NAME@": safe(name), "@DESCRIPTION@": safe(description),
    "@OBJECTIVE@": safe(objective), "@CARDS@": cards, "@CONTACT@": contact_html,
    "@HERO_ACTION@": hero_action, "@CONTACT_ACTIONS@": contact_actions,
}
for key, value in replacements.items():
    page = page.replace(key, value)

site_dir = ROOT / "client-site"
reports_dir = ROOT / "agent-reports"
site_dir.mkdir(parents=True, exist_ok=True)
reports_dir.mkdir(parents=True, exist_ok=True)
(site_dir / "index.html").write_text(page, encoding="utf-8")
(report_path := reports_dir / "offline-site-build.json").write_text(
    json.dumps({
        "mode": "offline_deterministic_builder",
        "site": "client-site/index.html",
        "ai_generated": False,
        "ai_reviewed": False,
        "status": "built_pending_automated_qa",
        "business_name": name,
        "extracted_fields": {
            "business_type": bool(business_type), "objective": bool(objective),
            "audience": bool(audience), "whatsapp": bool(whatsapp_ok),
            "instagram": bool(instagram), "address": bool(address),
            "hours": bool(hours), "offer_items": len(items)
        }
    }, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8"
)
print(f"Site responsivo gerado: {site_dir / 'index.html'}")
print("Modo offline: gerador determinístico; sem IA, pesquisa externa ou aprovação humana.")
