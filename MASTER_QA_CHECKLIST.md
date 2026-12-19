# Checklist Mestre de QA e Aprovação

Marcar cada item como PASSOU, FALHOU, NÃO TESTADO, BLOQUEADO ou NÃO APLICÁVEL. Para PASSOU, anexar evidência reproduzível.

## A. Estratégia e briefing
- [ ] Objetivo primário e público estão definidos.
- [ ] Diferenciais, preços, contatos, endereço e horários foram confirmados.
- [ ] Referências e concorrentes foram pesquisados quando aplicável.
- [ ] Lacunas, hipóteses e restrições estão registradas.
- [ ] Critérios de aceite e responsável pela aprovação estão definidos.

## B. Marca e direção visual
- [ ] Conceito criativo nomeado e justificado.
- [ ] Paleta e tipografia documentadas em tokens.
- [ ] Hero e assinatura visual têm propósito e identidade própria.
- [ ] Imagens, ilustrações e fontes têm origem/licença conhecida.
- [ ] Não há estética genérica ou elementos decorativos sem função.

## C. Conteúdo e conversão
- [ ] Textos são específicos, claros e revisados em pt-BR.
- [ ] Não há avaliações, números, promessas ou dados inventados.
- [ ] CTAs descrevem ação e resultado.
- [ ] WhatsApp, links, formulários e mensagens foram testados.
- [ ] Placeholders e pendências estão identificados.

## D. UX e responsividade
- [ ] Navegação e hierarquia são compreensíveis.
- [ ] Layout verificado em 360, 390, 430, 768, 1024, 1280, 1440 e 1920 CSS px.
- [ ] Não há overflow, corte ou sobreposição.
- [ ] Menu móvel funciona com toque, teclado e Escape.
- [ ] Alvos de toque têm tamanho adequado.
- [ ] Estados loading, empty, success, error e disabled existem quando necessários.

## E. UI e acabamento
- [ ] Grid, alinhamentos, espaçamentos e ritmo são consistentes.
- [ ] Contraste e legibilidade foram avaliados.
- [ ] Componentes e estados seguem o sistema visual.
- [ ] Imagens mantêm proporção e enquadramento.
- [ ] Não há elementos quebrados ou inconsistentes.

## F. Motion e interação
- [ ] Cada animação tem propósito, gatilho, duração e fallback.
- [ ] Movimento respeita prefers-reduced-motion.
- [ ] Conteúdo essencial não fica oculto por animações.
- [ ] Scroll, parallax, pinning e cursor customizado não bloqueiam uso.
- [ ] Microinterações cobrem foco, pressionado e feedback quando aplicável.
- [ ] Performance foi medida no ambiente definido; não presumir 60 fps.

## G. Front-end e engenharia
- [ ] HTML semântico, landmarks e uma H1 principal.
- [ ] CSS organizado com tokens e breakpoints coerentes.
- [ ] JavaScript sem erros conhecidos e com tratamento de falhas.
- [ ] Dependências necessárias, confiáveis e versionadas.
- [ ] Imagens/fontes otimizadas e dimensões explícitas.
- [ ] Console, rede, links e rotas foram inspecionados.

## H. Back-end, integrações e segurança
- [ ] APIs e integrações foram testadas contra ambiente real.
- [ ] Autenticação/autorização foram testadas se existirem.
- [ ] Segredos não estão no cliente nem versionados.
- [ ] Dados pessoais são tratados com minimização e proteção.
- [ ] Pagamento só é declarado real após integração e teste autorizados.
- [ ] Se o site é estático, itens de backend estão como NÃO APLICÁVEL.

## I. SEO, acessibilidade e desempenho
- [ ] Title, description e metadados sociais estão corretos.
- [ ] Canonical, robots, sitemap e JSON-LD foram verificados quando aplicáveis.
- [ ] Teclado, foco, labels, alt e mensagens de erro foram verificados.
- [ ] Leitor de tela foi testado quando a entrega exigir essa validação.
- [ ] Core Web Vitals/Lighthouse foram medidos e anexados; não estimados.
- [ ] Movimento reduzido e contraste foram verificados.

## J. QA, release e pós-publicação
- [ ] Testes funcionais e regressão executados.
- [ ] Defeitos classificados, corrigidos e retestados.
- [ ] Itens não testados estão explícitos.
- [ ] Relatórios dos grupos e do Diretor-geral foram consolidados.
- [ ] Bloqueadores estão resolvidos ou release está bloqueado.
- [ ] Aprovação humana está registrada quando exigida.
- [ ] URL pública foi aberta e verificada após deploy.
- [ ] Plano de rollback e próximos passos estão documentados.

## Regra de liberação

Um gate automático pode liberar somente para **REVISÃO HUMANA** quando os checks estáticos mapeados passam. Não equivale à aprovação final do produto. Falha crítica/bloqueadora impede release. NÃO TESTADO nunca é aprovado por omissão.
