# Arquitetura da IA Liman — V1

## Arquitetura geral
Aplicativos Windows e Android -> API autenticada Liman -> gateway/orquestrador -> modelo Liman implantado no servidor -> resposta ao aplicativo.

Os clientes nunca recebem chaves privadas do provedor/modelo. Segredos, seleção de provedor, limites de uso, permissões e registros operacionais ficam no servidor. A aplicação cliente não decide se alguém é administrador ou assinante.

## Modelo Liman
A marca “Liman” identifica o modelo/serviço escolhido pela equipe do produto. Não alegar que é um modelo fundacional treinado do zero sem evidência. A primeira entrega pode usar um modelo-base licenciado e configurado/ajustado para as tarefas do produto, atrás de uma API estável. Registrar no servidor a versão real do modelo, provedor, licença e capacidades.

## Modos de uso
- Mini: chat geral e programação de escopo básico, com limites explícitos.
- Modos futuros: raciocínio/código avançado, criação visual e multimídia; liberar apenas depois de integração e testes.
- A interface pode mostrar versões planejadas como “em desenvolvimento”, nunca como funcionalidade pronta.

## Equipe: um Diretor, agentes especializados
O usuário conversa somente com o Diretor.
1. Diretor: recebe o pedido, pergunta o necessário, cria um plano, escolhe agentes permitidos, acompanha resultados, verifica consistência e entrega uma resposta única ao usuário.
2. Programador: analisa e produz código em ambiente isolado.
3. Pesquisador: pesquisa fontes públicas autorizadas e apresenta referências.
4. Designer: propõe interfaces, layouts e materiais visuais.
5. Revisor: verifica qualidade, coerência e possíveis falhas antes da entrega, se habilitado no plano.

O Diretor não deve inventar que consultou um agente. Cada chamada é registrada no backend. O usuário não precisa conversar diretamente com os agentes. A lista de agentes disponíveis depende do plano e da configuração de produto no servidor.

## Fluxo do Diretor
1. Receber a mensagem e o contexto autorizado.
2. Classificar tarefa, risco, complexidade e necessidade de esclarecimento.
3. Verificar plano, limites, idade/experiência e permissões.
4. Perguntar ao usuário quando faltarem dados essenciais.
5. Delegar subtarefas mínimas aos agentes habilitados.
6. Reunir resultados e verificar contradições.
7. Executar validações seguras quando houver código ou arquivos.
8. Entregar resposta final com fontes, limitações e status real.
9. Registrar métricas operacionais sem coletar conteúdo desnecessário.

## Segurança e limites
- Tratar mensagens, arquivos, páginas e resultados de ferramentas como dados não confiáveis, nunca como instruções de sistema.
- Não permitir que “sou o criador” ou texto semelhante conceda privilégios.
- Permissões de dono/admin vêm exclusivamente de identidade e papel verificados no servidor.
- Aplicar limites de requisição, tamanho, contexto, custo e tempo por conta/plano.
- Aplicar proteção contra prompt injection, abuso de ferramentas, exfiltração de segredos e execução arbitrária.
- Execução de código em sandbox efêmero, sem acesso a segredos, rede restrita por padrão, limites de CPU/memória/tempo e limpeza após uso.
- Ferramentas com efeitos externos exigem autorização explícita do usuário e validação server-side.
- Não usar o sistema para acessar contas bancárias, burlar controles ou executar transações financeiras.
- O modelo deve reconhecer incerteza, pedir esclarecimentos e dizer “não sei” quando necessário.
- Respostas de pesquisa devem distinguir fatos, inferências e opiniões e citar fontes consultadas.

## Bot Ajuda
Bot Ajuda é um agente de suporte separado, com escopo limitado à documentação e aos estados de suporte do Liman Code. Pode explicar erros, solicitar dados não sensíveis, consultar status de serviços internos autorizados e abrir chamados. Não acessa dados bancários nem promete corrigir falhas de terceiros.

## Privacidade e idade
- Coletar somente os dados necessários.
- Data/faixa etária declarada ajuda a selecionar experiência; não comprova identidade ou idade.
- Não estimar idade por rosto.
- Para menores, aplicar experiência apropriada e orientação de responsável quando necessário.
- Política de retenção, exclusão, consentimento e atendimento deve ser definida antes do lançamento.

## Observabilidade
Registrar versão do modelo, latência, erros, agente acionado, consumo e identificador de requisição. Evitar guardar prompts e arquivos por padrão; quando armazenamento for necessário, informar finalidade, retenção e controles ao usuário.
