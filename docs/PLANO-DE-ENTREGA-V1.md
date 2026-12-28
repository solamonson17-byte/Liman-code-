# Plano de entrega — Liman Code V1

## Etapa 1 — Fundação
- Revisar a aplicação Windows e Android existentes.
- Definir API única para autenticação, modelos, conversas, biblioteca, planos e suporte.
- Remover dependência obrigatória de Ollama nos clientes.
- Definir provedor/modelo hospedado e validar licença, preço, latência e capacidade.
- Criar limites de uso no backend e mensagens claras de indisponibilidade.

## Etapa 2 — Interface
- Implementar Início, Conversar, Biblioteca, Equipe, Planos, Gift Cards, Ajuda e Configurações.
- Desktop com área de trabalho ampla e painéis contextuais.
- Android com experiência simplificada e aviso sobre recursos avançados no computador.
- Mostrar vídeo oficial apenas quando publicado.

## Etapa 3 — Cérebro e equipe
- Implementar gateway do modelo Liman.
- Implementar Diretor e agentes Programador, Pesquisador e Designer.
- Adicionar Revisor quando sua disponibilidade estiver definida.
- Fazer o usuário conversar apenas com o Diretor.
- Adicionar testes de delegação, limites, erros e respostas não confiáveis.

## Etapa 4 — Bot Ajuda
- FAQ baseado na documentação real.
- Coleta consentida de informações de erro não sensíveis.
- Abertura e acompanhamento de chamados.
- Proibir acesso a credenciais ou operações bancárias.

## Etapa 5 — pagamentos e gift cards
- Somente depois de integração com provedor confiável, revisão dos termos e testes.
- Validação de compra, assinatura, saldo e resgate exclusivamente no servidor.
- Nunca simular compra aprovada em ambiente de produção.

## Etapa 6 — compilações
- Windows: gerar instalador e testar em Windows limpo.
- Android: gerar APK de teste e validar instalação, login, rede e atualização.
- GitHub Actions deve compilar ambos em cada alteração relevante.
- Publicar artefatos somente após build e testes bem-sucedidos.

## Critérios de aceite
- Nenhuma chave de API no aplicativo cliente.
- Chat usa modelo remoto real e apresenta erro honesto se indisponível.
- Diretor é a única interface conversacional da equipe.
- Agentes só são chamados pelo backend e deixam registro verificável.
- Interface desktop e Android usam a mesma conta e API.
- Bot Ajuda responde sobre o produto e abre chamados sem acessar serviços financeiros.
- Planos, pagamentos e gift cards não fingem estar ativos.
- Testes automatizados e builds Windows/Android passam antes da publicação.

## Estado
Este documento define o escopo e a sequência de implementação. Não significa que os recursos descritos já estejam implementados ou publicados.
