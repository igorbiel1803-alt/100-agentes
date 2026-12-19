# Fluxo de trabalho da equipe

## Fases
1. **Briefing:** diretor-geral registra objetivo, público, páginas, funcionalidades, conteúdo confirmado, referências, prazo e critérios de aceite.
2. **Planejamento:** UI/UX e arquitetura definem jornada e estrutura; design define direção visual; diretor-geral aprova o plano.
3. **Produção paralela controlada:** design, conteúdo, layout, front-end, back-end e animações trabalham em tarefas com contratos e dependências explícitas.
4. **Integração:** front-end e back-end integram entregas; SEO, segurança e acessibilidade revisam antes do QA.
5. **QA:** testes funcionais, responsivos, cross-browser, formulários, acessibilidade, segurança e desempenho.
6. **Correção:** defeitos são reproduzidos, corrigidos e testados novamente; regressão obrigatória.
7. **Release:** diretor-geral aprova ou bloqueia com base nas evidências; publicação e verificação pós-publicação.
8. **Pós-lançamento:** monitorar falhas, registrar feedback e priorizar melhorias.

## Contrato mínimo de tarefa
- ID e responsável
- Objetivo e escopo
- Arquivos/áreas afetadas
- Dependências
- Critérios de aceite
- Testes exigidos
- Evidência de conclusão
- Riscos e pendências

## Integração real de modelos de IA
O catálogo e os prompts definem papéis, mas não criam por si só agentes autônomos. Para execução real, é necessário configurar um serviço de orquestração, provedor de modelos, credenciais seguras, permissões por ferramenta, armazenamento de estado, logs e limites de custo. Chaves devem ficar em secrets/variáveis de ambiente do servidor, nunca no navegador ou em arquivos versionados. Nenhuma credencial foi presumida ou criada neste repositório.
