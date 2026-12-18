> **Estado atual — Liman Code Desktop (em desenvolvimento):** a interface inclui login por código Appwrite, modo convidado sem histórico, Biblioteca ligada ao banco Appwrite e chat local pelo Ollama. O indicador do aplicativo consulta o Ollama. A entrega real do e-mail, o salvamento no Appwrite e o EXE/ZIP ainda precisam ser testados em um Windows. O painel Admin fica bloqueado até a função de proprietário ser publicada e configurada. Astra 7.1, plugins, pagamentos e créditos reais ainda não estão ativos. Consulte `windows/STATUS-DA-VERSAO.txt`.

# Liman Code — Windows

O Liman Code é um ambiente de programação para ajudar a criar e revisar projetos com modelos de IA locais pelo Ollama.

## Novidades da interface

- Tela inicial com atalhos para criar projetos, configurar provedores e personalizar o aplicativo.
- Menu lateral com as áreas Início, Criar, Provedores de IA, Aparência e Planos.
- Temas gratuitos: violeta, azul, verde, rosa, laranja e claro.
- Preferências visuais salvas localmente no computador.
- Apresentação dos planos Grátis, Plus e Pro.

## Planos em prévia

| Plano | Créditos anunciados | Preço apresentado |
|---|---:|---:|
| Grátis | 100 por dia | R$ 0 |
| Plus | 10.000 | R$ 29,90 |
| Pro | 1.000 | R$ 19,90 |

**Importante:** os planos são apenas uma apresentação nesta versão. Login Google, pagamentos, assinaturas e controle real de créditos ainda não estão implementados. Nenhuma cobrança é realizada pelo aplicativo. Antes de lançar assinaturas, será necessário definir período de validade dos créditos, regras de renovação, autenticação segura e integração de pagamentos adequada.

## Modelos locais disponíveis

- **Qwen2.5-Coder 1.5B** — IA principal para criar e corrigir código.
- **DeepSeek-Coder 1.3B** — segunda IA para revisar a resposta.
- **CodeGemma 2B** — opção extra de programação (desativada inicialmente).
- **StarCoder2 3B** — opção extra de programação (desativada inicialmente).

Os modelos extras podem exigir mais memória. Baixe e ative somente os modelos que seu computador consegue executar.

## Serviços online

O acesso gratuito aos sites ChatGPT, Gemini e Claude não significa que exista uma API gratuita para conectar ao Liman Code. Nesta versão, o aplicativo usa modelos locais do Ollama.

## Requisitos

- Windows 10 ou 11.
- Ollama instalado e aberto.
- Modelos locais baixados no Ollama.

## Como usar

1. Abra o Ollama.
2. Inicie o Liman Code.
3. Entre em **Provedores de IA** e ative os modelos que já baixou.
4. Entre em **Criar**, descreva seu projeto e clique em **Começar projeto**.
5. O primeiro modelo gera a solução e outro modelo ativo pode revisar a resposta.

## Observações

- Trocar a cor do aplicativo é gratuito e a escolha fica salva no computador.
- Modelos locais não precisam de chave API.
- Com 8 GB de RAM, use poucos modelos ativos para evitar lentidão.
- O aplicativo apresenta o código em texto; ainda não cria automaticamente todos os arquivos do projeto nem executa testes.
- Não coloque senhas, chaves ou dados pessoais nos prompts.
- O Liman Code está em desenvolvimento e pode apresentar erros.

## Créditos

Criador: **Solano Machado Monson**

## Provedor OpenRouter

O Liman Code inclui o provedor OpenRouter com o modelo gratuito `openrouter/free`. A chave API é guardada pelo armazenamento de credenciais do Windows e não é gravada em `providers.json`. Modelos gratuitos têm limites de uso e a disponibilidade pode mudar.
