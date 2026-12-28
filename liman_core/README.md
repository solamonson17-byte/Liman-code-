# LIMAN-1 Core API — primeira etapa

Este diretório contém o primeiro núcleo de servidor do LIMAN-1. Ele separa o aplicativo Windows/Android do processamento do modelo.

## O que esta etapa entrega

- API FastAPI com endpoint de saúde.
- Catálogo dos quatro perfis planejados: 2.6, 3.2, 6.3 e 142.45.
- Endpoint de conversa autenticado com a sessão Appwrite.
- Gateway para um servidor de modelo auto-hospedado compatível com a API de chat da OpenAI.
- Credencial opcional do modelo somente no ambiente do servidor; ela nunca é enviada ao aplicativo.
- Limite inicial de 30 mensagens por usuário por minuto, em memória.
- Testes automatizados para a configuração do gateway.

## O que ainda não está ativo

Este código não contém pesos de um modelo treinado, hospedagem, pesquisa na internet, biblioteca RAG, geração de imagens/vídeos, sistema de créditos ou controle do computador. O endpoint de conversa retorna HTTP 503 até que um servidor de modelo seja configurado. Os quatro nomes são perfis de produto; não significam quatro modelos já treinados.

## Configuração do servidor

Variáveis necessárias:

- `APPWRITE_PROJECT_ID`: ID do projeto Appwrite ativo.
- `APPWRITE_ENDPOINT`: opcional; padrão `https://cloud.appwrite.io/v1`.
- `LIMAN_MODEL_BASE_URL`: URL privada do endpoint de inferência, incluindo o prefixo `/v1`, por exemplo `http://model-host:8000/v1`.
- `LIMAN_MODEL_NAME`: nome do modelo servido.
- `LIMAN_MODEL_TOKEN`: opcional; segredo usado apenas entre este servidor e o servidor do modelo.
- `LIMAN_MODEL_26`, `LIMAN_MODEL_32`, `LIMAN_MODEL_63`, `LIMAN_MODEL_142`: substituições opcionais do nome do modelo para cada perfil.
- `LIMAN_ALLOWED_ORIGINS`: origens web permitidas, separadas por vírgula. Deixe vazio quando os clientes nativos não precisarem de CORS.

Não coloque essas credenciais no código do aplicativo, em arquivos públicos ou no repositório. Configure-as no painel de segredos do serviço de hospedagem.

## Executar em desenvolvimento

Na pasta `liman_core`:

```bash
python -m pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```

A rota `GET /health` confirma que a API está ativa. A rota `GET /v1/models` mostra os perfis e se a inferência está configurada. A rota `POST /v1/chat` exige o cabeçalho `X-Appwrite-User-JWT` emitido pelo login Appwrite do usuário.

## Contrato de conversa

```json
{
  "version": "2.6",
  "message": "Olá, LIMAN-1!",
  "history": []
}
```

A resposta contém `answer`, `model` e `usage`. O controle de créditos e permissões por plano será conectado numa etapa própria, antes de liberar recursos pagos.

## Próximas etapas

1. Selecionar e verificar a licença do modelo-base.
2. Implantar o servidor privado de inferência.
3. Conectar pesquisa web com fontes e datas.
4. Criar biblioteca pesquisável (RAG).
5. Integrar os clientes Windows e Android sem chaves de provedor.
