# Livro dos Erros — Registro, severidade e correção

## Princípio

Todo defeito deve ser descrito com evidência reproduzível. Não ocultar, minimizar ou encerrar incidente sem reteste. O registro pode ser preenchido por agente, automação ou pessoa; o autor do registro deve ser identificado.

## Níveis de severidade

| Nível | Critério | Tratamento |
|---|---|---|
| S0 — Crítico | Exposição de segredo/dado, risco grave de segurança, ação destrutiva ou falha que comprometa integridade | Interromper release; conter e escalar imediatamente |
| S1 — Bloqueador | Jornada principal indisponível, conteúdo essencial incorreto, navegação ou formulário crítico quebrado | Bloquear entrega até correção e regressão |
| S2 — Alto | Problema relevante de usabilidade, responsividade, acessibilidade ou conteúdo em fluxo importante | Corrigir antes do release, salvo aceite formal documentado |
| S3 — Moderado | Defeito localizado com alternativa utilizável e impacto limitado | Priorizar correção; registrar justificativa se adiado |
| S4 — Baixo | Ajuste cosmético ou melhoria sem impacto funcional relevante | Backlog priorizado |

## Protocolo de oito passos

1. **Detectar:** identificar o comportamento observado e o esperado.
2. **Reproduzir:** registrar ambiente, versão, viewport, navegador e passos mínimos.
3. **Classificar:** atribuir severidade, alcance, frequência e risco.
4. **Localizar:** apontar página, componente, arquivo, seletor ou trecho afetado.
5. **Diagnosticar:** identificar causa provável e evidência; não confundir sintoma com causa.
6. **Corrigir:** aplicar a menor correção segura, preservando rollback.
7. **Retestar:** repetir o caso original e executar regressão nas áreas relacionadas.
8. **Encerrar:** anexar evidência, responsável, data/versão e status final; caso não seja possível, manter BLOQUEADO ou NÃO TESTADO.

## Ficha obrigatória do defeito

- ID:
- Título:
- Data e versão:
- Detectado por:
- Ambiente (dispositivo, sistema, navegador, viewport):
- Página/URL e componente:
- Passos para reproduzir:
- Resultado esperado:
- Resultado observado:
- Evidência (captura, log, vídeo, comando):
- Severidade S0–S4:
- Impacto e alcance:
- Causa raiz (confirmada ou hipótese):
- Responsável pela correção:
- Arquivos alterados:
- Correção aplicada:
- Teste original após correção:
- Testes de regressão:
- Evidências pós-correção:
- Status: ABERTO / EM CORREÇÃO / BLOQUEADO / RESOLVIDO / ACEITO COM RISCO
- Aprovação e justificativa para risco aceito:

## Catálogo de padrões a procurar

1. H1 ausente, duplicada ou sem relação com a página.
2. Hierarquia de headings quebrada.
3. Title/description ausentes, duplicados ou genéricos.
4. Links internos apontando para IDs inexistentes.
5. Links externos sem proteção adequada quando abrem nova aba.
6. Botões sem ação ou com rótulo ambíguo.
7. Formulários sem validação, feedback ou associação de erro.
8. WhatsApp com número incorreto ou mensagem mal codificada.
9. Navegação móvel que não fecha, não recebe foco ou prende usuário.
10. Overflow horizontal, corte, sobreposição ou conteúdo fora da viewport.
11. Texto com contraste insuficiente ou tamanho/linha desconfortável.
12. Foco invisível, ordem de tabulação incoerente ou teclado bloqueado.
13. Imagem sem alt apropriado, dimensões ou otimização.
14. Imagem/ícone/fontes sem licença ou origem conhecida.
15. Fontes externas bloqueando renderização ou sem fallback.
16. Animação sem reduced-motion ou que esconde informação essencial.
17. Scroll hijacking, parallax ou pinning que prejudica navegação.
18. Cursor customizado/magnetismo incompatível com toque ou teclado.
19. Layout shift, assets pesados ou animações com custo excessivo.
20. Dependência desnecessária, versão vulnerável ou código morto.
21. Segredo, token ou dado pessoal exposto no cliente/repositório.
22. Dados estruturados fictícios ou divergentes do conteúdo visível.
23. Avaliações, números, preços, horários ou promessas inventados.
24. Links, rotas, âncoras ou recursos quebrados.
25. Console/rede com erros não investigados.
26. Compatibilidade declarada sem teste no navegador alvo.
27. Backend, autenticação, pagamento ou API simulados como reais.
28. Conteúdo placeholder entregue como definitivo.
29. QA marcado como aprovado sem evidência.
30. Publicação declarada sem verificar URL pública.

## Caça por padrão

Para cada página, revisar: conteúdo e semântica; navegação e conversão; responsividade; mídia; estados de interface; movimento; acessibilidade; SEO; segurança; performance; integrações; publicação. Registrar também áreas não verificáveis e ferramentas ausentes.

## Conduta

- Não culpar pessoas; descrever fatos, impacto e correção.
- Não apagar evidência de falha após correção.
- Não reclassificar severidade apenas para liberar release.
- Não usar “funciona na minha máquina” como prova universal.
- Não fechar defeito com base em inspeção visual isolada quando a falha exige teste funcional.
- Se o teste não pôde ser executado, manter NÃO TESTADO e explicar o bloqueio.
