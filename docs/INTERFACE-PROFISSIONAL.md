# Aba profissional — plano de interface

**Estado:** requisito planejado, não implementado nem validado como funcional. A prioridade inicial de implementação e testes será a versão Windows. A expansão desta interface no Android fica pausada temporariamente, não cancelada.

## Ordem de trabalho

1. Revisar e estabilizar a base Windows existente.
2. Implementar e testar a experiência profissional no Windows.
3. Avaliar recursos, limitações e resultados antes de ampliar o escopo.
4. Retomar a adaptação Android em uma etapa posterior, quando houver capacidade para isso.

Essa ordem é uma proposta de organização e não uma data prometida.

## Ativação nas Configurações

Adicionar uma opção selecionável chamada **Aba profissional**. O usuário poderá ativar ou desativar a opção. A preferência deverá ser salva localmente. Quando ativada, a navegação mostrará a entrada **Programação profissional**; quando desativada, a interface simples continuará disponível.

A seleção de modelos deverá ser manual, caso existam modelos funcionais. Não implementar troca automática sem requisito confirmado.

## Windows — primeira plataforma prioritária

Layout planejado:
- barra superior com nome do projeto e estado;
- explorador de arquivos e pastas;
- editor de código com abas;
- painel de terminal;
- painel de saída e erros;
- painel de tarefas do Limax, somente quando o agente estiver realmente integrado;
- ações para abrir, salvar e criar arquivos;
- painel de permissões antes de instalar, apagar ou executar comandos sensíveis.

O terminal deverá executar apenas comandos autorizados. O Limax não terá acesso irrestrito ao computador por padrão.

## Android — etapa posterior

A interface Android fica planejada, mas sua expansão está temporariamente pausada enquanto a prioridade é revisar e estabilizar o Windows. Quando retomada, deverá usar layout vertical, editor legível, navegação adaptada e avisos claros quando uma tarefa exigir computador Windows.

## Demonstração 3D da Equipe

O escritório 3D, se construído, será uma demonstração visual. Até existirem agentes implementados, deverá informar claramente que é ilustrativo e não representa tarefas reais concluídas.

## Critérios de aceitação

- Ativar/desativar a opção nas Configurações.
- A preferência continuar salva após fechar e abrir o app.
- A aba aparecer somente quando ativada.
- O editor permitir inserir e editar texto.
- Arquivos serem gravados somente após ação explícita do usuário.
- Ações sensíveis do terminal serem apresentadas antes da execução.
- Testar a versão Windows em ambiente real antes de anunciar disponibilidade.
- Só retomar a implementação Android com escopo e testes definidos.
