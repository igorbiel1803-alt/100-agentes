#!/usr/bin/env python3
"""Gera relatórios de governança sem simular testes ou aprovação humana."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "agent-reports"
GROUPS = {chr(65 + i): (i * 10 + 1, i * 10 + 10) for i in range(10)}

def main():
    REPORTS.mkdir(exist_ok=True)
    catalog = json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))
    brief_path = REPORTS / "briefing.txt"
    brief = brief_path.read_text(encoding="utf-8") if brief_path.exists() else ""
    for key, (first_id, last_id) in GROUPS.items():
        members = [a for a in catalog if first_id <= a["id"] <= last_id]
        name = f"Perfis {first_id:03d}–{last_id:03d}"
        departments = sorted({a.get("department", "Sem departamento") for a in members})
        scope = "Departamentos do catálogo: " + ", ".join(departments)
        lines = [f"# Grupo {key} — {name}", "", f"**Escopo:** {scope}",
                 f"**Briefing recebido:** {'SIM' if brief.strip() else 'NÃO'}",
                 "**Estado deste relatório:** NÃO TESTADO — relatório-base de governança.",
                 "**Natureza:** checklist e matriz de evidências; não representa revisão humana independente.", "",
                 "## Perfis associados"]
        lines += [f"- #{a['id']:03d} — {a['name']}" for a in members]
        lines += ["", "## Evidências e aprovação", "- Evidências anexadas:", "- Critérios aprovados:",
                  "- Falhas e severidade:", "- Correções e retestes:", "- Pendências:",
                  "- Revisor responsável:", "- Data/versão:", "",
                  "**Decisão do grupo:** NÃO TESTADO. Não aprovar sem evidência.", ""]
        (REPORTS / f"group-{key.lower()}-review.md").write_text("\n".join(lines), encoding="utf-8")
    (REPORTS / "error-register-template.md").write_text(
        (ROOT / "ERROR_BOOK.md").read_text(encoding="utf-8"), encoding="utf-8")
    (REPORTS / "master-qa-checklist.md").write_text(
        (ROOT / "MASTER_QA_CHECKLIST.md").read_text(encoding="utf-8"), encoding="utf-8")
    summary = {
        "governance_reports_generated": 12,
        "groups": {key: {"first_id": bounds[0], "last_id": bounds[1]} for key, bounds in GROUPS.items()},
        "group_reviews_status": "NOT_TESTED",
        "human_approval": "PENDING",
        "ai_agents_executed": False,
        "briefing_present": bool(brief.strip()),
        "note": "Relatórios-base gerados. Não constituem evidência de testes ou aprovação."
    }
    (REPORTS / "quality-governance-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Relatórios-base dos grupos A–J, Livro dos Erros e Checklist Mestre gerados; aprovação permanece pendente.")

if __name__ == "__main__":
    main()
