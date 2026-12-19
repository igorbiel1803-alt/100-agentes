#!/usr/bin/env python3
"""99 deterministic specialist work units; explicitly not an LLM simulation."""
import json, re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"client-site"/"index.html"
REPORTS=ROOT/"agent-reports"
class PageAudit(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True); self.tags=Counter(); self.ids=set(); self.anchors=[]; self.images=[]; self.headings=[]; self.links=[]; self.in_heading=None; self.heading_text=[]; self.main=0; self.nav=0
 def handle_starttag(self,tag,attrs):
  self.tags[tag]+=1; a=dict(attrs)
  if a.get("id"): self.ids.add(a["id"])
  if tag=="a":
   self.links.append(a.get("href",""))
   if a.get("href","").startswith("#"): self.anchors.append(a["href"][1:])
  if tag=="img": self.images.append(a)
  if tag=="main": self.main+=1
  if tag=="nav": self.nav+=1
  if re.fullmatch(r"h[1-6]",tag): self.in_heading=tag; self.heading_text=[]
 def handle_endtag(self,tag):
  if self.in_heading==tag: self.headings.append((tag,"".join(self.heading_text).strip())); self.in_heading=None
 def handle_data(self,data):
  if self.in_heading: self.heading_text.append(data)
def main():
 catalog=json.loads((ROOT/"agents.json").read_text(encoding="utf-8"))
 brief=(REPORTS/"briefing.txt").read_text(encoding="utf-8")
 qa_path=REPORTS/"generated-site-qa.json"
 qa=json.loads(qa_path.read_text(encoding="utf-8")) if qa_path.exists() else {"status":"missing","checks":{}}
 if not SITE.exists(): raise SystemExit("Site ausente; execução de especialistas bloqueada.")
 source=SITE.read_text(encoding="utf-8"); page=PageAudit(); page.feed(source)
 css_match=re.search(r"<style>(.*?)</style>",source,re.S|re.I); css=css_match.group(1) if css_match else ""
 text_content=re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",source))
 external=[]
 for url in page.links:
  if url.startswith(("https://","http://")):
   pos=source.find(url); nearby=source[max(0,pos-180):pos+len(url)+260]
   external.append("rel=" in nearby)
 checks={
  "title":bool(re.search(r"<title>\s*[^<]+\s*</title>",source,re.I)),
  "description":bool(re.search(r'name=["\\']description["\\']',source,re.I)),
  "viewport":bool(re.search(r'name=["\\']viewport["\\']',source,re.I)),
  "one_h1":sum(1 for t,v in page.headings if t=="h1" and v)==1,
  "main":page.main==1,"navigation":page.nav>=1,
  "anchors":all(x in page.ids for x in page.anchors),
  "image_alt":all("alt" in x for x in page.images),
  "external_rel":all(external),
  "responsive":"@media" in css,
  "reduced_motion":"prefers-reduced-motion" in css,
  "focus":"focus-visible" in css or ":focus" in css,
  "no_tokens":not re.search(r"@[A-Z_]{2,30}@",source),
  "no_secret":not re.search(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})",source),
  "no_fake_payment":not re.search(r"pagamento confirmado|pagamento realizado",text_content,re.I),
  "briefing":bool(brief.strip()),"static_qa":qa.get("status")=="passed"
 }
 departments={
  "Design profissional":["one_h1","responsive"],
  "UI/UX":["navigation","focus","anchors"],
  "Layout":["main","responsive","one_h1"],
  "Front-end":["viewport","main","no_tokens"],
  "Back-end":[],
  "Animações":["reduced_motion"],
  "Tipografia e conteúdo":["title","one_h1","briefing"],
  "Segurança":["no_secret","external_rel","no_fake_payment"],
  "SEO e desempenho":["title","description","viewport"],
  "Testes e publicação":["static_qa","anchors","image_alt"]
 }
 results=[]
 for agent in catalog:
  aid=int(agent["id"])
  if aid==100: continue
  dept=agent.get("department","")
  rules=departments.get(dept,[])
  if rules:
   failed=[r for r in rules if not checks.get(r)]
   result="BLOQUEADO" if failed else "PASSOU"
   evidence=[f"{r}: {'PASSOU' if checks[r] else 'FALHOU'}" for r in rules]
  elif dept=="Back-end":
   failed=[]; result="NÃO APLICÁVEL"
   evidence=["Site estático sem API, banco de dados ou autenticação; nenhuma função de backend foi implementada."]
  else:
   failed=[]; result="NÃO TESTADO"
   evidence=["Não há ferramenta determinística específica para validar esta especialidade neste modo."]
  body=[
   f"# Especialista #{aid:03d} — {agent['name']}","",f"**Departamento:** {dept}",
   f"**Missão:** {agent.get('mission','')}",
   "**Execução:** análise determinística do artefato; nenhuma chamada de IA.",
   f"**Resultado:** {result}","","## Trabalho realizado",
   f"Inspeção do site gerado, com foco na especialidade {agent['name']}.",
   "","## Evidências",*[f"- {x}" for x in evidence],
   "","## Entregáveis previstos para o cargo",*[f"- {x}" for x in agent.get("deliverables",[])],
   "","## Limitações",
   "- Não equivale a julgamento humano ou raciocínio de um modelo de IA.",
   "- Não testado não significa aprovado.",
   "- Não comprova funcionamento em navegador real, servidor, leitor de tela ou dispositivo físico.",""
  ]
  (REPORTS/f"agent-{aid:03d}.md").write_text("\n".join(body),encoding="utf-8")
  results.append({"id":aid,"name":agent["name"],"department":dept,"status":result,"failed":failed,"checks":rules})
 counts=Counter(x["status"] for x in results)
 blocked=[x for x in results if x["status"]=="BLOQUEADO"]
 director=catalog[99]
 gate="LIBERADO PARA REVISÃO HUMANA" if qa.get("status")=="passed" and not blocked else "BLOQUEADO"
 summary={"mode":"offline_deterministic_specialist_workers","ai_agents_executed":False,"specialist_profiles":99,"specialist_reports_created":len(results),"director_general_id":100,"director_general_name":director["name"],"counts":dict(counts),"qa_status":qa.get("status"),"release_gate":gate,"human_approval":"pending","browser_tests":"not_run","specialists":results}
 (REPORTS/"specialist-team-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 decision=[
  "# Diretor-geral #100 — consolidação de execução","",f"**Responsável:** {director['name']}",
  f"**Gate:** {gate}","**Modo:** consolidação determinística; não é revisão por IA nem aprovação humana.","",
  "## Quadro da equipe",f"- Perfis especialistas: {len(catalog)-1}.",f"- Relatórios individuais: {len(results)}.",
  f"- PASSOU: {counts.get('PASSOU',0)}.",f"- BLOQUEADO: {counts.get('BLOQUEADO',0)}.",
  f"- NÃO TESTADO: {counts.get('NÃO TESTADO',0)}.",f"- NÃO APLICÁVEL: {counts.get('NÃO APLICÁVEL',0)}.",
  f"- QA estático: {qa.get('status','ausente')}.","","## Bloqueios",
  *([f"- #{x['id']:03d} {x['name']}: {', '.join(x['failed'])}" for x in blocked] or ["- Nenhum nos critérios automatizados mapeados."]),
  "","## Pendências","- Testes reais em navegador: NÃO EXECUTADOS.",
  "- Testes de leitor de tela e dispositivos físicos: NÃO EXECUTADOS.",
  "- Pesquisa externa e comparação de concorrentes: NÃO EXECUTADAS.",
  "- Revisão visual humana e aprovação do responsável: PENDENTES.",
  "- Recursos de backend, autenticação, banco de dados e pagamentos: NÃO IMPLEMENTADOS.",
  "","A prévia pode ser inspecionada após QA estático. Este relatório não declara o produto final aprovado.",""
 ]
 (REPORTS/"director-general-review.md").write_text("\n".join(decision),encoding="utf-8")
 print(f"99 relatórios especializados gerados; gate do Diretor-geral: {gate}.")
if __name__=="__main__": main()
