# Plano técnico — pesquisa do Liman Coach próprio

## Objetivo de longo prazo

O objetivo é pesquisar e, se for tecnicamente viável, desenvolver modelos próprios do Liman Code, com pesos inicializados aleatoriamente e treinados pelo projeto. O plano não significa que o treinamento já começou ou que uma família completa será entregue.

Modelos de terceiros podem existir em experiências separadas para comparação ou testes, mas não devem ser renomeados nem apresentados como o Liman Coach próprio.

## O que significa modelo próprio

Um modelo próprio exige pesos produzidos por treinamento do projeto, pipeline documentado e uma forma controlada de execução. Um prompt, uma personalidade, uma interface ou um nome não criam por si só um modelo próprio.

A primeira experiência possível seria um modelo pequeno, treinado do zero. É esperado que tenha capacidade limitada no início. Treinar um modelo competitivo exige dados com origem e licença verificadas, computação adequada, pesquisa, avaliações, infraestrutura, tempo e investimento. Um celular pode ajudar no planejamento e na escrita de código, mas não é uma plataforma realista para treinar um modelo conversacional competitivo.

## Nomes em avaliação

Liman Coach 2.6 Mini, 3.2, 6.3 e 142.45 são nomes de produto considerados no planejamento. Não representam modelos existentes, tamanhos técnicos, desempenho medido ou compromissos de lançamento. Ainda não está confirmado se todas essas versões serão desenvolvidas.

Uma versão só poderá ser anunciada como modelo existente depois de possuir pesos próprios, registros de treinamento, avaliação documentada e integração funcional.

## Etapas de pesquisa propostas

1. **Auditoria:** mapear chamadas e dependências das integrações antigas, separando interface, inferência e serviços.
2. **Protótipo:** em um projeto separado, implementar tokenizer, Transformer causal pequeno, inicialização aleatória, salvamento de pesos e testes.
3. **Dados:** documentar origem, permissões, licenças, filtros e versões dos conjuntos usados.
4. **Treinamento:** validar o pipeline em pequena escala e registrar hardware, parâmetros, tempo e resultados.
5. **Avaliação:** medir português, conversa, instruções, programação, segurança, consistência e alucinações.
6. **Evolução:** ampliar capacidade somente se houver resultados, recursos e infraestrutura para justificar a etapa.
7. **Produto:** hospedar e integrar o modelo apenas depois de testes de privacidade, segurança, carga, latência e custo.

## Transparência obrigatória

- Não chamar um modelo externo renomeado de modelo próprio.
- Não afirmar que houve treinamento do zero sem registros e pesos produzidos.
- Não anunciar capacidades de imagem, vídeo, áudio, programação ou ferramentas sem integração real e testes.
- Não usar fallback externo silencioso.
- Verificar licenças e direitos dos dados antes do treinamento e da distribuição.
- Manter chaves e credenciais fora do aplicativo e do repositório.

## Limitações

Um modelo pequeno treinado do zero é uma experiência legítima, mas não terá automaticamente a capacidade de sistemas grandes. O resultado, o ritmo e até a viabilidade das versões planejadas permanecem incertos. O projeto deve publicar limitações e resultados reais, sem prometer desempenho antecipadamente.
