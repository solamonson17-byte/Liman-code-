# Liman Code PRO — Windows

Projeto separado da versão Normal, na branch `liman-code-pro`.

## O que esta etapa faz
- Interface Liman Code PRO com galáxia espiral em tons espaciais naturais.
- Chat Liman AI conectado ao backend local.
- Pesquisa na web habilitada para perguntas atuais, como notícias e previsão do tempo.
- A chave da API fica no arquivo local `.env`, nunca no HTML.

## Requisitos
- Windows 10.
- Node.js LTS instalado: https://nodejs.org/
- Uma chave da API da OpenAI e acesso à API. A API pode ter cobrança separada da assinatura ChatGPT.

## Configuração
1. Instale o Node.js LTS.
2. Faça uma cópia de `.env.example` com o nome `.env` (o lançador tenta fazer isso automaticamente).
3. Abra `.env` no Bloco de Notas e substitua `cole_sua_chave_aqui` pela sua chave da API. Nunca publique ou envie esse arquivo.
4. Dê dois cliques em `Abrir-Liman-Code-PRO.bat`.
5. Na primeira execução, o programa instala as dependências. Depois abre em http://localhost:3000.

## Limites e segurança
- A IA usa o modelo configurado em `OPENAI_MODEL` e a ferramenta de pesquisa na web.
- A pesquisa pode ajudar com notícias e clima, mas resultados dependem das fontes disponíveis; não é uma garantia de previsão meteorológica oficial.
- Não há login de usuário, Google, histórico em nuvem, pagamento ou assinatura implementados nesta etapa.
- Não coloque a chave da API no navegador, HTML ou GitHub. O arquivo `.env` é ignorado pelo Git.
- O custo da API é separado e depende do uso e dos preços do provedor.
- Este é um aplicativo local executado pelo Node.js, não um instalador EXE.

A versão Normal não foi alterada.
