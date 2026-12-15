# Liman Code PRO — Windows

Projeto separado da versão Normal, na branch `liman-code-pro`.

## O que esta etapa faz
- Interface Liman Code PRO com galáxia espiral em tons espaciais naturais.
- Chat Liman AI conectado ao backend local.
- Pesquisa na web habilitada para perguntas atuais.
- A chave da API fica no arquivo local `.env`, nunca no HTML.

## Atualizações planejadas para todas as plataformas
- Chave comprada no site LIMAN, válida por 20 minutos; após expirar, será necessária uma nova compra.
- Login e modo convidado sem histórico.
- Histórico sincronizado para contas autenticadas.
- Conta Owner com permissões verificadas no servidor.

## Requisitos
- Windows 10.
- Node.js LTS instalado: https://nodejs.org/
- Uma chave da API da OpenAI e acesso à API. A API pode ter cobrança separada da assinatura ChatGPT.

## Configuração
1. Instale o Node.js LTS.
2. Faça uma cópia de `.env.example` com o nome `.env` (o lançador tenta fazer isso automaticamente).
3. Abra `.env` no Bloco de Notas e configure a chave da API localmente. Nunca publique ou envie esse arquivo.
4. Dê dois cliques em `Abrir-Liman-Code-PRO.bat`.
5. Na primeira execução, o programa instala/atualiza as dependências. Depois abre em http://localhost:3000.\n6. Para criar um atalho na área de trabalho, dê dois cliques em `Criar-Atalho-Liman-Code-PRO.bat`.

## Limites e segurança
- Login, Google, histórico em nuvem, pagamento, ativação de chaves de 20 minutos e permissões Owner ainda não estão implementados.
- A integração de vendas precisa do endereço do site e do provedor de pagamento.
- Não coloque chaves de API, códigos Owner, senhas ou tokens no navegador, HTML ou GitHub. O arquivo `.env` é ignorado pelo Git.
- O custo da API é separado e depende do uso e dos preços do provedor.
- Este é um aplicativo local executado pelo Node.js, não um instalador EXE.

A versão Normal não foi alterada.
