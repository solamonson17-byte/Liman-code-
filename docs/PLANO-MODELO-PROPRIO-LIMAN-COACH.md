# Plano técnico — Liman Coach próprio

## Objetivo confirmado

O objetivo do projeto é desenvolver uma família de modelos de IA **próprios do Liman Code**, sem depender de DeepSeek, Qwen, Gemini, Claude ou APIs de outros modelos para gerar as respostas do Liman Coach.

O DeepSeek e o Qwen podem continuar existindo como projetos/serviços separados para comparação, testes ou uso independente, mas não serão o cérebro do Liman Coach próprio. A interface não deve renomear um modelo de terceiros e apresentá-lo como tecnologia própria.

## O que significa "modelo próprio"

Para cumprir esse objetivo, o Liman Coach precisa ter seus próprios pesos treinados, seu próprio pipeline de treinamento e uma forma de execução controlada pelo projeto. Apenas criar um prompt, uma personalidade, uma interface ou nomes de versões não cria um modelo de IA próprio.

A primeira versão deve ser um modelo pequeno experimental, treinado a partir de inicialização aleatória (do zero), e não um modelo externo renomeado ou apenas ajustado. O treinamento do zero exige dados licenciados/permitidos, GPUs adequadas, avaliação e infraestrutura. O celular pode ser usado para planejar, escrever código e acompanhar testes, mas não é uma plataforma realista para treinar um modelo conversacional competitivo.

## Arquitetura inicial proposta

1. **Tokenizer próprio do projeto:** especificar e treinar/gerar o vocabulário e o mapeamento de texto para tokens.
2. **Modelo causal Transformer pequeno:** implementar uma arquitetura inicial simples, documentada e reproduzível.
3. **Inicialização aleatória:** criar pesos novos, sem carregar pesos DeepSeek, Qwen ou de outro modelo.
4. **Pré-treinamento:** treinar com um conjunto de dados amplo, de origem documentada e com licenças verificadas.
5. **Ajuste conversacional:** preparar exemplos de instruções, diálogos e tarefas de programação que possam ser usados legalmente.
6. **Avaliação:** medir qualidade em português, conversa, raciocínio básico, programação, segurança, alucinações e consistência.
7. **Inferência própria:** servir o modelo em infraestrutura controlada pelo projeto, com limites de uso e monitoramento.
8. **Integração no app:** conectar Liman Code ao endpoint do Liman Coach. O app deve informar claramente quando o modelo próprio estiver indisponível, em vez de trocar silenciosamente para um modelo externo.

## Etapas realistas

### Etapa 0 — documentação e auditoria
- Mapear todas as chamadas atuais para Ollama, DeepSeek, Qwen, OpenRouter e outros provedores.
- Identificar cada ponto da aplicação que envia prompts para um serviço externo/local.
- Separar a camada de interface da camada de inferência.
- Não remover integrações antes de mapear dependências e preservar a possibilidade de testes separados.

### Etapa 1 — protótipo de pesquisa
- Criar um repositório/pasta de treinamento separado do aplicativo.
- Implementar tokenizer, arquitetura pequena, inicialização aleatória, salvamento e carregamento de pesos.
- Criar um conjunto de dados pequeno e permitido para validar o pipeline.
- Treinar um modelo experimental e registrar hardware, tempo, parâmetros, dados e resultados.
- Não anunciar esse protótipo como assistente avançado: inicialmente ele pode produzir texto fraco ou incoerente.

### Etapa 2 — melhorar o modelo
- Ampliar dados legalmente utilizáveis e capacidade computacional.
- Fazer pré-treinamento e ajuste supervisionado.
- Avaliar segurança, qualidade e custo por resposta.
- Repetir ciclos de treinamento e testes.

### Etapa 3 — produto
- Hospedar o modelo em servidor com GPU compatível.
- Criar API própria com autenticação, limites, observabilidade e proteção de dados.
- Integrar Android e Windows.
- Testar falhas, carga, privacidade, segurança e custos antes de disponibilizar aos usuários.

## Famílias e nomes planejados

Os nomes Liman Coach 2.6 Mini, 3.2, 6.3 e 142.45 continuam sendo nomes de produto planejados. Não representam tamanhos técnicos, desempenho medido, modelos já treinados ou versões disponíveis. Cada versão só poderá ser marcada como existente depois de ter pesos próprios, pipeline reproduzível, avaliação documentada e integração funcional.

## Regras obrigatórias de transparência

- Nunca chamar um modelo externo renomeado de modelo próprio.
- Nunca afirmar que houve treinamento do zero sem registros do treinamento e pesos produzidos.
- Nunca anunciar geração de imagens, vídeo, execução de código ou ferramentas que não estejam realmente integradas.
- Não usar fallback externo silencioso. Qualquer provedor externo usado em teste deve estar claramente identificado e separado.
- Verificar licenças e direitos dos dados antes de treinar ou distribuir pesos.
- Manter chaves e credenciais apenas no servidor/gerenciador de segredos, nunca no aplicativo ou no Git.

## Limitações e expectativa

Um modelo pequeno treinado do zero é um experimento válido e realmente próprio, mas não será automaticamente tão capaz quanto ChatGPT, Claude, DeepSeek ou Qwen. Alcançar qualidade competitiva exige escala de dados, computação, pesquisa, avaliações e investimento. O projeto deve avançar por etapas, sem promessas de desempenho antes dos testes.
