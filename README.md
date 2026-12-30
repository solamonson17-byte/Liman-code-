# Liman Code

O **Liman Code** é um aplicativo em desenvolvimento para Android e Windows. A proposta é reunir uma família de modelos de inteligência artificial chamada **Liman Coach** e um agente de programação e automação chamado **Limax**.

O projeto ainda não está pronto para lançamento. Esta página descreve a direção do produto e separa claramente o que já existe do que ainda será construído.

## O que estamos criando

### Liman Coach — família de modelos

A família terá modelos escolhidos manualmente pelo usuário:

- **Liman Coach 2.6 Mini** — primeira versão a ser desenvolvida. Focada em conversação natural, explicações, programação assistida, análise de contexto e uso de ferramentas autorizadas.
- **Liman Coach 3.2** — versão intermediária planejada, com maior capacidade para projetos, análise e programação.
- **Liman Coach 6.3** — versão avançada planejada, com programação mais complexa e geração de imagens integrada; recursos de vídeo são futuros e não estão ativos.
- **Liman Coach 142.45** — modelo de etapa posterior, dependente de infraestrutura mais avançada.

Os nomes representam versões planejadas do produto. Eles não significam que já existam pesos próprios treinados ou que todas as capacidades estejam prontas. A primeira etapa é desenvolver e testar a experiência do Liman Coach 2.6 Mini sobre uma arquitetura de modelo adequada; depois serão avaliados ajustes, treinamento, licenças e infraestrutura.

Consulte [a especificação inicial do Liman Coach 2.6 Mini](docs/LIMAN-COACH-2.6-MINI.md).

### Limax — agente de programação

O Limax será um agente separado dos modelos Liman Coach. A meta é permitir que ele analise repositórios, crie e edite arquivos, ajude a corrigir erros, execute testes e auxilie na instalação de projetos.

Para operar diretamente no Windows, será necessário um auxiliar local. Ações sensíveis — como apagar arquivos, instalar programas ou executar comandos administrativos — devem exigir confirmação. O Limax ainda não está implementado como agente de controle do computador.

### Ambiente de programação profissional

O aplicativo terá uma opção **Aba profissional** em Configurações. Quando selecionada, ela deverá habilitar uma área de trabalho de programação.

No Windows, o layout planejado é amplo, com explorador de arquivos, editor, terminal, saída de execução e painel de tarefas. No Android, a experiência será adaptada para tela pequena, com navegação simplificada e editor utilizável no celular.

A demonstração de escritório 3D da Equipe é uma experiência visual planejada; não representa agentes ativos ou uma equipe já funcional.

Veja [o plano da interface profissional](docs/INTERFACE-PROFISSIONAL.md).

## Aplicativos

- **Windows:** existe uma base desktop em Python/Tkinter e uma interface HTML.
- **Android:** existe um projeto Android nativo em Kotlin/Jetpack Compose.
- As duas bases ainda precisam de integração, revisão e testes. Um APK ou instalador só deve ser considerado pronto depois de uma compilação bem-sucedida e testes em dispositivos reais.

## Recursos previstos

- Conversas com modelos Liman Coach.
- Escolha manual do modelo.
- Programação e análise de projetos.
- Geração de imagens por ferramenta integrada, quando conectada.
- Biblioteca e histórico para contas autenticadas.
- Modo convidado sem salvar conversas.
- Login por e-mail com código de seis dígitos.
- Configurações e personalização.
- Limax e ambiente profissional, em desenvolvimento.
- Créditos e recargas, somente depois de implementação, validação e testes.

## Estado real do projeto

A base existente contém interfaces para Windows e Android, além de partes de login, histórico e chamadas para serviços de modelos externos/locais. Isso **não** significa que os modelos Liman Coach próprios, Limax, geração de imagens, pagamentos, créditos ou o ambiente profissional já estejam funcionando.

O uso de serviços de terceiros ou de modelos-base durante o desenvolvimento não deve ser apresentado como treinamento de um modelo próprio. Licenças e atribuições dos modelos-base precisam ser verificadas antes de qualquer distribuição.

## Aviso de desenvolvimento e lançamento

O Liman Code ainda está em desenvolvimento e a versão pronta não está disponível.

A data planejada de lançamento é **21 de janeiro de 2027**, mas poderá ser adiada se testes identificarem falhas, instabilidade, problemas de segurança ou outras correções necessárias. Um possível adiamento de aproximadamente **4 a 7 dias** é apenas uma estimativa, não uma garantia.

A prioridade é lançar uma versão testada, não cumprir uma data a qualquer custo. Não compre créditos ou códigos antes de a disponibilidade oficial ser anunciada.

## Privacidade, segurança e termos

O projeto deverá ter Termos de Uso, Política de Privacidade e avisos claros sobre limitações da IA. Esses documentos ainda precisam ser preparados para a operação real, revisados por profissional jurídico e pelo responsável adulto pela atividade antes de qualquer lançamento ou cobrança.

Nenhum texto desta documentação substitui orientação jurídica nem elimina direitos legais dos usuários. Consulte [o estado da documentação legal](docs/REVISAO-LEGAL.md).

## Desenvolvimento

As instruções específicas das plataformas estão em:

- [Android](android/README_ANDROID.md)
- [Instalação Windows](INSTALACAO-WINDOWS.md)
- [Estado da versão Windows](windows/STATUS-DA-VERSAO.txt)

Criador do projeto: **Solano Machado Monson**.
