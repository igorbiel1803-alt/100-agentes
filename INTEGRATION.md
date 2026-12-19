# Integração executável — Central de 100 Agentes

## Padrão ultra premium obrigatório\nO arquivo `PREMIUM_STANDARD.md` é o briefing-mestre da equipe. O runtime o injeta em cada chamada dos especialistas e do Diretor-geral, cobrindo direção criativa, identidade visual, UI/UX, responsividade, motion, conversão, copywriting, engenharia, SEO, acessibilidade, desempenho e QA. Depois da auditoria inicial, os especialistas recebem as críticas e podem revisar suas entregas em até duas rodadas; o Diretor-geral realiza uma auditoria final.\n\n## Pesquisa web conectada ao runtime

O workflow agora habilita a ferramenta oficial `web_search` da Responses API nas análises iniciais dos especialistas e na primeira auditoria do Diretor-geral. O runtime usa `OPENAI_RESEARCH_MODEL` (padrão `gpt-6.3-astra`), limita cada chamada com pesquisa a até duas chamadas de busca e registra as URLs citadas nos relatórios. As rodadas de correção reutilizam as fontes já levantadas, sem repetir automaticamente a pesquisa e multiplicar custos.

O responsável pelo repositório pode definir a variável `OPENAI_RESEARCH_MODEL` em Settings → Secrets and variables → Actions → Variables se quiser selecionar outro modelo compatível com a ferramenta web_search. A execução exige que a conta de API tenha acesso ao modelo e à ferramenta; se não tiver, a execução falha explicitamente, sem simular pesquisa. A ferramenta faz pesquisa web pela API; não abre uma janela visual do Google Chrome.

## Pesquisa externa e correção imediata

O padrão mestre agora exige pesquisa externa por especialidade quando uma ferramenta de navegação estiver realmente conectada, com URLs, data de consulta e achados verificáveis. Também exige propostas originais, análise de referências e correção imediata de defeitos confirmados, seguida de repetição do teste e regressão.

**Limite técnico importante:** o runtime atual executado no GitHub Actions chama o modelo por API Chat Completions e não possui, por si só, uma sessão do Google Chrome nem acesso automático a um navegador. Portanto, ele não pode afirmar que pesquisou no Google ou abriu sites. Quando não houver ferramenta de navegação conectada ao ambiente, os agentes devem marcar PESQUISA EXTERNA NÃO EXECUTADA e listar o que precisa ser verificado. Para habilitar navegação real dentro da execução automatizada, será necessária uma integração de navegador/pesquisa com credenciais e permissões próprias, configurada no servidor; escrever essa instrução nos prompts não cria acesso ao Chrome.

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

A chamada à API pode gerar custos conforme o provedor, modelo e quantidade de agentes. A execução é manual e não é disparada automaticamente por visitas ao site. O padrão seleciona dez especialistas líderes por padrão; é possível informar outros IDs de 1 a 99. Selecionar mais agentes aumenta tempo e custo de API.

## Como selecionar agentes

O padrão seleciona os líderes de especialidades para uma primeira análise: `1,16,26,36,51,61,69,76,83,91`. Para selecionar outros perfis, informe seus IDs. Não inclua o ID 100: ele sempre atua como revisor final.

## Limites explícitos\nO padrão de excelência é uma meta rigorosa, não uma garantia literal de ausência de falhas nem de que o site tenha preço de mercado de R$ 1 milhão. O status de cada critério precisa ser sustentado por evidência.

Esta integração executa agentes de IA e produz relatórios especializados. Ela **não** concede acesso automático para modificar o site do cliente, não publica código, não testa um navegador real e não cria credenciais. Essas etapas exigem uma etapa técnica separada, permissões explícitas e testes independentes.

Nenhum agente pode declarar que algo foi testado ou publicado sem evidência. Se a revisão detectar lacunas, o Diretor-geral deve marcar a entrega como bloqueada e solicitar correção antes da próxima etapa.
