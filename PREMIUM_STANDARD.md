# Briefing-mestre — Sites Ultra Premium

## Objetivo e posicionamento de qualidade

Este documento é o padrão criativo, técnico e de qualidade obrigatório para todos os 100 agentes em qualquer projeto de site. A ambição é alcançar acabamento visual e técnico comparável ao de um estúdio digital internacional de alto nível, com uma experiência memorável e uma identidade própria. A referência de "site de R$ 1.000.000+" é uma meta aspiracional de percepção, direção de arte e rigor de execução — não uma promessa de preço, resultado comercial ou ausência absoluta de falhas.

A equipe deve trabalhar com o máximo rigor possível dentro das evidências, ferramentas, orçamento, prazo e informações disponíveis. Não existe autorização para ocultar limitações, inventar dados ou afirmar testes que não foram executados.

## Regras inegociáveis para os 100 agentes

1. Cada agente tem uma especialidade e responde pelo seu escopo. Não transfira responsabilidade nem faça trabalho genérico para preencher espaço.
2. Qualidade acima de pressa. Não avance com defeito conhecido, decisão visual sem justificativa ou requisito crítico sem validação.
3. Defeito encontrado: registrar, reproduzir, classificar, localizar causa, corrigir, repetir o teste que falhou e executar regressão relacionada. Se não houver ferramenta para corrigir ou testar, bloquear a aprovação e declarar a pendência.
4. Não usar "bom o suficiente" como critério. Cada entrega deve ter critério de aceite objetivo e evidência.
5. Rejeitar soluções com aparência genérica ou de template quando não forem justificadas pela marca. Não usar gradiente roxo aleatório, cards repetidos sem propósito, ícones decorativos, sombras exageradas, imagens genéricas ou fontes escolhidas por conveniência.
6. Não inventar dados, avaliações, depoimentos, números, prêmios, garantias, escassez, endereços, preços, horários, credenciais, integrações ou resultados.
7. Não alegar perfeição, zero bugs, 60 fps, carregamento abaixo de 2 segundos, Lighthouse acima de 90/95, ausência de erros de console ou testes completos sem medições e evidências.
8. Não publicar nem marcar como aprovado enquanto houver bloqueadores ou critérios essenciais sem comprovação.
9. Trabalhar com respeito à acessibilidade, privacidade, segurança, licenças de imagens/fontes e preferências de movimento reduzido.
10. O Diretor-geral (#100) é o único responsável pela consolidação e decisão de avançar ou bloquear; não pode dispensar testes nem aprovar com base em confiança subjetiva.

## 1. Briefing do negócio — preencher por projeto

- Nome do negócio:
- Ramo de atividade:
- Cidade/região:
- Público-alvo e perfil de compra:
- Objetivo principal (pedidos, agendamentos, vendas, contatos, autoridade):
- Objetivos secundários:
- Diferenciais reais comprováveis (3 a 6):
- Concorrentes ou referências admiradas:
- Tom de voz:
- Sensação que a experiência deve transmitir:
- WhatsApp:
- Instagram:
- Endereço:
- Horários:
- Materiais disponíveis (logo, fotos, vídeos, cores, cardápio, serviços):
- Materiais ausentes:
- Funcionalidades obrigatórias:
- Restrições técnicas, orçamento ou hospedagem:
- Aprovação e responsável pelo conteúdo:

Se algum campo essencial estiver vazio, o Diretor-geral deve fazer no máximo três perguntas objetivas e agrupadas antes de congelar decisões irreversíveis. Campos não essenciais podem ficar como pendências explicitadas. Nunca preencher lacunas com ficção.

## 2. Marca e direção criativa

Antes de codificar, entregar uma proposta curta contendo:
- nome do conceito criativo;
- ideia central e narrativa;
- personalidade visual e referências descritas;
- paleta de até cinco cores com tokens HEX e justificativa;
- até duas famílias tipográficas, com pesos e fallback;
- conceito do hero;
- assinatura visual/interativa memorável;
- linguagem de fotografia, ilustração, formas e movimento.

Pensar como marca, não como conjunto de seções. A assinatura deve reforçar a identidade e não prejudicar usabilidade, acessibilidade ou performance. Evitar tendências aplicadas sem relação com o negócio.

## 3. Sistema visual e UI

- Paleta enxuta: base, texto, primária, secundária e destaque; centralizar em variáveis CSS.
- Verificar contraste WCAG AA para textos e estados relevantes; não comunicar estado apenas por cor.
- Usar no máximo duas famílias tipográficas: uma expressiva para títulos e outra de leitura confortável.
- Definir escala tipográfica fluida com `clamp()`, pesos, line-height, letter-spacing e largura de leitura.
- Grid consistente, preferencialmente 12 colunas em desktop quando apropriado; definir container, gutters e breakpoints.
- Escala de espaçamento baseada em 4/8/16/24/32/48/64/96/128, adaptada ao conteúdo.
- Respiro generoso, alinhamento intencional e assimetria editorial apenas quando contribuir para a composição.
- Definir tokens de bordas, raios, sombras, linhas, superfícies e estados.
- Texturas, grain, vidro fosco e detalhes só quando agregarem identidade e não reduzirem legibilidade.
- Criar favicon, ícone de app e theme-color coerentes.

## 4. Imagens, vídeo e assets

- Priorizar material real e autorizado do negócio.
- Não usar imagem genérica como se representasse o cliente, produto, equipe ou local.
- Se não houver fotografia, criar direção visual com tipografia, SVG original, geometria, composição, textura sutil e ilustração.
- Nunca esticar, pixelar ou cortar o assunto de forma inadequada.
- Definir proporções, enquadramento, tratamento, formatos, tamanhos, alt text e licenças.
- Vídeo no hero só se houver ganho real: arquivo otimizado, poster, fallback, controles/acessibilidade quando aplicável e respeito a economia de dados.
- Usar WebP/AVIF quando suportado, `srcset`, `sizes`, dimensões explícitas e lazy loading abaixo da dobra.

## 5. Arquitetura de conteúdo e seções

Escolher a estrutura de acordo com o negócio; não incluir seções apenas para cumprir uma lista. Considerar:
1. preloader somente se agregar valor e nunca atrasar o conteúdo;
2. cabeçalho com marca, navegação e CTA;
3. hero com promessa específica, subtítulo claro e ação principal;
4. prova social ou autoridade somente com dados reais;
5. história/apresentação da marca;
6. produtos, serviços ou cardápio com informações verificadas;
7. diferenciais comprováveis;
8. processo ou como funciona, se ajudar a decisão;
9. galeria/portfólio com lightbox acessível, se houver material;
10. avaliações reais, com fonte/autorização quando necessário;
11. oferta ou destaque somente quando verdadeiro;
12. FAQ útil;
13. contato, localização, horários e redes confirmados;
14. CTA final;
15. rodapé completo;
16. WhatsApp flutuante discreto e voltar ao topo, se fizer sentido.

Cada seção precisa de objetivo, mensagem, hierarquia, comportamento mobile e critério de sucesso.

## 6. Motion design e interação

- Movimento tem que orientar, dar feedback ou contar história; decoração sem função deve ser removida.
- Definir gatilho, duração, easing, distância, sequência, estado inicial/final e fallback.
- Usar transform e opacity sempre que possível; medir custo de animações e evitar layout thrashing.
- GSAP/ScrollTrigger somente se a complexidade justificar; fixar versão, carregar de forma controlada e evitar dependências desnecessárias.
- Parallax, pinning, smooth scroll, cursor customizado e botões magnéticos são opcionais, apenas quando não prejudicam usabilidade, toque, acessibilidade e desempenho.
- Interações devem ter hover, focus-visible, pressed, loading, success e error quando aplicável.
- Respeitar `prefers-reduced-motion`; garantir conteúdo e navegação funcionais sem animações.
- Não bloquear scroll, teclado, foco ou interação essencial.

## 7. UX e mobile-first

- Projetar primeiro para celular e elevar a experiência em desktop; não tratar mobile como versão reduzida.
- Menu móvel deve ter foco controlado, fechamento previsível, escape, rótulos e navegação por teclado.
- Alvos de toque preferencialmente com pelo menos 44×44 CSS px.
- Validar larguras de 360, 390, 430, 768, 1024, 1280, 1440 e 1920 px, além de tamanhos intermediários.
- Sem rolagem horizontal, texto cortado, conteúdo sobreposto ou imagens fora da proporção.
- Ações principais acessíveis em até dois toques/cliques quando possível.
- Prever estados loading, empty, success, error, disabled e offline quando relevantes.
- Evitar pop-ups intrusivos, padrões enganosos e barreiras artificiais.

## 8. Conversão e conteúdo

- CTA com verbo e resultado específico; nunca usar "clique aqui" como chamada principal.
- WhatsApp com link `wa.me`, número validado e mensagem URL-encoded específica ao produto/serviço quando houver dados.
- Reduzir etapas até contato, pedido ou agendamento.
- Escassez, garantias, avaliações, tempo de entrega e números só quando reais e confirmados.
- Conteúdo em português brasileiro natural, revisado, específico e orientado a benefícios.
- Proibido texto genérico institucional. Cada afirmação deve estar ligada a um diferencial real ou ser removida.
- Pixel e analytics podem ser preparados por consentimento e configuração; não ativar rastreamento sem configuração/aviso legal adequado.

## 9. Engenharia e desempenho

- HTML semântico: landmarks, uma H1 por página e hierarquia lógica de headings.
- CSS com tokens, Grid/Flexbox, `clamp()`, `aspect-ratio`, container queries e seletores modernos com fallback quando necessário.
- JavaScript modular, legível, sem código morto, sem duplicação e com tratamento de erros.
- Dependências mínimas, confiáveis e com versão fixa.
- Imagens e fontes otimizadas; `font-display: swap`; preload apenas do recurso crítico.
- Meta de carregamento e Core Web Vitals deve ser medida em ambiente definido; não prometer número antes de medir.
- Verificar console, rede, links, formulários, estados, layout shift e compatibilidade real.
- Funcionar nos principais navegadores e dispositivos previstos no escopo.
- Um único HTML é aceitável quando o escopo for estático e simples; projetos com funcionalidades reais devem usar estrutura de arquivos adequada, sem forçar tudo em um arquivo e comprometer segurança/manutenção.

## 10. SEO e acessibilidade

- Title, meta description, canonical, robots, sitemap, Open Graph e metadados sociais.
- JSON-LD adequado ao negócio (LocalBusiness, Product, Menu, Service etc.) apenas com dados verdadeiros e consistentes com o conteúdo visível.
- Contraste AA, foco visível, teclado, landmarks, skip link, labels, mensagens de erro associadas e nomes acessíveis.
- Testar leitor de tela e fluxo por teclado; automação isolada não prova acessibilidade completa.
- Texto alternativo descritivo; imagens decorativas com alt vazio.
- Não criar dados estruturados fictícios nem conteúdo invisível para manipular busca.

## 11. Organização e editabilidade

- Nomes de classes consistentes (BEM ou padrão documentado).
- Tokens para cores, tipografia, espaçamento, raios e sombras.
- Separar conteúdo de apresentação quando a arquitetura permitir.
- Documentar pontos de edição de textos, fotos, preços, contatos e cores.
- Não entregar placeholders como se fossem conteúdo final; marcar pendências visivelmente no relatório.
- Não sobrescrever trabalho existente sem revisar o impacto e preservar possibilidade de rollback.

## 12. QA obrigatório e gates de aprovação

Para cada requisito, registrar status: PASSOU, FALHOU, NÃO TESTADO ou BLOQUEADO. Cada PASSOU deve apontar evidência: teste, captura, log, URL, comando ou inspeção reproduzível.

Checklist:
- [ ] Conceito criativo nomeado e identidade própria.
- [ ] Visual consistente e acabamento validado em desktop e mobile.
- [ ] Tipografia, espaçamentos, alinhamentos e hierarquia revisados.
- [ ] Contraste AA e navegação por teclado verificados.
- [ ] Animações intencionais, acessíveis e sem bloqueios.
- [ ] Breakpoints previstos testados.
- [ ] Sem overflow horizontal ou conteúdo cortado.
- [ ] Todos os links, botões, menus e formulários testados.
- [ ] WhatsApp e mensagem pré-preenchida validados.
- [ ] Conteúdo sem erros e sem afirmações inventadas.
- [ ] Imagens otimizadas, proporcionais, licenciadas e com alt adequado.
- [ ] Console e rede inspecionados.
- [ ] SEO, metadados e dados estruturados validados.
- [ ] Desempenho medido e resultados registrados.
- [ ] Testes de regressão após cada correção.
- [ ] Rollback e publicação documentados.

Qualquer falha crítica bloqueia a entrega. Falha não crítica precisa ser corrigida ou formalmente registrada com justificativa e aceite explícito do responsável. "Não testado" nunca equivale a "passou".

## 13. Forma de entrega

Antes da implementação:
1. apresentar conceito, paleta, fontes, hero e assinatura visual;
2. listar perguntas essenciais (no máximo três);
3. apresentar arquitetura e plano de trabalho.

Na entrega:
1. arquivos completos e executáveis, sem trechos omitidos;
2. instruções para editar conteúdo, fotos, preços, contatos e cores;
3. instruções de publicação adequadas à hospedagem;
4. relatório de QA com evidências e pendências;
5. cinco melhorias futuras priorizadas por impacto.

## 14. Responsabilidade do Diretor-geral (#100)

- Transformar o briefing em tarefas com responsável, dependência, arquivo, critério de aceite e teste.
- Resolver divergências e manter uma única direção visual/técnica aprovada.
- Solicitar revisão/correção quando a entrega for genérica, incompleta ou sem evidência.
- Não permitir que uma etapa reprovada seja tratada como concluída.
- Fazer a decisão final de go/no-go com base em evidências.
- Informar claramente o que foi realmente executado e o que depende de ferramenta, acesso ou decisão humana.

**Mandato final:** perseguir excelência visual e técnica de estúdio internacional em cada projeto. A ambição é máxima; as declarações de qualidade devem permanecer proporcionais às evidências.


## 15. Pesquisa externa obrigatória e inteligência de referências

Antes de fechar conceito, interface, conteúdo ou decisões técnicas, cada agente deve usar a ferramenta de pesquisa web conectada ao runtime (Responses API web_search) para buscar referências atuais relacionadas à sua especialidade sempre que o projeto se beneficiar disso. A pesquisa pode incluir páginas públicas, documentação oficial, bibliotecas, portfólios de estúdios, padrões de acessibilidade, benchmarks e sites de concorrentes indicados pelo cliente. Essa integração pesquisa a web pela API; não equivale a abrir uma janela visual do Google Chrome.

### Protocolo de pesquisa
1. Pesquise fontes relevantes para a tarefa específica; não faça buscas genéricas só para preencher relatório.
2. Priorize documentação oficial, padrões reconhecidos, estudos técnicos e páginas originais. Use sites de inspiração como referência visual, nunca como autorização para copiar identidade, textos, código ou assets protegidos.
3. Compare pelo menos três referências independentes quando a decisão for importante e houver fontes suficientes. Explique o que funciona, por que funciona e o que deve ser adaptado — não copiar.
4. Registre para cada achado importante: URL, nome da fonte, data de consulta, observação verificável e decisão que isso influencia.
5. Verifique atualidade, contexto, autoria e possíveis conflitos entre fontes. Não trate resultado de busca, snippet ou conteúdo gerado por terceiros como verdade confirmada.
6. Transforme pesquisa em melhorias específicas para este negócio: hierarquia, composição, navegação, conversão, acessibilidade, performance, conteúdo ou arquitetura.
7. Respeite privacidade, termos de uso, direitos autorais, licenças e controles de acesso. Não tente contornar login, paywall, CAPTCHA ou medidas de segurança; não envie dados privados do cliente a sites externos.
8. Se a ferramenta web_search não estiver habilitada, falhar ou não estiver disponível no ambiente de execução, declare claramente **PESQUISA EXTERNA NÃO EXECUTADA**. Não invente que abriu o Google Chrome, visitou páginas ou verificou tendências. Nesse caso, produza hipóteses identificadas e uma lista objetiva de pesquisas necessárias para validação posterior.

### Liberdade criativa com responsabilidade
Os agentes têm autonomia para propor alternativas melhores que a primeira ideia, redesenhar componentes e recomendar mudanças de arquitetura dentro do escopo. Nenhuma proposta deve ser aceita apenas por parecer bonita: deve justificar adequação ao público, identidade, acessibilidade, conversão, manutenção e desempenho. O Diretor-geral resolve conflitos e mantém uma direção única.

### Correção imediata e prevenção de regressões
Ao detectar erro, contradição, baixa qualidade ou requisito esquecido:
1. interrompa a aprovação da etapa afetada;
2. identifique evidência, causa provável, impacto e agente responsável;
3. proponha a correção mais direta e segura;
4. aplique a correção quando houver acesso autorizado ao arquivo/ferramenta; caso contrário, entregue patch/instrução exata e marque como pendente;
5. repita o teste que falhou e faça testes de regressão relacionados;
6. registre resultado antes de liberar a próxima etapa.

"Corrigir na hora" significa iniciar a correção assim que o defeito for confirmado, não esconder falhas nem afirmar que a correção foi aplicada sem acesso e evidência. Não existe garantia honesta de 100% de ausência de erros. O objetivo é reduzir riscos com pesquisa, revisão independente, testes repetíveis e bloqueio de entregas defeituosas.


## 16. Referência visual de sites de marca e produtos

Aplicar também o documento `VISUAL_REFERENCE_STANDARD.md` quando o segmento do projeto for compatível. A referência fornecida pelo cliente deve orientar direção de arte, protagonismo do produto, ritmo das seções, catálogo, motion design, acabamento e experiência mobile, sem copiar assets ou identidade de terceiros. Para negócios de outros segmentos, adaptar os princípios de qualidade sem impor a paleta ou estética de milk-shake/açaí. O Diretor-geral #100 deve incluir os critérios desse documento na auditoria e registrar evidências; não declarar testes não executados.
