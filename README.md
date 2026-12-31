# Liman Code

O **Liman Code** é um projeto de aplicativo em desenvolvimento. A visão é reunir ferramentas de programação, uma futura família de modelos de IA chamada **Liman Coach** e um agente de programação chamado **Limax**.

O projeto ainda não está pronto para lançamento. Este repositório distingue o que existe hoje, o que está em pesquisa e o que é apenas uma ideia planejada. **Nenhum recurso futuro, nome de modelo ou data deve ser entendido como promessa de entrega.**

## Situação e prioridades

O projeto tem várias frentes e não será desenvolvido tudo ao mesmo tempo. Para reduzir riscos e evitar promessas prematuras, a ordem de trabalho proposta é:

1. **Revisar a base existente e corrigir problemas essenciais**, começando pela experiência Windows.
2. **Entregar uma versão Windows de teste estável**, com os recursos que realmente estiverem implementados e verificados.
3. **Pesquisar e desenvolver o primeiro protótipo próprio do Liman Coach**, em um projeto de treinamento separado do aplicativo.
4. **Retomar a evolução Android** depois que a base e as prioridades principais estiverem mais claras.
5. **Avaliar o Limax e outros recursos avançados** em etapas posteriores, sem anunciar capacidades antes de existirem e passarem por testes.

Essa ordem é uma estratégia de organização, não uma garantia de cronograma. A prioridade pode ser revista conforme os resultados técnicos.

## Liman Coach — pesquisa de modelos próprios

O objetivo de longo prazo é desenvolver modelos de IA próprios do Liman Code, com pesos inicializados aleatoriamente e treinados pelo projeto, em vez de apenas trocar o nome de um modelo de terceiros.

Os nomes abaixo são **ideias de versões planejadas**, não modelos já treinados, disponíveis ou garantidos:

- **Liman Coach 2.6 Mini** — possível primeiro protótipo experimental.
- **Liman Coach 3.2** — conceito de versão intermediária.
- **Liman Coach 6.3** — conceito de versão mais avançada.
- **Liman Coach 142.45** — ideia de etapa futura, dependente de recursos e infraestrutura que ainda não estão confirmados.

Ainda não sabemos quais versões serão viáveis, quando poderão existir ou que nível de capacidade alcançarão. Um protótipo pequeno treinado do zero pode começar com desempenho limitado. Modelos competitivos exigem dados permitidos, computação, pesquisa, avaliações e investimento.

O projeto não deve apresentar um modelo externo renomeado como Liman Coach próprio. Integrações antigas ou experimentais com outros provedores precisam ser identificadas e auditadas separadamente. O aplicativo também não deve trocar silenciosamente para um modelo externo quando o modelo próprio estiver indisponível.

Documentação de pesquisa:
- [Plano técnico para um modelo próprio](docs/PLANO-MODELO-PROPRIO-LIMAN-COACH.md)
- [Arquitetura cognitiva planejada](docs/ARQUITETURA-COGNITIVA-LIMAN-COACH.md)
- [Especificação de comportamento do possível primeiro protótipo](docs/LIMAN-COACH-2.6-MINI.md)

## Limax — ideia de agente de programação

O Limax é uma frente separada e ainda não está implementado como agente capaz de controlar o computador. A ideia é que, futuramente, ajude a analisar repositórios, editar arquivos, executar testes e apoiar tarefas de desenvolvimento.

O controle local do Windows exigiria um auxiliar próprio, permissões limitadas, registros e confirmação antes de ações sensíveis, como apagar arquivos, instalar programas ou executar comandos administrativos. O início desse trabalho depende da conclusão das prioridades anteriores.

## Aplicativo e interface profissional

Há bases de aplicativo para Windows e Android no repositório, mas a existência de código não significa que os fluxos estejam completos, integrados ou aprovados para lançamento.

A **Aba profissional** é um requisito planejado: no Windows, poderá reunir explorador de arquivos, editor, terminal e resultados; no Android, precisará de uma experiência adaptada à tela pequena. Ela só deve ser anunciada como funcional depois de implementada e testada.

A demonstração de escritório 3D da Equipe, se desenvolvida, será identificada como demonstração visual enquanto não houver agentes reais executando tarefas.

Veja o [plano da interface profissional](docs/INTERFACE-PROFISSIONAL.md).

## Recursos: planejados, não prometidos

Entre as ideias em avaliação estão:
- conversa com modelos Liman Coach próprios, caso sejam desenvolvidos e aprovados nos testes;
- escolha manual de modelos, se houver mais de uma versão funcional;
- ferramentas de programação e análise de projetos;
- geração de imagens ou outras modalidades, somente se houver integração real;
- biblioteca, histórico, modo convidado e login por e-mail;
- créditos, pagamentos e códigos, somente após implementação, revisão e testes;
- Limax e recursos avançados de automação.

A lista não confirma que esses recursos estejam disponíveis. A documentação de estado e os testes devem prevalecer sobre qualquer lista de ideias.

## O que existe e o que ainda falta

O repositório contém bases de interface para Windows e Android e componentes de etapas anteriores, incluindo integrações experimentais. Essas partes precisam ser revisadas para identificar o que funciona, o que está incompleto e o que deve ser separado ou substituído.

Ainda não foi comprovado neste projeto:
- treinamento concluído de pesos próprios do Liman Coach;
- servidor de inferência próprio em produção;
- Limax com controle real e seguro do computador;
- Aba profissional concluída nas duas plataformas;
- pagamentos, créditos e códigos prontos para uso real;
- funcionamento completo e estável de todos os fluxos de login, conversa e histórico;
- testes completos em dispositivos e computadores reais;
- documentação jurídica final para a operação real.

**Alterar a documentação não remove integrações antigas do código.** A auditoria e a eventual remoção ou separação dessas integrações são tarefas técnicas distintas.

## Previsão de lançamento

A data de **30 de abril de 2027** é uma **previsão provisória de planejamento**, não uma promessa. A data poderá mudar conforme o progresso, os testes e os recursos disponíveis. Se a versão ficar pronta e passar pelos critérios antes, o lançamento poderá ser reavaliado; se houver falhas, instabilidade, riscos de segurança ou pendências importantes, deverá ser adiado.

O objetivo é lançar somente uma versão que tenha sido compilada, testada e revisada. Não comprar créditos ou códigos antes de um anúncio oficial e de um sistema de pagamento realmente disponível.

## Privacidade, segurança e documentação legal

Antes de qualquer lançamento público ou cobrança, será necessário preparar Termos de Uso, Política de Privacidade, avisos sobre IA, condições comerciais e informações sobre permissões, conforme o funcionamento real do aplicativo. Esses documentos ainda precisam de revisão jurídica no Brasil e do responsável adulto pela atividade.

Nenhum texto promete ausência de falhas ou elimina direitos legais dos usuários. Consulte o [checklist de revisão legal](docs/REVISAO-LEGAL.md).

## Documentação por plataforma

- [Android — estado e orientações](android/README_ANDROID.md)
- [Instalação Windows](INSTALACAO-WINDOWS.md)
- [Estado da versão Windows](windows/STATUS-DA-VERSAO.txt)

Criador do projeto: **Solano Machado Monson**.
