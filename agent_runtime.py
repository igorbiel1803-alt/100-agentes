import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
API_URL = os.getenv("OPENAI_API_URL", "https://api.openai.com/v1/chat/completions")
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
BRIEF = os.getenv("PROJECT_BRIEF", "").strip()
RAW_IDS = os.getenv("AGENT_IDS", "1,16,26,36,51,61,69,76,83,91").strip()


def fail(message):
    print(f"ERRO: {message}", file=sys.stderr)
    raise SystemExit(1)


def call_model(system_prompt, user_prompt):
    payload = {
        "model": MODEL,
        "temperature": 0.2,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }
    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1800]
        fail(f"provedor respondeu HTTP {exc.code}: {detail}")
    except (urllib.error.URLError, TimeoutError) as exc:
        fail(f"não foi possível conectar ao provedor: {exc}")
    choices = data.get("choices") or []
    if not choices:
        fail("o provedor não retornou uma resposta utilizável")
    return choices[0].get("message", {}).get("content", "").strip()


def main():
    if not API_KEY:
        fail("configure OPENAI_API_KEY em Settings > Secrets and variables > Actions. A chave nunca deve entrar no código.")
    if not BRIEF:
        fail("informe um briefing em PROJECT_BRIEF.")
    try:
        catalog = json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"não foi possível ler agents.json: {exc}")

    by_id = {int(agent["id"]): agent for agent in catalog}
    try:
        selected = sorted({int(value.strip()) for value in RAW_IDS.split(",") if value.strip()})
    except ValueError:
        fail("AGENT_IDS deve conter números separados por vírgula.")
    if not selected:
        fail("selecione pelo menos um agente especialista.")
    unknown = [agent_id for agent_id in selected if agent_id not in by_id or agent_id == 100]
    if unknown:
        fail(f"IDs inválidos ou reservados ao diretor-geral: {unknown}")

    director = by_id.get(100)
    if not director:
        fail("agente #100 (Diretor-geral) não encontrado.")
    reports_dir = ROOT / "agent-reports"
    reports_dir.mkdir(exist_ok=True)
    results = []

    print(f"Executando {len(selected)} especialistas e o Diretor-geral. Modelo: {MODEL}")
    for agent_id in selected:
        agent = by_id[agent_id]
        print(f"Executando agente #{agent_id}: {agent['name']}")
        user_prompt = (
            f"BRIEFING DO PROJETO\n{BRIEF}\n\n"
            "Execute sua especialidade sobre este briefing. Seja específico ao negócio e às páginas/funcionalidades solicitadas. "
            "Quando faltar informação, registre perguntas e hipóteses sem inventar fatos. "
            "Entregue recomendações implementáveis, exemplos concretos, critérios de aceite e testes. "
            "Se produzir código, indique o caminho do arquivo e forneça conteúdo completo, não trechos soltos. "
            "Não afirme que alterou repositórios, publicou páginas ou executou testes externos."
        )
        content = call_model(agent["system_prompt"], user_prompt)
        report = f"# Agente #{agent_id:03d} — {agent['name']}\n\n**Departamento:** {agent['department']}\n\n{content}\n"
        (reports_dir / f"agent-{agent_id:03d}.md").write_text(report, encoding="utf-8")
        results.append({"id": agent_id, "name": agent["name"], "department": agent["department"], "report": content})
        time.sleep(0.5)

    review_prompt = (
        f"BRIEFING ORIGINAL\n{BRIEF}\n\n"
        "RELATÓRIOS DOS ESPECIALISTAS\n"
        + "\n\n".join(
            f"AGENTE #{item['id']} — {item['name']} ({item['department']})\n{item['report']}"
            for item in results
        )
        + "\n\nComo Diretor-geral, consolide as entregas. Identifique contradições, lacunas, riscos, "
          "dependências e itens que precisam de correção. Não declare testes executados sem evidência. "
          "Crie uma matriz de tarefas com responsável (ID), entregável, dependência, critério de aceite e teste. "
          "Finalize com decisão: APROVADO PARA PRÓXIMA ETAPA ou BLOQUEADO, justificando objetivamente. "
          "A aprovação deste relatório não significa que o site foi implementado, testado em navegador ou publicado."
    )
    print("Executando revisão independente do Diretor-geral #100")
    final_review = call_model(director["system_prompt"], review_prompt)
    (reports_dir / "director-general-review.md").write_text(
        "# Revisão do Diretor-geral #100\n\n" + final_review + "\n", encoding="utf-8"
    )
    summary = {
        "model": MODEL,
        "selected_agents": selected,
        "director_general": 100,
        "specialist_count": len(results),
        "status": "reports_generated",
        "note": "Relatórios de IA gerados. Implementação, testes reais e publicação exigem execução técnica separada.",
    }
    (reports_dir / "run-summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Concluído: {len(results)} relatórios especializados e 1 revisão do Diretor-geral.")
    print("Os arquivos estão em agent-reports/ e serão enviados como artefato do GitHub Actions.")


if __name__ == "__main__":
    main()
