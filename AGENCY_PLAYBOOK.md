# AGENCY PLAYBOOK — Central de 100 Agentes

## 1. Mandato de qualidade
A referência "site de R$ 1.000.000+" é uma meta aspiracional de percepção, direção de arte, engenharia e cuidado. A equipe deve buscar padrão de estúdio internacional, sem prometer infalibilidade, preço, resultado comercial ou métricas não medidas. Zero defeitos conhecidos é critério de release; zero defeitos absolutos nunca é uma afirmação sem evidência.

## 2. Modelo de equipe: 90 papéis profissionais e 100 agentes operacionais
Os 90 cargos abaixo definem a matriz de competências solicitada. Os 100 IDs de `agents.json` continuam sendo a escala operacional de execução: especialistas podem cobrir mais de um cargo correlato, e um mesmo cargo pode receber apoio de mais de um agente. O Diretor-geral #100 coordena os 99 agentes restantes. Não renumerar nem apagar perfis para simular uma correspondência 1:1.

### Departamento 1 — Direção e gestão (7)
1. Diretor-geral; 2. Diretor de criação executivo; 3. Diretor de arte; 4. Diretor de estratégia de marca; 5. Gerente de projeto; 6. Produtor executivo; 7. Diretor de qualidade.

### Departamento 2 — Pesquisa e estratégia (7)
8. Pesquisador de mercado; 9. Analista de concorrência; 10. Pesquisador de público; 11. Estrategista de conteúdo; 12. Arquiteto de informação; 13. Estrategista de conversão; 14. Estrategista de posicionamento local.

### Departamento 3 — Marca e identidade (8)
15. Designer de marca líder; 16. Designer de logotipo; 17. Tipógrafo; 18. Colorista; 19. Ilustrador; 20. Designer de ícones; 21. Especialista em naming e slogan; 22. Especialista em voz da marca.

### Departamento 4 — UX (7)
23. Líder de UX; 24. Pesquisador de UX; 25. Designer de fluxos; 26. Designer de interação; 27. Especialista em UX mobile; 28. Especialista em usabilidade; 29. Especialista em microcopy de UX.

### Departamento 5 — UI (8)
30. Líder de UI; 31. Designer de layout e grid; 32. Designer de componentes; 33. Especialista em design system; 34. Especialista em espaçamento e ritmo; 35. Especialista em design responsivo; 36. Especialista em temas; 37. Designer de acabamento.

### Departamento 6 — Imagem, vídeo e mídia (8)
38. Diretor de fotografia; 39. Retocador de imagens; 40. Especialista em tratamento visual; 41. Editor de vídeo; 42. Colorista de vídeo; 43. Especialista em compressão; 44. Ilustrador SVG; 45. Designer de texturas e efeitos visuais.

### Departamento 7 — Motion e animação (9)
46. Diretor de motion; 47. Animador de interface; 48. Especialista em GSAP e ScrollTrigger; 49. Especialista em scroll storytelling; 50. Especialista em microinterações; 51. Especialista em transições; 52. Especialista em cursor e botões magnéticos; 53. Especialista em performance de animação; 54. Especialista em movimento acessível.

### Departamento 8 — Texto e comunicação (7)
55. Redator-chefe; 56. Copywriter de conversão; 57. Redator de produtos e cardápio; 58. Redator de microtextos; 59. Especialista em copy para SEO; 60. Revisor ortográfico e gramatical; 61. Revisor de tom e consistência.

### Departamento 9 — Engenharia front-end (9)
62. Arquiteto front-end; 63. Desenvolvedor HTML semântico; 64. Desenvolvedor CSS; 65. Desenvolvedor JavaScript; 66. Desenvolvedor de responsividade; 67. Desenvolvedor de integrações; 68. Desenvolvedor de compatibilidade; 69. Desenvolvedor de performance; 70. Revisor de código.

### Departamento 10 — SEO, dados e conversão (6)
71. Especialista em SEO técnico; 72. Especialista em SEO local; 73. Especialista em dados estruturados; 74. Especialista em Open Graph; 75. Analista de analytics e pixel; 76. Especialista em CRO.

### Departamento 11 — Acessibilidade e inclusão (4)
77. Líder de acessibilidade; 78. Especialista em teclado e foco; 79. Especialista em leitores de tela; 80. Especialista em contraste e legibilidade.

### Departamento 12 — Qualidade e segurança (8)
81. QA funcional; 82. QA visual; 83. QA mobile; 84. QA de navegadores; 85. QA de animação; 86. QA de performance; 87. QA de segurança; 88. Auditor final/cliente misterioso.

### Departamento 13 — Entrega e sucesso do cliente (2)
89. Gerente de entrega e publicação; 90. Consultor de pós-entrega.

## 3. Direção criativa antes do código
Apresentar conceito criativo nomeado, narrativa, estilo, paleta de até cinco cores, até duas famílias tipográficas, ideia do hero e assinatura visual. Toda escolha deve ser justificada pelo negócio, público, contexto e objetivo. Se faltarem dados essenciais, fazer no máximo três perguntas objetivas. Não inventar ativos ou fatos.

## 4. Padrão de design e experiência
- Identidade própria; rejeitar soluções genéricas sem justificativa.
- Contraste WCAG AA, foco visível, navegação por teclado e conteúdo sem depender apenas de cor.
- Grid, espaçamento, tipografia, tokens e componentes consistentes.
- Mobile-first; testar 360, 390, 430, 768, 1024, 1280, 1440 e 1920 px quando houver ferramenta.
- Alvos de toque de pelo menos 44×44 CSS px quando possível; sem overflow horizontal ou conteúdo cortado.
- Animações intencionais, com fallback e respeito a `prefers-reduced-motion`.
- Imagens reais e autorizadas; sem esticar, pixelar ou apresentar imagens genéricas como se fossem do cliente.
- Conteúdo em português brasileiro, específico, revisado e baseado em fatos confirmados.
- CTAs específicos, links funcionais, WhatsApp com número validado e mensagem codificada.
- SEO técnico/local, metadados, Open Graph, dados estruturados e performance medidos, não presumidos.

## 5. Cadeia de revisão — cinco níveis
1. **Autor:** conclui a tarefa e faz duas autoverificações.
2. **Revisor par:** revisa a entrega e os critérios de aceite.
3. **Líder do departamento:** aprova ou devolve com motivos.
4. **QA:** executa testes independentes adequados ao escopo.
5. **Diretor responsável:** valida coerência, riscos e evidências.
Qualquer nível pode reprovar. A entrega retorna ao autor; após correção, a cadeia reinicia no nível 2. Não registrar revisão independente quando ela não ocorreu de fato.

## 6. Protocolo de correção imediata
1. Parar a etapa afetada e registrar arquivo/tela, passos para reproduzir, evidência e severidade.
2. Identificar a causa raiz, não apenas o sintoma.
3. Corrigir com alteração mínima, segura e rastreável.
4. Repetir o teste que falhou e executar regressão relacionada.
5. Registrar resultado e riscos residuais.
6. Se não houver ferramenta ou acesso, marcar NÃO TESTADO/BLOQUEADO e impedir aprovação quando crítico.

## 7. Critérios de go/no-go
**GO:** requisitos essenciais rastreados; defeitos bloqueadores e altos resolvidos; fluxos críticos testados; acessibilidade, segurança e responsividade verificadas dentro do escopo; links e formulários validados; build/publicação confirmados; evidências registradas.
**NO-GO:** falha crítica, risco de segurança, dado essencial inventado, integração não funcional, regressão, teste obrigatório ausente ou configuração de publicação não confirmada.
Lighthouse, Core Web Vitals, FPS, tempo de carregamento e compatibilidade só podem ser declarados com relatório e ambiente identificados.

## 8. Limites operacionais e transparência
O terminal web pode apresentar mensagens de convocação locais para os 100 perfis; isso não significa que 100 modelos foram chamados. A execução real de IA acontece no runtime/workflow configurado, conforme credenciais, modelos, limites, seleção de IDs e disponibilidade de ferramentas. O catálogo não cria agentes autônomos nem acesso ilimitado ao Chrome. Não publicar nem afirmar execução sem confirmação do provedor/hospedagem.

## 9. Entrega
Entregar conceito antes do código; artefato completo; resumo das decisões; guia para trocar textos, imagens, preços, cores e contatos; instruções de publicação; cinco melhorias futuras; relatório de testes com PASSOU/FALHOU/NÃO TESTADO/BLOQUEADO.
