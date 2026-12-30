# Aba profissional — plano de interface

**Estado:** requisito de produto e plano de implementação. A aba ainda não deve ser anunciada como funcional até ser implementada e testada em cada plataforma.

## Ativação nas Configurações

Adicionar uma opção selecionável chamada **Aba profissional**. O usuário toca para ativar ou desativar. A preferência deve ser salva localmente. Quando ativada, a navegação mostra a entrada **Programação profissional**; quando desativada, a interface simples continua disponível.

Não usar troca automática de modelos. O usuário escolhe manualmente o modelo Liman Coach.

## Windows — espaço profissional

Layout para monitor:
- barra superior com nome do projeto e estado;
- explorador de arquivos e pastas;
- editor de código com abas;
- painel de terminal;
- painel de saída e erros;
- painel de tarefas do Limax, quando o agente estiver integrado;
- botões para abrir, salvar, criar arquivo e executar ações suportadas;
- painel de permissões antes de instalar, apagar ou executar comandos sensíveis.

O terminal deve executar apenas comandos locais autorizados. O Limax não deve ganhar acesso irrestrito ao computador por padrão.

## Android — espaço profissional adaptado

Layout vertical:
- lista de arquivos acessível por painel;
- editor de código com fonte legível e rolagem;
- alternância entre editor, saída e tarefas;
- ações principais em botões grandes;
- opção de abrir projetos e copiar/exportar código;
- avisos claros quando uma tarefa exigir computador Windows.

Não tentar reproduzir toda a interface de desktop em uma tela pequena.

## Demonstração 3D da Equipe

A ideia do escritório 3D deve ser tratada como uma demonstração visual separada. Até que existam agentes implementados, a demonstração precisa indicar claramente que é ilustrativa e não simular trabalho real concluído.

## Critérios de aceitação

- Ativar/desativar a opção nas Configurações.
- A preferência continua salva após fechar e abrir o app.
- A aba aparece somente quando ativada.
- O editor permite inserir e editar texto.
- Arquivos só são gravados após ação explícita do usuário.
- Ações de terminal são apresentadas antes de execução quando sensíveis.
- Testar em Windows e Android reais antes de publicar.
