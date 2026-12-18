# Liman Code — verificação segura do proprietário

Esta função compara o ID autenticado pelo Appwrite com `OWNER_USER_ID`, que deve ser configurado como variável secreta da função. O HTML nunca decide quem é o proprietário e não contém chave de API.

## Configuração obrigatória antes de ativar

1. Faça login no Liman Code com o e-mail do proprietário e conclua a confirmação.
2. No Appwrite Console, abra Auth > Users e copie o **User ID** da conta do proprietário.
3. Crie a função `liman-owner-check` usando Node.js 22, com entrada `src/main.js`.
4. Configure `OWNER_USER_ID` como variável secreta da função, com o User ID copiado.
5. Permita execução para usuários autenticados e publique o deployment.
6. Configure o ID da função no aplicativo.

Não use o e-mail como autorização e nunca coloque uma API key no aplicativo. Se OWNER_USER_ID estiver vazio, a função sempre retorna isOwner=false.
