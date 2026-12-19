import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
API_URL = os.getenv("OPENAI_API_URL", "https://api.openai.com/v1/chat/completions")
MODEL = (os.getenv("OPENAI_MODEL") or "gpt-4.1-mini").strip()
RESEARCH_MODEL = (os.getenv("OPENAI_RESEARCH_MODEL") or "gpt-6.3-astra").strip()
RESPONSES_API_URL = os.getenv("OPENAI_RESPONSES_API_URL", "https://api.openai.com/v1/responses")
WEB_SEARCH_ENABLED = os.getenv("ENABLE_WEB_SEARCH", "true").strip().lower() in {"1", "true", "yes", "on"}
API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
BRIEF = os.getenv("PROJECT_BRIEF", "").strip()
RAW_IDS = os.getenv("AGENT_IDS", "1,16,26,36,51,61,69,76,83,91").strip()
MAX_REVISION_ROUNDS = 2


def fail(message):
    print(f"ERRO: {message}", file=sys.stderr)
    raise SystemExit(1)


def call_model(system_prompt, user_prompt, use_web_search=True):
    search_this_call = WEB_SEARCH_ENABLED and use_web_search
    if search_this_call:
        payload = {
            "model": RESEARCH_MODEL,
            "tools": [{"type": "web_search", "search_context_size": "medium"}],
            "max_tool_calls": 2,
            "input": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        endpoint = RESPONSES_API_URL
    else:
        payload = {
            "model": MODEL,
            "temperature": 0.2,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        endpoint = API_URL

    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=300 if search_this_call else 180) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:1800]
        mode = "Responses API com pesquisa web" if search_this_call else "Chat Completions"
        fail(f"{mode} respondeu HTTP {exc.code}: {detail}")
    except (urllib.error.URLError, TimeoutError) as exc:
        fail(f"não foi possível conectar ao provedor: {exc}")

    if search_this_call:
        output_parts = []
        citations = []
        for item in data.get("output", []):
            if item.get("type") != "message":
                continue
            for part in item.get("content", []):
                if part.get("type") not in {"output_text", "text"}:
                    continue
                text = (part.get("text") or "").strip()
                if text:
                    output_parts.append(text)
                for annotation in part.get("annotations", []):
                    if annotation.get("type") == "url_citation":
                        citation = annotation.get("url_citation", annotation)
                        url = citation.get("url")
                        title = citation.get("title") or url
                        if url and url not in [entry[1] for entry in citations]:
                            citations.append((title, url))
        content = "\n\n".join(output_parts).strip()
        if not content:
            fail("Responses API não retornou texto utilizável após a pesquisa web.")
        if citations:
            content += "\n\n### Fontes consultadas pela pesquisa web\n"
            content += "\n".join(f"- [{title}]({url})" for title, url in citations)
        return content

    choices = data.get("choices") or []
    if not choices:
        fail("o provedor não retornou uma resposta utilizável")
    return (choices[0].get("message", {}).get("content") or "").strip()


def build_repository_context():
    """Create a bounded, read-only snapshot of project source for agent analysis."""
    allowed = {".md", ".py", ".json", ".yml", ".yaml", ".html", ".css", ".js", ".ts", ".toml"}
    excluded_dirs = {".git", ".github", "node_modules", ".venv", "venv", "__pycache__", "agent-reports", "dist", "build"}
    max_total = int(os.getenv("REPOSITORY_CONTEXT_MAX_CHARS", "90000"))
    max_file = 18000
    parts = []
    total = 0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in allowed:
            continue
        relative = path.relative_to(ROOT)
        if any(part in excluded_dirs for part in relative.parts):
            continue
        if any(part.startswith(".env") or part in {"secrets", "credentials"} for part in relative.parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        content = content[:max_file]
        block = f"\n--- ARQUIVO: {relative.as_posix()} ---\n{content}\n"
        if total + len(block) > max_total:
            parts.append("\n[CONTEXTO PARCIAL: limite de tamanho atingido; nem todos os arquivos foram incluídos.]")
            break
        parts.append(block)
        total += len(block)
    return "\n".join(parts) if parts else "Nenhum arquivo-fonte elegível foi encontrado."


def extract_proposed_patches(results, reports_dir):
    """Collect only explicit unified diffs; never infer edits from prose."""
    patches = []
    for item in results:
        report = item["report"]
        marker = "```diff"
        cursor = 0
        while True:
            start = report.find(marker, cursor)
            if start < 0:
                break
            end = report.find("```", start + len(marker))
            if end < 0:
                break
            patch = report[start + len(marker):end].strip()
            cursor = end + 3
            if patch.startswith(("diff --git ", "--- a/")) and "+++ b/" in patch:
                patches.append(patch.rstrip() + "\n")
    if patches:
        (reports_dir / "proposed-changes.patch").write_text(
            "\n".join(patches), encoding="utf-8"
        )

def save_report(path, title, content):
    path.write_text(f"# {title}\n\n{content.strip()}\n", encoding="utf-8")


def run_offline_readiness(catalog):
    """No-cost validation mode. It does not simulate AI agents or approve a site."""
    reports_dir = ROOT / "agent-reports"
    reports_dir.mkdir(exist_ok=True)
    by_id = {int(agent["id"]): agent for agent in catalog}
    try:
        selected = sorted({int(value.strip()) for value in RAW_IDS.split(",") if value.strip()})
    except ValueError:
        fail("AGENT_IDS deve conter números separados por vírgula.")
    if not selected:
        fail("selecione pelo menos um agente especialista.")
    if 36 not in selected:
        selected.append(36)
    selected = sorted(set(selected))
    invalid = [agent_id for agent_id in selected if agent_id not in by_id or agent_id == 100]
    if invalid:
        fail(f"IDs inválidos ou reservados ao diretor-geral: {invalid}")
    if 100 not in by_id:
        fail("agente #100 (Diretor-geral) não encontrado.")

    brief = BRIEF or "Briefing não informado."
    lines = [
        "# Execução sem custo — diagnóstico de prontidão",
        "",
        "**Modo:** offline, sem chamadas a modelos de IA.",
        "**Estado:** validação estrutural concluída; agentes de IA NÃO executados.",
        "**Importante:** este relatório não é uma aprovação de site e não autoriza publicação.",
        "",
        "## Briefing recebido",
        "",
        brief,
        "",
        "## Equipe preservada",
        "",
        f"- Catálogo carregado: {len(catalog)} perfis.",
        f"- Especialistas selecionados: {', '.join(str(x) for x in selected)}.",
        "- Diretor-geral #100: mantido no catálogo; revisão de IA não executada.",
        "",
        "## Resultado por etapa",
        "",
        "- Integridade básica do catálogo: PASSOU (validada pelo workflow).",
        "- Execução de modelos de IA: BLOQUEADA — nenhuma credencial/crédito disponível.",
        "- Pesquisa externa: NÃO EXECUTADA.",
        "- Criação de site por IA: NÃO EXECUTADA.",
        "- Revisão independente e QA real: NÃO EXECUTADOS.",
        "- Geração da prévia: será executada pelo gerador determinístico após esta validação; publicação depende do QA estático passar.",
        "",
        "## Próximo passo sem cobrança",
        "",
        "O repositório pode continuar validando catálogo, sintaxe, estrutura, acessibilidade estática e arquivos. "
        "Para geração autônoma por modelos, será necessário conectar um provedor com cota gratuita disponível "
        "ou executar um modelo local em infraestrutura própria. Este modo não finge substituir essa capacidade.",
    ]
    (reports_dir / "offline-readiness.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    summary = {
        "mode": "offline_readiness",
        "selected_agents": selected,
        "director_general": 100,
        "catalog_count": len(catalog),
        "status": "validated_without_ai",
        "ai_agents_executed": False,
        "preview_approved": False,
    }
    (reports_dir / "run-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print("Modo offline concluído: catálogo validado; nenhum agente de IA foi simulado.")
    print("A geração do site e o QA estático são etapas posteriores do workflow; nenhuma aprovação por IA é declarada neste modo.")


def main():
    execution_mode = os.getenv("EXECUTION_MODE", "offline").strip().lower()
    if execution_mode == "openai" and not API_KEY:
        fail("modo OpenAI selecionado, mas OPENAI_API_KEY não está configurada. Selecione offline ou configure uma credencial válida.")
    if execution_mode not in {"offline", "openai"}:
        fail(f"EXECUTION_MODE inválido: {execution_mode}. Use offline ou openai.")
    if execution_mode == "offline":
        try:
            catalog = json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))
        except Exception as exc:
            fail(f"não foi possível ler agents.json: {exc}")
        if len(catalog) != 100 or len({int(a["id"]) for a in catalog}) != 100:
            fail("o catálogo precisa conter exatamente 100 agentes com IDs únicos.")
        run_offline_readiness(catalog)
        return
    if not BRIEF:
        fail("informe um briefing em PROJECT_BRIEF.")
    try:
        catalog = json.loads((ROOT / "agents.json").read_text(encoding="utf-8"))
        premium_standard = (ROOT / "PREMIUM_STANDARD.md").read_text(encoding="utf-8")
        agency_playbook = (ROOT / "AGENCY_PLAYBOOK.md").read_text(encoding="utf-8")
    except Exception as exc:
        fail(f"não foi possível ler catálogo ou padrão premium: {exc}")

    by_id = {int(agent["id"]): agent for agent in catalog}
    try:
        selected = sorted({int(value.strip()) for value in RAW_IDS.split(",") if value.strip()})
    except ValueError:
        fail("AGENT_IDS deve conter números separados por vírgula.")
    if not selected:
        fail("selecione pelo menos um agente especialista.")
    # O agente front-end #36 é incluído em toda criação para produzir a prévia navegável.
    if 36 not in selected:
        selected.append(36)
    selected = sorted(set(selected))
    unknown = [agent_id for agent_id in selected if agent_id not in by_id or agent_id == 100]
    if unknown:
        fail(f"IDs inválidos ou reservados ao diretor-geral: {unknown}")

    director = by_id.get(100)
    if not director:
        fail("agente #100 (Diretor-geral) não encontrado.")

    reports_dir = ROOT / "agent-reports"
    reports_dir.mkdir(exist_ok=True)
    results = []
    repository_context = build_repository_context()
    print(f"Snapshot de código carregado ({len(repository_context)} caracteres; somente leitura).")
    print(f"Executando {len(selected)} especialistas e o Diretor-geral. Modelo: {RESEARCH_MODEL if WEB_SEARCH_ENABLED else MODEL}. Pesquisa web: {'ATIVA' if WEB_SEARCH_ENABLED else 'DESATIVADA'}")

    for agent_id in selected:
        agent = by_id[agent_id]
        print(f"Executando agente #{agent_id}: {agent['name']}")
        user_prompt = (
            "CONTEXTO REAL DO REPOSITÓRIO — SOMENTE LEITURA; use os caminhos e conteúdos abaixo como fonte de verdade:\n"
            f"{repository_context}\n\n"
            "PADRÃO MESTRE OBRIGATÓRIO — APLIQUE TODAS AS REGRAS RELEVANTES:\n"
            f"{premium_standard}\n\n"
            "MATRIZ DE PAPÉIS E GOVERNANÇA DA AGÊNCIA:\n"
            f"{agency_playbook}\n\n"
            f"BRIEFING DESTE PROJETO:\n{BRIEF}\n\n"
            "Execute sua especialidade exclusivamente, com profundidade e decisões específicas para este negócio. "
            "PESQUISA: use a ferramenta web_search da Responses API nesta análise para pesquisar referências atuais da sua especialidade; priorize documentação oficial e registre URLs, data de consulta e achados. A pesquisa é web pela API, não uma janela visual do Google Chrome. Se a ferramenta falhar ou não estiver disponível, escreva PESQUISA EXTERNA NÃO EXECUTADA e não invente fontes. "
            "AUTONOMIA: proponha melhorias originais e específicas, compare alternativas e justifique decisões por público, marca, acessibilidade, conversão, desempenho e manutenção. "
            "CORREÇÃO IMEDIATA: se identificar defeito ou contradição, descreva causa, impacto e correção exata; aplique apenas se tiver acesso autorizado, depois repita o teste e a regressão. Se não puder alterar arquivos, forneça patch/instrução exata e marque pendente. "
            "Não resuma o padrão mestre: aplique-o. Se faltar informação essencial, formule no máximo três perguntas objetivas "
            "ou marque a pendência sem inventar. Antes de encerrar, faça uma autoverificação contra os critérios da sua função. "
            "Entregue diagnóstico, decisões justificadas, entregáveis completos, riscos, dependências e critérios de aceite. Para mudanças de código, inclua bloco ```diff com unified diff aplicável e caminhos relativos reais; não use placeholders nem inclua segredos/binários. Se não houver mudança segura, não gere patch. "
            "testes necessários e status PASSOU/FALHOU/NÃO TESTADO/BLOQUEADO. Não afirme que alterou repositórios, "
            "publicou páginas ou executou testes externos."
        )
        if agent_id == 36:
            user_prompt += (
                "\\n\\nENTREGA OBRIGATÓRIA DO SITE PARA PRÉVIA: este projeto é uma solicitação de criação de site. "
                "Produza a implementação navegável completa em arquivos dentro de client-site/, começando por client-site/index.html. "
                "Inclua CSS, JavaScript e assets locais necessários em arquivos separados quando fizer sentido; use caminhos relativos para funcionar em /previews/latest/. "
                "O arquivo deve ser um site real e utilizável, não um wireframe, relatório ou placeholder. "
                "Entregue todos os arquivos por unified diff aplicável, com caminhos novos client-site/... e conteúdo completo. "
                "Não inclua credenciais, tokens, dados pessoais inventados ou integrações falsas; formulários e pagamentos devem declarar claramente o que ainda depende de backend. "
                "Se faltarem dados essenciais, use conteúdo demonstrativo claramente identificado e liste as pendências. "
                "A prévia só será publicada se client-site/index.html existir e passar na validação do workflow."
            )
        content = call_model(agent["system_prompt"], user_prompt, use_web_search=True)
        save_report(
            reports_dir / f"agent-{agent_id:03d}.md",
            f"Agente #{agent_id:03d} — {agent['name']} ({agent['department']})",
            content,
        )
        results.append({"id": agent_id, "name": agent["name"], "department": agent["department"], "report": content})
        time.sleep(0.4)

    def director_review(revision_label, use_web_search=True):
        review_prompt = (
            "CONTEXTO REAL DO REPOSITÓRIO — SOMENTE LEITURA:\n" + repository_context + "\n\n"
            "PADRÃO MESTRE OBRIGATÓRIO:\n" + premium_standard + "\n\n"
            "MATRIZ DE PAPÉIS E GOVERNANÇA DA AGÊNCIA:\n" + agency_playbook + "\n\n"
            f"BRIEFING ORIGINAL:\n{BRIEF}\n\n"
            f"RELATÓRIOS DOS ESPECIALISTAS ({revision_label}):\n"
            + "\n\n".join(
                f"AGENTE #{item['id']} — {item['name']} ({item['department']})\n{item['report']}"
                for item in results
            )
            + "\n\nAtue como Diretor-geral #100. Faça auditoria exigente e específica. "
              "Aponte cada generalidade, contradição, requisito ausente, risco, hipótese não confirmada e falha de critério. "
              "Verifique se a pesquisa externa foi realmente executada e se há URLs/data/evidências; penalize qualquer alegação de navegação sem prova. "
              "Para cada correção, identifique agente responsável, trecho/entregável, mudança exata e como validar. Exija correção imediata dos defeitos confirmados e teste de regressão antes de liberar a etapa. "
              "Se não houver evidência de teste, marque NÃO TESTADO; não presuma aprovação. "
              "Finalize com APROVADO PARA PRÓXIMA ETAPA ou BLOQUEADO. "
              "Não confunda análise de IA com site implementado, teste real de navegador ou publicação."
        )
        return call_model(director["system_prompt"], review_prompt, use_web_search=use_web_search)

    print("Auditoria inicial do Diretor-geral #100")
    review = director_review("revisão inicial")
    save_report(reports_dir / "director-general-review-initial.md", "Auditoria inicial do Diretor-geral #100", review)

    for round_number in range(1, MAX_REVISION_ROUNDS + 1):
        print(f"Rodada de correção especializada {round_number}/{MAX_REVISION_ROUNDS}")
        changed = False
        for item in results:
            agent = by_id[item["id"]]
            correction_prompt = (
                "CONTEXTO REAL DO REPOSITÓRIO — SOMENTE LEITURA:\n" + repository_context + "\n\n"
                "PADRÃO MESTRE OBRIGATÓRIO:\n" + premium_standard + "\n\n"
                "MATRIZ DE PAPÉIS E GOVERNANÇA DA AGÊNCIA:\n" + agency_playbook + "\n\n"
                f"BRIEFING ORIGINAL:\n{BRIEF}\n\n"
                f"SUA ENTREGA ATUAL:\n{item['report']}\n\n"
                f"AUDITORIA DO DIRETOR-GERAL #100:\n{review}\n\n"
                "Revise sua entrega com prioridade máxima. Corrija imediatamente os problemas confirmados que pertencem à sua especialidade, complete omissões, incorpore pesquisa verificável se houver ferramenta de navegação realmente disponível e elimine "
                "recomendações genéricas. Preserve decisões corretas e explique as mudanças. Se uma crítica não for aplicável "
                "ao seu escopo, justifique objetivamente. Não alegue execução externa ou testes não realizados. "
                "Termine com lista de correções feitas, itens ainda pendentes e status de cada critério."
            )
            revised = call_model(agent["system_prompt"], correction_prompt, use_web_search=False)
            if revised.strip() != item["report"].strip():
                changed = True
            item["report"] = revised
            save_report(
                reports_dir / f"agent-{item['id']:03d}.md",
                f"Agente #{item['id']:03d} — {item['name']} (revisão {round_number})",
                revised,
            )
            time.sleep(0.3)
        review = director_review(f"após rodada de correção {round_number}", use_web_search=False)
        save_report(
            reports_dir / f"director-general-review-round-{round_number}.md",
            f"Auditoria do Diretor-geral #100 — rodada {round_number}",
            review,
        )
        if not changed:
            print("Nenhuma alteração textual adicional detectada; mantendo status conforme auditoria.")

    extract_proposed_patches(results, reports_dir)
    (reports_dir / "director-general-review.md").write_text(
        "# Decisão final do Diretor-geral #100\n\n" + review.strip() + "\n",
        encoding="utf-8",
    )
    if "APROVADO PARA PRÓXIMA ETAPA" in review.upper():
        (reports_dir / "site-preview-ready").write_text(
            "Prévia liberada pelo Diretor-geral #100 após auditoria documental.\n",
            encoding="utf-8",
        )
    summary = {
        "model": MODEL,
        "selected_agents": selected,
        "director_general": 100,
        "specialist_count": len(results),
        "revision_rounds": MAX_REVISION_ROUNDS,
        "status": "reports_generated_reviewed",
        "note": "Relatórios de IA revisados em até duas rodadas. Aprovação documental não comprova implementação, testes reais ou publicação.",
    }
    (reports_dir / "run-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Concluído: {len(results)} especialistas, até {MAX_REVISION_ROUNDS} rodadas de revisão e auditoria final.")
    print("Relatórios disponíveis como artefato do GitHub Actions.")


if __name__ == "__main__":
    main()
