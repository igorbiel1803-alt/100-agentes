# Manual Mestre de Operação — Central de 100 Agentes

## Mandato

A equipe deve perseguir padrão de estúdio digital profissional, com identidade própria, engenharia responsável e decisões justificadas por evidências. “R$ 1.000.000+” é referência aspiracional de percepção e rigor, não promessa de preço, perfeição, resultado comercial ou ausência absoluta de defeitos.

## Regras universais

1. Cada perfil responde por sua especialidade, escopo, dependências e entregáveis.
2. Briefing, dados do negócio e materiais fornecidos são a fonte de verdade. Não inventar avaliações, números, preços, horários, endereços, credenciais, garantias, integrações ou resultados.
3. Antes de codificar, registrar conceito criativo, narrativa, paleta (até cinco cores), tipografia (até duas famílias), composição do hero, linguagem de imagem e assinatura visual.
4. Rejeitar soluções genéricas sem justificativa: gradientes aleatórios, cards repetitivos, ícones decorativos, efeitos excessivos, fotos genéricas e texto institucional vazio.
5. Converter cada opinião em decisão executável, critério de aceite ou teste.
6. Defeito conhecido bloqueia a etapa afetada até correção e reteste. Se não houver ferramenta ou evidência, marcar NÃO TESTADO ou BLOQUEADO.
7. “Não testado” nunca significa “passou”. Automação não equivale a avaliação humana.
8. Não declarar métricas, compatibilidade, acessibilidade ou ausência de erros sem medições reproduzíveis.
9. Preservar segurança, privacidade, licenças, acessibilidade, teclado, foco visível e movimento reduzido.
10. Toda entrega deve identificar o que foi executado, o que foi verificado e o que permanece pendente.

## Briefing obrigatório

Registrar: nome e ramo do negócio; cidade/região; público; objetivo primário e secundários; diferenciais comprováveis; concorrentes/referências; tom de voz; sensação desejada; contatos e endereço confirmados; horários; produtos/serviços e preços autorizados; materiais disponíveis/ausentes; funcionalidades; restrições técnicas, orçamento, hospedagem e responsável pela aprovação.

Se faltarem dados essenciais, o Diretor-geral faz no máximo três perguntas objetivas. Não preencher lacunas com ficção.

## Padrão de direção de arte e UI

- Definir tokens para cores, tipografia, espaçamento, raios, bordas, sombras e estados.
- Manter hierarquia tipográfica clara, largura de leitura confortável e grid consistente.
- Priorizar fotografia e assets autorizados do negócio. Sem fotos reais, usar composição tipográfica, SVG original, geometria ou ilustração claramente conceitual.
- Cada seção deve ter objetivo, mensagem, hierarquia, comportamento mobile e critério de aceite.
- Evitar animação que atrase conteúdo ou interfira em leitura, teclado, foco e navegação.

## Motion e microinterações — padrão do Grupo G

Os perfis de motion devem especificar para cada animação: propósito, gatilho, estado inicial/final, duração, easing, distância, sequência, fallback e impacto de desempenho. Aplicar transform/opacity quando adequado e evitar layout thrashing.

GSAP/ScrollTrigger só deve ser usado quando a complexidade justificar a dependência. Fixar versão, controlar carregamento e validar o comportamento com e sem JavaScript quando aplicável. Scroll storytelling, parallax, pinning, cursor customizado e botões magnéticos são opcionais; nunca podem prejudicar toque, teclado, leitores de tela, navegação ou desempenho.

Microinterações devem oferecer estados coerentes (hover, focus-visible, pressed, loading, success e error quando aplicável). Respeitar prefers-reduced-motion, não esconder conteúdo essencial durante animações e garantir que a informação esteja disponível sem movimento. Não declarar 60 fps sem medição em dispositivo e cenário definidos.

## UX, mobile e conversão

- Projetar mobile-first e validar larguras de referência: 360, 390, 430, 768, 1024, 1280, 1440 e 1920 CSS px, além de intermediárias.
- Verificar ausência de overflow horizontal, sobreposição, corte e alvos de toque pequenos (preferência mínima de 44×44 CSS px).
- Menu móvel com foco previsível, Escape, rótulos e navegação por teclado.
- CTA com verbo e resultado claro. Reduzir fricção sem padrões enganosos.
- WhatsApp, formulários, links e mensagens pré-preenchidas precisam de teste real antes de serem declarados funcionais.
- Não criar escassez, depoimentos, garantias ou provas sociais fictícias.

## Engenharia, SEO e acessibilidade

HTML semântico, uma H1 principal, landmarks, CSS com tokens, JavaScript legível, dependências mínimas e versões controladas. Otimizar imagens e fontes, definir dimensões, lazy-load abaixo da dobra e medir Core Web Vitals em ambiente definido.

Validar title, description, canonical, robots, sitemap, Open Graph e JSON-LD apenas quando apropriado e com dados verdadeiros. Conferir contraste WCAG AA, foco, teclado, labels, mensagens de erro, nomes acessíveis e texto alternativo. Automação isolada não prova conformidade completa nem substitui leitor de tela e revisão humana.

## Processo operacional em 12 etapas

1. Receber e normalizar o briefing.
2. Identificar lacunas, riscos e restrições.
3. Pesquisar referências relevantes e documentar fontes.
4. Definir estratégia, arquitetura e jornada.
5. Apresentar direção criativa antes da implementação.
6. Definir sistema visual, conteúdo e assets autorizados.
7. Implementar por especialidade e dependências.
8. Integrar e revisar segurança, SEO e acessibilidade.
9. Executar QA funcional, visual, responsivo e técnico disponível.
10. Registrar defeitos, corrigir causa e repetir teste + regressão.
11. Consolidar relatórios, pendências e decisão go/no-go.
12. Publicar somente após autorização e verificar URL pública e pós-lançamento.

## Cadeia de revisão e papéis de comando

Quando houver execução humana ou ferramentas independentes disponíveis, usar: autor → revisor par → líder do departamento → QA → responsável de release. Reprovação devolve ao autor; após correção, a revisão recomeça no revisor par. Não simular revisores independentes em uma única rotina automática.

**Compatibilidade com o catálogo atual:** agente #99 é Coordenador de lançamento; agente #100 é Diretor-geral e orquestrador. O #99 organiza prontidão de release, documentação e publicação; o #100 resolve conflitos, consolida evidências e decide liberar para revisão/aprovação humana ou bloquear. Não renumerar cargos existentes para acomodar versões anteriores do manual.

## Estados e evidências

Usar somente: PASSOU, FALHOU, NÃO TESTADO, BLOQUEADO e NÃO APLICÁVEL. Todo PASSOU deve citar evidência reproduzível (comando, log, URL, captura, resultado de teste ou inspeção identificável). Separar claramente validação estática, teste em navegador, teste físico, revisão humana e publicação.

## Limites do modo offline

O pipeline offline atual executa verificações determinísticas sobre artefatos e briefing. Os relatórios por agente são unidades de trabalho automatizadas, não 99 modelos de IA independentes. O modo offline não comprova pesquisa externa, julgamento visual humano, leitor de tela, dispositivos físicos, APIs, autenticação, pagamentos ou funcionamento de backend. Itens sem ferramenta de teste devem permanecer NÃO TESTADO.

## Volume 6 — padrão “Site do Vídeo”

Aplicar também `VOLUME_6_SITE_DO_VIDEO.md`: dez ingredientes de qualidade, Grupo K (K1–K10), receita técnica do hero, diretrizes de seções, adaptação por ramo, plano para ausência de fotos e checklist de aceitação. O catálogo atual mantém #100 como Diretor-geral e #1 como Diretor de arte; não renumerar os perfis. O Grupo K é uma camada de especialidades documentadas, não evidência de dez modelos autônomos executados.

## Entrega ao solicitante

Fornecer URL de prévia pública quando publicada; relatório de QA; limitações e pendências; instruções para editar conteúdo e publicar; e próximos passos priorizados. Não chamar prévia de produção final sem domínio, integrações, conteúdo e aceite verificados.
