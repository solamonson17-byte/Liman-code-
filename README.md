# Liman Code

O **Liman Code** é um aplicativo em desenvolvimento para Android e Windows. A proposta é reunir uma família de modelos de inteligência artificial chamada **Liman Coach** e um agente de programação e automação chamado **Limax**.

O projeto ainda não está pronto para lançamento. Esta página separa o que já existe do que ainda será construído.

## O que estamos criando

### Liman Coach — IA própria do Liman Code

O objetivo confirmado é desenvolver uma família de modelos **próprios**, com pesos treinados pelo projeto Liman Code. O Liman Coach deverá ter seu próprio processo de treinamento e sua própria infraestrutura de execução, sem depender de outro modelo como cérebro.

A família planejada terá modelos escolhidos manualmente pelo usuário:

- **Liman Coach 2.6 Mini** — primeira versão a ser desenvolvida.
- **Liman Coach 3.2** — versão intermediária planejada.
- **Liman Coach 6.3** — versão avançada planejada.
- **Liman Coach 142.45** — versão de etapa posterior, dependente de infraestrutura mais avançada.

Esses nomes ainda são nomes de produto planejados. **Nenhum deles deve ser considerado um modelo próprio treinado ou pronto só por ter nome, descrição ou personalidade configurada.** O objetivo técnico é começar com um modelo pequeno treinado do zero, com pesos inicializados aleatoriamente, dados com origem e licenças verificadas, avaliação e infraestrutura própria. Um modelo pequeno inicial não terá automaticamente a capacidade de sistemas grandes; será desenvolvido e melhorado por etapas.

O desenvolvimento do Liman Coach será separado de integrações experimentais ou antigas com outros provedores. Nenhuma dessas integrações deve ser renomeada ou apresentada como se fosse o modelo próprio Liman Coach.

Consulte o [plano técnico para desenvolver o Liman Coach próprio](docs/PLANO-MODELO-PROPRIO-LIMAN-COACH.md), a [arquitetura cognitiva do Liman Coach](docs/ARQUITETURA-COGNITIVA-LIMAN-COACH.md) e a [especificação de comportamento do Liman Coach 2.6 Mini](docs/LIMAN-COACH-2.6-MINI.md).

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

- Conversas com modelos Liman Coach próprios.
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

A base do aplicativo contém interfaces para Windows e Android, além de partes de login, histórico e componentes de integração que foram usados ou avaliados em etapas anteriores do desenvolvimento. Esses componentes legados não definem a arquitetura do Liman Coach e deverão ser auditados e separados da implementação do modelo próprio.

**O modelo Liman Coach próprio ainda precisa ser desenvolvido:** treinamento, criação dos pesos, avaliação, servidor de inferência e integração com os aplicativos ainda não foram concluídos. A documentação descreve o objetivo e o plano de trabalho, não uma IA já treinada ou disponível.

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
