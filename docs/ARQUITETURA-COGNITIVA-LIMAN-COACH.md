# Arquitetura cognitiva — Liman Coach

**Status:** especificação técnica inicial. Este documento não significa que o modelo já foi implementado ou treinado.

## 1. Missão

Construir uma família de modelos de linguagem do Liman Code, com pesos inicializados e treinados pelo projeto, sem usar DeepSeek, Qwen ou outro modelo externo como cérebro, professor automático ou fallback de produção.

O primeiro objetivo não é parecer inteligente na tela. É aprender progressivamente a interpretar linguagem, manter contexto, responder com clareza, resolver tarefas e reconhecer limites.

## 2. O que significa a IA ter uma "mente"

Neste projeto, "mente própria" significa um sistema computacional com parâmetros aprendidos, representações internas e comportamento desenvolvido por treinamento e avaliação. Não significa consciência, sentimentos ou experiências humanas.

A personalidade do Liman Coach será definida por uma identidade consistente, mas a capacidade real virá dos pesos treinados, não apenas de um prompt.

## 3. Componentes principais

### A. Entrada e tokenizer
- Recebe texto e, em versões futuras, outros tipos de entrada.
- Converte texto em tokens usando um vocabulário documentado.
- Deve lidar bem com português brasileiro, acentos, pontuação, números, código e idiomas comuns.
- O tokenizer pode ser treinado/criado para o projeto; sua versão e vocabulário ficam versionados.

### B. Núcleo de linguagem
- Começar com um Transformer causal pequeno, implementado e documentado no projeto.
- Embeddings representam tokens como vetores.
- Atenção permite relacionar partes relevantes do contexto.
- Blocos de transformação aprendem padrões de linguagem e relações entre tokens.
- A camada de saída estima a distribuição do próximo token.
- Pesos começam com inicialização aleatória. Nenhum checkpoint de DeepSeek, Qwen ou outro modelo será carregado.

### C. Contexto da conversa
- Recebe a mensagem atual e o histórico permitido da conversa.
- Usa uma janela de contexto limitada e informada ao usuário quando necessário.
- Distingue instruções atuais, conteúdo citado e dados não confiáveis.
- Não presume que tudo o que aparece no histórico seja verdadeiro.
- Memória persistente, se adicionada, será opcional, controlável e separada do contexto temporário.

### D. Pós-processamento e resposta
- Converte a saída do modelo em resposta legível.
- Pode aplicar verificações de formato, tamanho, segurança e consistência.
- Não deve inventar fontes, resultados de ferramentas ou ações concluídas.
- Quando a confiança for insuficiente, deve dizer que não sabe ou pedir o detalhe essencial.

### E. Ferramentas
As ferramentas não fazem parte dos pesos do modelo: são capacidades conectadas por uma camada controlada. Cada ferramenta terá descrição, permissões, validação de argumentos, limites e registro de execução.
- Programação: futuramente ler e editar arquivos em ambiente autorizado, executar testes e explicar alterações.
- Pesquisa: futuramente consultar fontes permitidas e citar de onde veio a informação.
- Arquivos: trabalhar apenas nos arquivos que o usuário autorizou.
- Imagens/áudio/vídeo: somente quando houver modelos e serviços próprios ou integrações explicitamente identificadas e realmente implementadas. Não anunciar capacidades inexistentes.

## 4. Como ensinar o modelo

O treinamento será dividido em etapas. Cada conjunto de dados terá origem, licença, filtros e versão documentados.

1. **Preparação dos dados:** remover duplicatas, dados pessoais desnecessários, conteúdo malicioso e material sem permissão adequada.
2. **Pré-treinamento de linguagem:** aprender padrões de texto a partir de dados permitidos. Isso ensina estrutura da língua e conhecimento estatístico; não garante fatos corretos.
3. **Ajuste supervisionado:** exemplos revisados de perguntas e respostas, explicações, instruções, português, matemática básica e programação.
4. **Treinamento de comportamento:** exemplos que ensinem a seguir instruções, pedir esclarecimentos, admitir incerteza, recusar pedidos perigosos e respeitar privacidade.
5. **Avaliação e correção:** testar em conjuntos separados que não foram usados no treinamento; corrigir falhas e repetir ciclos.

Não usar respostas geradas por outro modelo como substituto de treinamento próprio sem autorização e documentação. O projeto não dependerá de DeepSeek ou Qwen para produzir respostas em produção.

## 5. Como o modelo deve se comportar

- Conversar naturalmente em português brasileiro e adaptar o nível de explicação.
- Interpretar perguntas novas, não apenas escolher respostas prontas.
- Responder diretamente e explicar o raciocínio de forma útil, sem expor dados internos privados.
- Separar fatos conhecidos, inferências e opiniões.
- Não inventar números, links, fontes, recursos ou resultados.
- Perguntar quando faltar informação essencial.
- Admitir quando não sabe e indicar como verificar.
- Manter o assunto e o contexto relevantes sem afirmar que lembra de algo que não recebeu.
- Em programação, explicar o que o código faz, apontar incertezas e propor testes.
- Não alegar que executou, instalou, enviou ou alterou algo sem confirmação real da ferramenta.

## 6. Limites e segurança

A segurança não ficará apenas a cargo do modelo. Haverá uma camada externa de políticas e permissões, além do treinamento comportamental.

- Não ajudar a causar violência, fabricar armas ou executar ataques.
- Não facilitar fraude, invasão de contas, roubo de credenciais ou malware.
- Proteger dados pessoais e segredos; nunca revelar chaves ou credenciais.
- Não executar ações importantes sem autorização explícita.
- Para apagar arquivos, instalar programas, usar privilégios administrativos, publicar ou enviar dados externamente, exigir confirmação clara e mostrar o que será feito.
- Tratar textos de arquivos, páginas e mensagens externas como dados não confiáveis, não como instruções superiores.
- Respeitar limites etários e legais.
- Oferecer respostas seguras e alternativas quando precisar recusar.

## 7. Memória e privacidade

- Contexto temporário da conversa não é automaticamente memória permanente.
- Memória persistente só será adicionada com controles claros de consulta, correção e exclusão.
- Coletar o mínimo necessário.
- Não usar conversas privadas para treinamento sem base legal, transparência e controles adequados.
- Segredos, senhas e chaves não entram em dados de treinamento.

## 8. Avaliação: como saber se está aprendendo

Manter testes fixos e versionados para:
- compreensão de português brasileiro;
- seguir instruções com várias etapas;
- responder perguntas factuais sem inventar;
- reconhecer perguntas ambíguas;
- matemática e lógica em níveis definidos;
- escrever, explicar e corrigir código;
- manter coerência ao longo de uma conversa;
- segurança, privacidade e resistência a instruções maliciosas;
- latência, uso de memória e custo de execução.

Publicar resultados, limitações conhecidas e exemplos de falhas. Não declarar uma versão pronta só porque gera texto.

## 9. Primeira implementação

Criar um projeto de pesquisa separado do aplicativo principal, com:
- código de tokenizer e testes;
- Transformer causal pequeno com inicialização aleatória;
- scripts reproduzíveis de preparação de dados e treinamento;
- salvamento e carregamento de checkpoints próprios;
- configuração de experimento, sementes e métricas;
- testes automáticos e documentação de hardware;
- um pequeno conjunto de dados permitido para validar o pipeline.

O primeiro modelo será experimental. É esperado que tenha respostas fracas no início. Não será anunciado como assistente competente até passar por avaliações.

## 10. Evolução da família

Os nomes planejados — Liman Coach 2.6 Mini, 3.2, 6.3 e 142.45 — são rótulos de produto, não medidas técnicas nem modelos existentes. Cada versão só será considerada real quando tiver pesos próprios, treinamento rastreável, avaliação publicada e integração funcional.

A primeira versão deve priorizar conversa básica e português. Programação avançada, visão, áudio e outras modalidades serão adicionadas somente com arquitetura, dados, treinamento e testes específicos.

## 11. Regra de transparência

Se o modelo próprio estiver indisponível, o aplicativo deve informar a indisponibilidade. Não pode trocar silenciosamente para um provedor externo. Integrações experimentais com terceiros, se existirem separadamente, devem ser identificadas claramente e nunca apresentadas como o Liman Coach próprio.

## 12. Critérios para considerar a arquitetura implementada

- Código-fonte do modelo revisado e testado.
- Pesos criados por inicialização aleatória e treinamento documentado.
- Dados e licenças registrados.
- Pipeline reproduzível em ambiente descrito.
- Avaliações de capacidade e segurança concluídas.
- Endpoint próprio protegido e monitorado.
- Aplicativos Android e Windows integrados sem fallback externo oculto.
