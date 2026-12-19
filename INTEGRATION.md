# Integração executável — Central de 100 Agentes

## O que foi integrado

- Cada perfil em `agents.json` agora possui instrução operacional e prompt de sistema específicos para sua função.
- `agent_runtime.py` carrega o catálogo, executa os especialistas selecionados por meio de um provedor compatível com a API Chat Completions e envia os resultados ao Diretor-geral (#100) para revisão.
- O workflow `.github/workflows/run-agents.yml` inicia a execução manualmente e disponibiliza os relatórios como artefato do GitHub Actions.
- O Diretor-geral consolida dependências, conflitos, critérios de aceite e uma decisão de próxima etapa.

## Configuração necessária antes da primeira execução

A conexão não pode funcionar sem uma credencial válida do provedor. Um responsável autorizado pelo repositório deve:

1. Em **Settings → Secrets and variables → Actions → New repository secret**, criar `OPENAI_API_KEY` com a chave da API.
2. Opcionalmente, em **Settings → Secrets and variables → Actions → Variables**, criar `OPENAI_MODEL` com um modelo habilitado na conta. Se não criar, o runtime usa `gpt-4.1-mini`.
3. Nunca colocar a chave em `agents.json`, `index.html`, commits, mensagens ou variáveis públicas.
4. Abrir **Actions → Executar equipe de agentes de IA → Run workflow**.
5. Informar o briefing e os IDs dos especialistas separados por vírgula. O agente #100 é incluído automaticamente.
6. Baixar o artefato `relatorios-central-100-agentes` ao terminar.

A chamada à API pode gerar custos conforme o provedor, modelo e quantidade de agentes. A execução é manual e não é disparada automaticamente por visitas ao site.

## Como selecionar agentes

O padrão seleciona os líderes de especialidades para uma primeira análise: `1,16,26,36,51,61,69,76,83,91`. Para selecionar outros perfis, informe seus IDs. Não inclua o ID 100: ele sempre atua como revisor final.

## Limites explícitos

Esta integração executa agentes de IA e produz relatórios especializados. Ela **não** concede acesso automático para modificar o site do cliente, não publica código, não testa um navegador real e não cria credenciais. Essas etapas exigem uma etapa técnica separada, permissões explícitas e testes independentes.

Nenhum agente pode declarar que algo foi testado ou publicado sem evidência. Se a revisão detectar lacunas, o Diretor-geral deve marcar a entrega como bloqueada e solicitar correção antes da próxima etapa.
