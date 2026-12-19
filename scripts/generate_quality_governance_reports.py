#!/usr/bin/env python3
"""Gera relatórios de governança sem simular testes ou aprovação humana."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "agent-reports"
GROUPS = {
    "A": ("Direção e gestão", "Briefing, escopo, dependências, direção criativa e governança."),
    "B": ("Pesquisa e estratégia", "Público, concorrência, posicionamento, arquitetura e conversão."),
    "C": ("Marca e identidade", "Identidade, tipografia, cor, assets e licenças."),
    "D": ("UX", "Jornadas, fluxos, usabilidade, mobile e microcopy."),
    "E": ("UI", "Grid, componentes, design system, responsividade e acabamento."),
    "F": ("Imagem, vídeo e mídia", "Fotografia, tratamento, vídeo, compressão e SVG."),
    "G": ("Motion e animação", "GSAP/ScrollTrigger quando justificado, microinterações, acessibilidade e performance."),
    "H": ("Texto e comunicação", "Copy, conteúdo de produtos, tom, revisão e SEO editorial."),
    "I": ("Engenharia e integrações", "Front-end, compatibilidade, performance, backend e segurança."),
    "J": ("SEO, QA, auditoria e entrega", "SEO, acessibilidade, QA, segurança, lançamento e pós-entrega."),
}
def main():
    REPORTS.mkdir(exist_ok=True)
    catalog = json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))
    brief_path = REPORTS / "briefing.txt"
    brief = brief_path.read_text(encoding="utf-8") if brief_path.exists() else ""
    for key, (name, scope) in GROUPS.items():
        members = [a for a in catalog if (
            (key == "A" and a["id"] in range(91, 101)) or
            (key == "B" and a["id"] in range(1, 11)) or
            (key == "C" and a["id"] in range(11, 21)) or
            (key == "D" and a["id"] in range(21, 31)) or
            (key == "E" and a["id"] in range(31, 41)) or
            (key == "F" and a["id"] in range(41, 51)) or
            (key == "G" and a["id"] in range(51, 61)) or
            (key == "H" and a["id"] in range(61, 71)) or
            (key == "I" and a["id"] in range(71, 81)) or
            (key == "J" and a["id"] in range(81, 91))
        )]
        lines = [f"# Grupo {key} — {name}", "", f"**Escopo:** {scope}",
                 f"**Briefing recebido:** {'SIM' if brief.strip() else 'NÃO'}",
                 "**Estado deste relatório:** NÃO TESTADO — relatório-base de governança.",
                 "**Natureza:** checklist e matriz de evidências; não representa revisão humana independente.", "",
                 "## Perfis associados"]
        lines += [f"- #{a['id']:03d} — {a['name']}" for a in members]
        lines += ["", "## Evidências e aprovação", "- Evidências anexadas:", "- Critérios aprovados:", "- Falhas e severidade:", "- Correções e retestes:", "- Pendências:", "- Revisor responsável:", "- Data/versão:", "",
                  "**Decisão do grupo:** NÃO TESTADO. Não aprovar sem evidência.", ""]
        (REPORTS / f"group-{key.lower()}-review.md").write_text("\n".join(lines), encoding="utf-8")
    error_template = (ROOT / "ERROR_BOOK.md").read_text(encoding="utf-8")
    (REPORTS / "error-register-template.md").write_text(error_template, encoding="utf-8")
    checklist = (ROOT / "MASTER_QA_CHECKLIST.md").read_text(encoding="utf-8")
    (REPORTS / "master-qa-checklist.md").write_text(checklist, encoding="utf-8")
    summary = {
        "governance_reports_generated": 12,
        "groups": {key: {"first_id": bounds[0], "last_id": bounds[1]} for key, bounds in GROUPS.items()},
        "group_reviews_status": "NOT_TESTED",
        "human_approval": "PENDING",
        "ai_agents_executed": False,
        "briefing_present": bool(brief.strip()),
        "note": "Relatórios-base gerados. Não constituem evidência de testes ou aprovação."
    }
    (REPORTS / "quality-governance-summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Relatórios-base dos grupos A–J, Livro dos Erros e Checklist Mestre gerados; aprovação permanece pendente.")
if __name__ == "__main__":
    main()
