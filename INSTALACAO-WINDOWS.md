# Liman Code para Windows

## Estado

O repositório contém uma base Windows em desenvolvimento. O instalador só deve ser considerado pronto quando uma execução atual do workflow **Build Windows Installer** terminar com sucesso e o artefato for testado em um computador compatível.

A prioridade atual é auditar e estabilizar a versão Windows. As instruções abaixo descrevem a etapa anterior de empacotamento e podem precisar de revisão conforme a arquitetura for atualizada.

## Instalação de uma compilação de teste

1. Abra a aba **Actions** deste repositório.
2. Selecione **Build Windows Installer**.
3. Aguarde a execução terminar com sucesso.
4. Abra a execução e procure os artefatos gerados.
5. Baixe o instalador disponível e teste-o em ambiente compatível.

O nome e a disponibilidade do arquivo dependem do resultado real do workflow. Não considere uma compilação falha como instalador pronto.

## Integração de IA antiga

Versões anteriores da base Windows usavam Ollama e modelos locais instalados separadamente. Essa integração é legada/experimental e **não é o Liman Coach próprio**. A documentação não confirma que ela esteja funcionando na versão atual nem que continuará na arquitetura final.

O Liman Coach próprio ainda precisa ser pesquisado, treinado e integrado. Não instale dependências antigas como requisito para usar um modelo próprio que ainda não existe.

## Avisos

- Não coloque chaves, senhas ou tokens no código ou no repositório.
- Teste instalação, inicialização, login e fluxos essenciais antes de distribuir.
- Registre erros e limitações encontrados.
- Não anuncie o instalador como versão final sem validação.
