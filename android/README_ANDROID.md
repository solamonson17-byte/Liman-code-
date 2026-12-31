# Liman Code — Android

## Estado atual

O repositório contém uma base Android nativa em Kotlin/Jetpack Compose, desenvolvida em uma etapa anterior. A evolução do Android está **temporariamente pausada** enquanto a prioridade do projeto é auditar e estabilizar a versão Windows. Pausada não significa cancelada.

A existência desta base não garante que os fluxos, integrações ou recursos estejam funcionando atualmente. Antes de retomar a distribuição, será necessário revisar dependências, serviços, permissões, segurança e compatibilidade.

## Integrações anteriores

Partes da versão Android foram preparadas para conversar com serviços compatíveis com a API de chat OpenAI. Essas configurações pertencem a uma etapa anterior e não representam o modelo próprio Liman Coach.

O objetivo de longo prazo do Liman Coach é ter pesos próprios treinados pelo projeto. Esse modelo ainda não foi treinado nem integrado. Não inserir chaves secretas no aplicativo, em arquivos versionados ou em capturas de tela.

## Compilação de APK

O repositório pode conter um workflow de compilação Android. Um APK só deve ser considerado disponível quando uma execução atual do workflow terminar com sucesso e o artefato for verificado. Um APK de depuração serve para testes e não equivale a uma versão pronta para publicação na Play Store.

Quando o desenvolvimento Android for retomado:
1. revisar o código e as dependências;
2. confirmar quais serviços e telas ainda funcionam;
3. compilar o APK;
4. testar em dispositivos Android reais;
5. documentar limitações e corrigir falhas antes de distribuir.

## Observações

- Esta base não deve ser anunciada como versão final.
- Não há serviço online de IA, uso ilimitado ou modelo próprio incluído apenas por existir uma tela de chat.
- Não compartilhar chaves de API nem inserir dados pessoais em prompts de teste.
- A prioridade atual é a revisão e estabilização do Windows.

Criador: **Solano Machado Monson**.
