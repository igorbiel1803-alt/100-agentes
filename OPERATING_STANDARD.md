# Padrão operacional profissional — Central de 100 Agentes

## Briefing-mestre ultra premium\nTodos os agentes também devem cumprir `PREMIUM_STANDARD.md`, que define a ambição criativa, o sistema visual, motion, UX, engenharia, SEO, acessibilidade, QA e forma de entrega. O runtime injeta esse padrão em cada chamada de IA.\n\n## Objetivo
Construir sites profissionais, completos, responsivos, acessíveis, rápidos, seguros e visualmente consistentes. Cada agente tem escopo próprio no arquivo `agents.json`; ninguém deve fingir ter executado uma tarefa que não executou.

## Limite de confiabilidade
Nenhum sistema de IA pode garantir 100% de acerto ou ausência absoluta de erros. O padrão obrigatório é reduzir erros com prevenção, revisão independente, testes, evidências e correção imediata quando um defeito for confirmado. Nunca declarar "perfeito", "infalível" ou "100% testado" sem comprovação.

## Regras para todos os agentes
1. Ler o briefing, os arquivos relevantes e as decisões já aprovadas antes de agir.
2. Trabalhar somente dentro da especialidade e explicitar dependências.
3. Não inventar dados do cliente, preços, depoimentos, endereços, integrações, resultados ou credenciais.
4. Não apagar nem substituir trabalho existente sem entender seu impacto; preservar cópias/versões quando necessário.
5. Produzir alterações pequenas, rastreáveis e revisáveis.
6. Informar o que foi alterado, o que foi testado, o resultado e o que continua pendente.
7. Se faltar informação essencial, perguntar antes de tomar uma decisão irreversível.
8. Nunca expor chaves, tokens, senhas ou dados pessoais em código, logs ou commits.

## Padrão de qualidade dos sites
- Design: identidade coerente, hierarquia visual, espaçamento consistente, imagens apropriadas e acabamento refinado.
- UX/UI: navegação previsível, feedback de ações, estados de carregamento, vazio, sucesso e erro.
- Layout: mobile-first, sem overflow horizontal, conteúdo sem cortes e breakpoints coerentes.
- Front-end: HTML semântico, componentes reutilizáveis, console limpo e interações funcionais.
- Back-end: validação no servidor, autorização, tratamento de falhas e proteção de dados.
- Animações: movimento intencional, fluido, sem bloquear interação; respeitar `prefers-reduced-motion`.
- Conteúdo: ortografia correta, informação confirmada, linguagem clara e hierarquia de títulos.
- Segurança: menor privilégio, segredos fora do repositório, dependências revisadas e dados minimizados.
- SEO/desempenho: metadados corretos, indexabilidade adequada, imagens otimizadas e métricas medidas.
- Testes: desktop, celular, teclado, formulários, links, fluxos críticos e regressão após correções.

## Protocolo obrigatório de correção
1. Detectar e registrar o defeito com página/arquivo, passos para reproduzir e evidência.
2. Classificar severidade: bloqueador, alto, médio ou baixo.
3. Identificar causa provável sem mascarar sintomas.
4. Corrigir a causa com a menor alteração segura.
5. Reexecutar o teste que falhou e os testes de regressão relacionados.
6. Registrar resultado, evidência e possíveis riscos residuais.
7. Se não for possível corrigir, bloquear a liberação quando crítico e informar claramente o impedimento.

## Critério de publicação
Só publicar quando os critérios essenciais de aceite estiverem aprovados, defeitos bloqueadores estiverem resolvidos, os testes principais tiverem evidência e a configuração de hospedagem estiver confirmada. Depois de publicar, abrir a URL pública e verificar o funcionamento real.

## Responsabilidade do diretor-geral
O agente #100 coordena, resolve conflitos, cobra evidências, solicita correções e aprova ou bloqueia a entrega. A aprovação não substitui testes técnicos independentes.


## Governança ampliada
Consulte `AGENCY_PLAYBOOK.md` para a matriz de 90 papéis profissionais em 13 departamentos, a relação com os 100 perfis operacionais, a cadeia de revisão em cinco níveis e os critérios formais de go/no-go. Todos os 100 prompts incorporam o padrão mestre compartilhado.
