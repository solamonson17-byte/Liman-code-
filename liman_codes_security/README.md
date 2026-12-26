# Liman Code — backend de códigos e administração

Este serviço valida sessões diretamente no Appwrite e nunca confia em IDs de usuário enviados pelo aplicativo.

## Implementado no código
- Códigos aleatórios criptograficamente seguros, exatamente 10 caracteres A–Z/0–9, exibidos como XXXXX-XXXXX.
- O banco guarda somente HMAC-SHA256 do código.
- O código pode ser resgatado por 20 minutos após emissão.
- O primeiro resgate autenticado ativa 30 dias de acesso a partir do resgate.
- Resgate transacional com bloqueio SQLite e atualização condicional de uso único.
- Limite de tentativas por origem em janela de 10 minutos.
- Somente OWNER_USER_ID, validado pelo ID real retornado pelo Appwrite, pode administrar.
- O proprietário pode criar, listar e revogar códigos não usados, consultar acessos e auditoria.
- Auditoria não registra códigos completos nem tokens.

## Variáveis privadas obrigatórias
LIMAN_CODE_PEPPER (mínimo 32 caracteres aleatórios), APPWRITE_PROJECT_ID, OWNER_USER_ID (ID da conta Appwrite, não e-mail), LIMAN_SECURITY_DB (caminho persistente), LIMAN_ACCESS_DURATION_DAYS (manter em 30) e LIMAN_ALLOWED_ORIGINS (origens exatas dos clientes web, separadas por vírgula).

Nunca coloque essas variáveis em HTML, APK, repositório ou logs.

## Sessões
O cliente envia o JWT de usuário Appwrite no cabeçalho X-Appwrite-User-JWT. O serviço consulta GET /account no Appwrite e usa o $id retornado pelo Appwrite. O corpo de resgate contém somente o código.

## Rotas
GET /health
GET /api/me
POST /api/redeem — corpo: {"code":"ABCDE-FGHIJ"}
POST /api/admin/codes — corpo: {"plan":"PLUS"} ou {"plan":"PRO"}
GET /api/admin/codes
POST /api/admin/codes/{sha256}/revoke
GET /api/admin/entitlements
GET /api/admin/audit

O código completo só aparece na resposta de criação. A listagem nunca revela o código original.

## Execução
Instale requirements.txt, configure as variáveis e execute:
uvicorn server:app --host 0.0.0.0 --port 8000

Há um Dockerfile para empacotar o serviço. Use HTTPS e disco persistente em produção. O SQLite deve rodar em uma única instância. Para múltiplas instâncias, use banco transacional compartilhado. Não habilite pagamentos até integrar e validar webhook assinado de um provedor. Criar um código pelo painel não confirma automaticamente pagamento.

Este serviço não acessa bancos, cartões, senhas bancárias nem realiza transferências. O código-fonte ainda precisa ser hospedado e testado em ambiente de produção antes de ativar no aplicativo. O painel do aplicativo e a versão Android ainda precisam ser conectados a estas rotas.
