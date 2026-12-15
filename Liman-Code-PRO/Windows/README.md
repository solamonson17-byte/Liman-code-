# Liman Code PRO — Windows Desktop

Aplicativo desktop com Electron. A janela abre diretamente no Windows, sem abrir o navegador.

## Testar
1. Instale Node.js LTS.
2. Abra esta pasta no Explorador.
3. Execute Abrir-Liman-Code-PRO.bat.
4. Na primeira execução, aguarde a instalação dos componentes.

## Criar instalador com atalho
No terminal, dentro desta pasta, execute:
- npm install
- npm run dist

O instalador será criado em dist e pode criar atalho na Área de Trabalho e no Menu Iniciar.

## IA
Configure OPENAI_API_KEY no arquivo .env local. Nunca envie esse arquivo ao GitHub ou compartilhe a chave. O uso da API pode gerar cobrança separada da assinatura ChatGPT.

## Login
A interface tem campo de e-mail sem senha e opção de convidado. A autenticação real por link/código ainda precisa ser conectada a um serviço seguro; não está simulada como funcional.
