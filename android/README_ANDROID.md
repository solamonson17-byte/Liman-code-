# Liman Code — Android v1 profissional

## O que foi preparado nesta versão

A base Android foi reorganizada em Kotlin/Jetpack Compose para apresentar uma primeira interface móvel unificada:

- Início;
- Conversar com a IA e seleção/estado dos modelos Liman Coach;
- Equipe, com escritório ilustrativo e funções planejadas;
- Pagamentos, com planos em prévia e botões bloqueados;
- Códigos, com campo somente leitura e geração bloqueada;
- Biblioteca;
- Perfil, configurações, saída da demonstração, Termos de responsabilidade e Política de Privacidade.

A interface não deve ser confundida com uma versão pronta para lançamento. Ela é uma primeira versão visual e estrutural, ainda dependente de serviços e testes.

## Transparência sobre os recursos

- **Liman Coach:** nenhum modelo próprio foi comprovado como treinado ou integrado. O Mini e os demais modelos aparecem indisponíveis até que existam pesos próprios, avaliação documentada e servidor de inferência.
- **Login por e-mail:** o fluxo real de envio e validação de código ainda não está conectado. O código deverá ser emitido e validado no servidor, com expiração de 15 minutos; o aplicativo não gera códigos locais.
- **Pagamentos e créditos:** não há cobrança ativa. Os valores exibidos são uma prévia e precisam de confirmação comercial e jurídica.
- **Códigos:** a interface prevê códigos aleatórios de 10 caracteres, gerados e validados pelo servidor. Geração, cálculo de créditos e resgate ainda não estão conectados.
- **Equipe:** o escritório é uma representação ilustrativa; os agentes não estão ativos.
- **Biblioteca:** sincronização e armazenamento em conta ainda dependem do backend. O modo de demonstração não salva histórico na nuvem.
- **Termos e privacidade:** o conteúdo no aplicativo é preliminar, não uma versão jurídica final.

## Segurança e arquitetura

Não colocar chaves secretas no aplicativo Android. Autenticação, pagamentos, saldo, emissão/validação de códigos e acesso ao modelo deverão ser controlados por serviços de backend. O aplicativo não deve confiar em valores de créditos ou códigos enviados pelo próprio cliente.

## Compilação

O workflow android-apk.yml compila um APK de depuração quando há alterações na pasta android/. Um APK só poderá ser distribuído para teste depois que a execução atual do workflow terminar com sucesso e o artefato for conferido. A compilação, por si só, não comprova que os fluxos remotos funcionem.

## Próximas etapas técnicas

1. Compilar e corrigir eventuais erros da interface.
2. Configurar um backend de autenticação por e-mail e validar expiração, tentativas e reenvio.
3. Definir e implementar armazenamento seguro da conta e biblioteca.
4. Treinar e avaliar o primeiro modelo próprio fora do aplicativo e criar o servidor de inferência.
5. Implementar pagamentos somente após regras comerciais aprovadas e revisão jurídica.
6. Implementar emissão e resgate de códigos no servidor, com controles contra repetição e fraude.
7. Testar em aparelhos Android reais e revisar acessibilidade, privacidade e segurança.

Criador: **Solano Machado Monson**.
