# Central de 100 Agentes — Criação Profissional de Sites

Catálogo de 100 funções especializadas, com responsabilidades individuais, entregáveis e critérios de qualidade. A equipe está organizada para projetar, desenvolver, animar, testar e preparar sites profissionais.

 > **Operação real:** os 100 perfis agora incluem instruções especializadas. O runtime e o workflow manual executam os especialistas selecionados e encaminham os relatórios ao Diretor-geral (#100). A primeira execução real depende de um responsável autorizado configurar a credencial privada do provedor, conforme [INTEGRATION.md](INTEGRATION.md).

## Arquivos principais
- `index.html`: painel responsivo para consultar e filtrar os agentes.
- `agents.json`: catálogo de 100 perfis com missões, responsabilidades, entregáveis e critérios próprios.
- `OPERATING_STANDARD.md`: padrão profissional de qualidade, segurança e correção de defeitos.
- `WORKFLOW.md`: fluxo de trabalho do briefing até a publicação e pós-lançamento.
- `CURRICULUM.md`: trilhas de estudo e fontes técnicas.
- `agent_runtime.py`: runtime que executa especialistas e revisão do Diretor-geral.
- `.github/workflows/run-agents.yml`: execução manual da equipe por GitHub Actions.
- `INTEGRATION.md`: configuração segura, seleção de agentes e limites operacionais.
- `VISUAL_REFERENCE_STANDARD.md`: padrão visual baseado na referência em vídeo enviada, com critérios de identidade, apresentação de produto, catálogo, motion e mobile.
- `VOLUME_6_SITE_DO_VIDEO.md`: padrão visual e técnico ampliado, Grupo K de 10 especialidades, receitas por seção e checklist de aceitação.
- `PREMIUM_STANDARD.md`: briefing-mestre obrigatório para todos os 100 agentes, com direção criativa, UI, UX, motion, engenharia, SEO e QA.
- `AGENCY_PLAYBOOK.md`: governança da agência e matriz de competências.
- `MASTER_OPERATIONS_MANUAL.md`: manual operacional, motion, fluxo em 12 etapas, papéis #99/#100 e limites do modo offline.
- `ERROR_BOOK.md`: severidades, protocolo de oito passos e ficha de defeitos.
- `MASTER_QA_CHECKLIST.md`: checklist mestre de QA e regra de liberação.
- `scripts/generate_quality_governance_reports.py`: gera relatórios-base dos grupos A–J e registra aprovação como pendente.
- `scripts/validate_project.py`: validação automatizada do catálogo e da estrutura mínima antes da publicação.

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

## Pesquisa externa

As análises iniciais usam a ferramenta `web_search` da Responses API para pesquisar referências atuais e incluir fontes citadas nos relatórios. Isso é pesquisa web pela API, não uma sessão visual do Chrome. O acesso depende do modelo e da ferramenta estarem habilitados na conta de API.

## Integração de IA
A definição dos papéis não equivale à execução autônoma. A próxima etapa técnica é configurar um serviço de orquestração, selecionar o provedor de IA, armazenar as chaves em secrets do servidor, definir permissões e conectar ferramentas de forma controlada. Não coloque credenciais no código-fonte nem no navegador.
