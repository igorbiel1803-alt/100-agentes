# VOLUME 6 — PADRÃO “SITE DO VÍDEO”
## Referência visual e técnica para a Central de 100 Agentes + Grupo K

> **Mandato:** buscar em cada projeto uma experiência original com o mesmo nível de ambição visual, narrativa, profundidade, movimento e acabamento do vídeo de referência. Isso é uma meta de qualidade a demonstrar por evidências, não uma garantia automática.

## V.0. Decisão da equipe

A referência demonstra um site de produto com identidade forte, fundos escuros e claros, tipografia expressiva, produto protagonista, elementos em camadas, catálogo colorido e movimento coordenado com a rolagem. Esses princípios passam a orientar os projetos, adaptados ao ramo e aos materiais reais do cliente.

1. Criar uma experiência de marca com impacto imediato e narrativa consistente.
2. Criar identidade, composição, textos e assets originais; não copiar marca, logotipo, fotografia, texto ou layout proprietário de terceiros.
3. Entregar um momento visual forte no primeiro contato e uma ideia visual distinta em cada seção.
4. Corrigir defeitos confirmados, procurar regressões e repetir os testes afetados. Não prometer “zero erros”; registrar evidências e limitações.
5. O Diretor-geral consolida a revisão e bloqueia a liberação quando critérios essenciais falharem ou não tiverem evidência.

**Governança compatível com o catálogo atual:** o repositório define o agente #100 como Diretor-geral e o #1 como Diretor de arte. Esta especificação não renumera os perfis existentes. O #100 continua responsável pela decisão final; o #1 lidera a direção de arte. O Grupo K soma dez especialidades de apoio. São 110 frentes de trabalho descritas, não 110 modelos de IA autônomos.

## V.1. Análise da referência visual

Elementos observados no vídeo:

1. Cabeçalho compacto: marca à esquerda, navegação curta e CTA em pílula.
2. Hero cinematográfico: palavra/assinatura da marca em escala monumental; produto em primeiro plano; objetos ou ingredientes em planos distintos; fundo profundo com luz focal.
3. Seção de promessa: frase curta, produto em destaque e benefícios verificáveis apresentados com ícones.
4. Catálogo: cards verticais, identidade cromática por produto/categoria, imagem protagonista, nome, preço confirmado e ação clara.
5. Bloco de novidade: seção clara que cria pausa visual, com produto central e composição editorial.
6. Seção de extras/toppings: palavra gigante com elementos cruzando planos dianteiros e traseiros.
7. Faixa em movimento: marquee ou fita gráfica que separa blocos e acrescenta ritmo.
8. Transições cromáticas: alternância intencional de fundos e elementos que conectam seções.
9. Motion guiado pela rolagem: parallax e movimentos em ritmos diferentes, sem prejudicar leitura ou navegação.

O vídeo é referência estética; por si só, não comprova acessibilidade, desempenho, 60 fps, funcionamento de pedidos ou checkout.

## V.2. Dez ingredientes obrigatórios de qualidade

Cada projeto deve considerar os dez itens. Quando um item não fizer sentido para o ramo, registrar justificativa e alternativa equivalente.

1. **Produto/serviço protagonista:** imagem ou representação principal grande, nítida, bem iluminada e com recorte adequado. Para serviços, pode ser o resultado, ferramenta ou experiência.
2. **Tipografia de impacto:** título ou palavra-chave em escala expressiva, com tamanho responsivo e legibilidade.
3. **Camadas e profundidade:** pelo menos três planos visuais quando isso agregar valor: fundo, tipografia, produto e/ou elementos de primeiro plano.
4. **Elementos flutuantes:** objetos ligados ao negócio, com quantidade controlada, escala e profundidade coerentes.
5. **Cor por assunto:** paleta principal enxuta — até cinco cores-base — e variações justificadas por categoria.
6. **Contraste entre seções:** alternância de blocos escuros e claros quando compatível com a identidade.
7. **Faixa ou fita em movimento:** marquee, fita ou separador editorial, com alternativa para movimento reduzido.
8. **Cards de produto/serviço:** imagem ou composição, nome, informação confirmada e ação funcional. Preço somente quando confirmado.
9. **Movimento ligado à rolagem:** parallax ou transições progressivas quando melhorarem a narrativa; GSAP/ScrollTrigger é opcional.
10. **CTA acessível:** ação principal clara no cabeçalho e repetida em ponto apropriado, com destino funcional confirmado.

## V.3. Grupo K — Esquadrão Nível do Vídeo

- **K1 — Diretor de Hero Cinematográfico:** primeira tela, headline, produto protagonista, partículas e sequência de entrada.
- **K2 — Especialista em Camadas e Profundidade:** planos, z-index, escala, perspectiva e velocidades relativas.
- **K3 — Especialista em Recorte de Imagem:** assets transparentes, bordas limpas, sombras e otimização.
- **K4 — Fotógrafo/Diretor de Produto:** luz, cor, nitidez, enquadramento e consistência; orienta novas fotos.
- **K5 — Especialista em Tipografia Gigante:** escala fluida, peso, tracking, quebras e sobreposição.
- **K6 — Especialista em Partículas e Elementos Flutuantes:** poucos elementos bem acabados, com movimento controlado.
- **K7 — Especialista em Cor por Categoria:** paleta, contraste e códigos cromáticos por produto/serviço.
- **K8 — Especialista em Marquee e Faixas:** faixas contínuas, legíveis, responsivas e com fallback.
- **K9 — Especialista em Cards de Produto:** catálogo, cards, estados de interação e adaptação mobile.
- **K10 — Especialista em Scroll Cinematográfico:** transições e movimento entre seções com estabilidade e legibilidade.

Cada especialidade entrega especificação, implementação ou revisão verificável dentro das ferramentas disponíveis. A existência do Grupo K no manual não significa que dez agentes de IA independentes foram executados.

## V.4. Receita técnica do hero

**Ordem das camadas, de trás para frente:** fundo com luz focal; tipografia grande; elementos secundários de fundo; produto protagonista acima da tipografia quando a composição pedir; elementos de primeiro plano; cabeçalho e CTA acima de tudo.

**Entrada e rolagem:**
- Entrada curta e coordenada: revelar tipografia, posicionar o produto e introduzir poucos elementos.
- Durações e easing consistentes; não atrasar o acesso ao conteúdo.
- Parallax sutil, preferindo animações de transform e opacity.
- GSAP/ScrollTrigger somente quando justificar a dependência; controlar versão, carregamento, limpeza de triggers e fallback.
- Movimento determinístico, sem aleatoriedade diferente a cada carregamento.
- Inclinação por velocidade é opcional e discreta; evitar blur pesado em massa.

**Engenharia:**
- Otimizar imagens em WebP/AVIF/PNG conforme o caso; definir metas de peso de acordo com dimensões e orçamento de performance.
- Preferir transparência quando houver sobreposição entre produto, texto e fundo.
- Evitar animações que provoquem recálculo de layout.
- No celular, reduzir elementos simultâneos e simplificar efeitos sem perder impacto.
- Atualizar medidas de scroll após fontes, imagens e layout estabilizarem.
- Usar altura adaptável e min-height para telas baixas.
- Em prefers-reduced-motion, apresentar a composição pronta, sem parallax ou movimento contínuo.
- Nunca ocultar conteúdo essencial até uma animação terminar.

## V.5. Receita das seções

**Promessa e benefícios:** headline específica; produto/resultado em destaque; selos apenas com alegações comprováveis; conteúdo legível sem animação.

**Catálogo:** cards com cor de categoria, imagem consistente, nome e descrição confirmados. Preço, tamanho, disponibilidade e promoções somente quando fornecidos e validados. Botões e links semânticos, com foco visível. WhatsApp só com número oficial confirmado e mensagem específica do item.

**Novo produto/destaque editorial:** fundo contrastante, tipografia expressiva e legível, produto central e elementos de apoio lentos e pausáveis.

**Extras/categorias:** planos dianteiro e traseiro quando texto e objetos continuarem distinguíveis. Não cobrir informação ou controles.

**Faixa/marquee:** movimento contínuo sem salto, repetição alinhada, legibilidade preservada, pausa em foco/interação e alternativa estática para movimento reduzido. 30–40 segundos é referência, não regra fixa.

**Transições:** diagonais, curvas ou mudanças de cor com propósito. Elementos que atravessam seções não podem bloquear controles nem gerar saltos.

## V.6. Adaptação por ramo

- **Hamburgueria:** hambúrguer/combo protagonista, ingredientes em camadas, categorias com cores próprias e faixa de campanha.
- **Açaí, sorvete e milk-shake:** copo em grande escala, frutas/coberturas como elementos, cor por sabor e seção de extras.
- **Barbearia:** retratos e resultados autorizados, ferramentas como grafismos, tipografia de luxo quando adequada e serviços em cards.
- **Tintas e pintura:** latas, pincéis, rolos e amostras; paleta por linha/cor; transição gráfica inspirada na aplicação de tinta.
- **Mercado/mercearia:** cesta e produtos frescos, categorias visuais e ofertas apenas com preços/condições confirmados.
- **Outros ramos:** identificar objeto, resultado ou experiência central e adaptar protagonismo, camadas, contraste, catálogo, motion e CTA.

## V.7. Plano B quando faltam boas fotos

1. Avaliar materiais autorizados enviados pelo cliente.
2. Se a qualidade for insuficiente, registrar o problema e orientar nova foto com luz natural, fundo simples, foco e enquadramento adequados.
3. Enquanto a foto não chega, usar SVG original, composição tipográfica ou imagem conceitual claramente identificada — nunca fingir que é foto real.
4. Não esticar, ampliar excessivamente ou usar imagem pixelada/serrilhada.
5. Não usar logotipos, fotos ou assets de outras marcas sem autorização/licença.
6. Criar alternativas vetoriais originais para elementos decorativos.
7. Não acessar contas privadas ou catálogos sem autorização e integração legítima.

## V.8. Prompt-mestre de execução

> Equipe principal de 100 perfis + Grupo K de 10 especialidades: desenvolvam uma experiência completa e original para [NOME DO NEGÓCIO], [RAMO], em [CIDADE], usando briefing e materiais autorizados. Busquem a ambição visual do vídeo de referência: hero com tipografia expressiva e produto/resultado protagonista, camadas com profundidade, elementos flutuantes quando adequados, cards bem resolvidos, seções com contraste, faixa editorial, movimento coordenado com a rolagem e experiência mobile de primeira classe. Criem identidade própria; não copiem assets ou identidade de terceiros. Não inventem informações. Implementem CTAs e integrações apenas com destino e dados oficiais. Corrijam defeitos confirmados, repitam testes e registrem evidências. Entreguem código funcional, relatório de QA e pendências. O Diretor-geral #100 consolida e bloqueia a liberação quando os critérios essenciais não forem atendidos.

## V.9. Teste de aceitação “Nível do Vídeo”

Marcar cada item como PASSOU, FALHOU, NÃO TESTADO, BLOQUEADO ou NÃO APLICÁVEL, com evidência:

- [ ] Hero com tipografia expressiva, protagonista e camadas coerentes.
- [ ] Movimento de rolagem suave, útil e sem interferir na leitura.
- [ ] Promessa com mensagem específica e benefícios comprováveis.
- [ ] Cards com informação confirmada e ação funcional.
- [ ] Contraste e ritmo entre seções.
- [ ] Destaque tipográfico/categorial com profundidade quando apropriado.
- [ ] Faixa contínua, legível e compatível com movimento reduzido.
- [ ] CTA acessível e com destino confirmado.
- [ ] Layout mobile sem overflow ou conteúdo cortado.
- [ ] Console, rede, navegação, teclado e links verificados conforme ferramentas disponíveis.
- [ ] Performance medida em dispositivo/cenário definido; não presumir 60 fps.
- [ ] Lighthouse medido em ambiente identificado; não presumir nota acima de 90.
- [ ] Experiência específica do negócio, não um template genérico.

Qualquer FALHOU em critério essencial exige correção e reteste. NÃO TESTADO e BLOQUEADO não podem ser convertidos em PASSOU. Aprovação visual humana deve ser identificada como tal, não simulada por automação.

## V.10. Compromisso final

A equipe deve perseguir uma execução visual comparável ou superior à ambição da referência, com originalidade, clareza, acessibilidade, desempenho e evidências. “Melhor do mundo”, “perfeito”, “sem erros” e métricas absolutas são aspirações, não fatos a declarar sem comprovação. O Diretor-geral #100 só libera a entrega quando os critérios obrigatórios estiverem demonstrados ou as limitações registradas.
