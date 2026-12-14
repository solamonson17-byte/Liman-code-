# Liman Codes Security

Serviço inicial para emitir e resgatar códigos PLUS/PRO do Liman Code.

## O que esta versão faz

- Gera códigos aleatórios de 20 caracteres.
- Guarda somente o hash HMAC do código no SQLite.
- Define validade de resgate de 20 minutos.
- Permite uso único com transação SQLite.
- Separa a emissão administrativa do endpoint público de resgate.
- Não contém chaves secretas no aplicativo cliente.

## O que ainda NÃO faz

- Não recebe pagamentos.
- Não confirma Pix ou cartão.
- Não deve emitir código até que o servidor receba confirmação real do pagamento.
- Não está pronto para produção nem hospedado na internet.
- A duração do PLUS/PRO precisa ser configurada; não foi presumida.

## Configuração local

Use Python 3.11 ou superior. No terminal, dentro desta pasta:

```bash
python -m venv .venv
```

Ative o ambiente virtual e instale:

```bash
pip install -r requirements.txt
```

Configure variáveis de ambiente fortes e privadas:

- LIMAN_CODE_PEPPER: segredo aleatório longo usado para proteger os hashes.
- LIMAN_ADMIN_KEY: chave administrativa forte.
- LIMAN_PLAN_DURATION_DAYS: duração escolhida para o plano, em dias.

Inicie:

```bash
uvicorn server:app --host 127.0.0.1 --port 8000
```

Abra http://127.0.0.1:8000/docs para testar localmente.

## Próximas etapas obrigatórias

1. Escolher a duração dos planos.
2. Integrar um provedor de pagamento com webhook assinado.
3. Fazer o endpoint administrativo ser chamado somente após confirmação do pagamento no servidor.
4. Adicionar limites de tentativas, auditoria e testes automatizados.
5. Hospedar com HTTPS, banco gerenciado e gestão segura de segredos.

Nunca coloque LIMAN_CODE_PEPPER ou LIMAN_ADMIN_KEY no HTML, APK ou executável.
