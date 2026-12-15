# Liman Code PRO

Projeto separado da versão Normal, mantido na branch `liman-code-pro`.

## Plataformas
- **Windows:** `Windows/` — aplicativo local com backend Node.js.
- **Android:** `Android/` — projeto-fonte Android Studio.
- **iOS:** `iOS/` — versão web responsiva para Safari; pode ser adicionada à Tela de Início pelo Safari após hospedagem HTTPS.

## Atualizações planejadas para todas as plataformas
- Chave de acesso comprada no site LIMAN, com validade de 20 minutos.
- Após expirar, será necessária uma nova compra/chave.
- Login e modo convidado; convidado não mantém histórico.
- Histórico sincronizado para contas autenticadas.
- Conta Owner com permissões verificadas no servidor.

## Estado real neste momento
As telas atuais ainda são protótipos. Login, histórico sincronizado, vendas, cobrança, validação de chaves de 20 minutos e permissões Owner **ainda não estão implementados**. A versão iOS criada nesta etapa também é web, não um IPA publicado na App Store.

## Próximas integrações necessárias
1. Definir o endereço do site de compra e o provedor de pagamento.
2. Criar um backend seguro com banco de dados para emitir, validar, expirar e revogar chaves.
3. Integrar Windows, Android e iOS ao mesmo backend.
4. Implementar autenticação e permissões Owner no servidor.

**Segurança:** não incluir códigos Owner, senhas, tokens ou chaves de API nos aplicativos ou no GitHub. O código Owner compartilhado na conversa foi deliberadamente omitido. A versão Normal permanece intacta.
