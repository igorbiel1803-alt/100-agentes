# Central de 100 Agentes — Criação Profissional de Sites

Catálogo de 100 funções especializadas, com responsabilidades individuais, entregáveis e critérios de qualidade. A equipe está organizada para projetar, desenvolver, animar, testar e preparar sites profissionais.

> **Transparência:** os perfis e padrões operacionais estão definidos no repositório, mas ainda não são 100 IAs autônomas executando tarefas. Para isso, será necessário conectar um provedor de modelos, um orquestrador, credenciais seguras e ferramentas de execução.

## Arquivos principais
- `index.html`: painel responsivo para consultar e filtrar os agentes.
- `agents.json`: catálogo de 100 perfis com missões, responsabilidades, entregáveis e critérios próprios.
- `OPERATING_STANDARD.md`: padrão profissional de qualidade, segurança e correção de defeitos.
- `WORKFLOW.md`: fluxo de trabalho do briefing até a publicação e pós-lançamento.
- `CURRICULUM.md`: trilhas de estudo e fontes técnicas.

## Equipe
- Design profissional: 15
- UI/UX: 10
- Layout: 10
- Front-end: 15
- Back-end: 10
- Animações: 8
- Tipografia e conteúdo: 7
- Segurança: 7
- SEO e desempenho: 8
- Testes e publicação: 9
- Comando geral: 1 diretor-geral

**Total: 100 agentes.** O diretor-geral coordena os outros 99.

## Padrão de qualidade
O processo exige requisitos claros, revisão por especialidade, testes funcionais e responsivos, acessibilidade, segurança, desempenho, evidências e regressão após correções. Nenhum sistema pode prometer ausência absoluta de erros; defeitos confirmados devem ser reproduzidos, corrigidos e testados novamente. Consulte [OPERATING_STANDARD.md](OPERATING_STANDARD.md).

## Publicação
O workflow de GitHub Pages está configurado em `.github/workflows/pages.yml` para publicar após push na branch `main`, desde que GitHub Pages esteja habilitado e autorizado nas configurações do repositório. A publicação só deve ser considerada concluída após a execução do workflow e verificação da URL pública.

## Integração de IA
A definição dos papéis não equivale à execução autônoma. A próxima etapa técnica é configurar um serviço de orquestração, selecionar o provedor de IA, armazenar as chaves em secrets do servidor, definir permissões e conectar ferramentas de forma controlada. Não coloque credenciais no código-fonte nem no navegador.
