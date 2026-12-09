# atualizar-lattes

Skill para o Claude Code que ajuda qualquer pesquisador a atualizar o Currículo Lattes a partir das fontes que ele autorizar (contas de e-mail, pasta de documentos no computador ou na nuvem, bases bibliográficas), com confirmação antes de cada lançamento. Ela nunca envia o currículo ao CNPq. As instruções estão em `SKILL.md`.

Para instalar, clone este repositório em `~/.claude/skills/atualizar-lattes` e abra uma conversa nova. Depois de editar no GitHub, atualize a cópia local com `git -C ~/.claude/skills/atualizar-lattes pull`.

Para tirar dúvidas de preenchimento, o texto do manual do CNPq está em [references/manual_lattes.md](references/manual_lattes.md), com sumário e números de página. É um documento público do CNPq, convertido do PDF sem alterar o conteúdo, e as imagens de tela ficaram de fora. Os direitos sobre o manual são do CNPq.

O preenchimento pela extensão Claude in Chrome (plano B1) funciona em qualquer sistema e foi usado num teste completo em dezembro de 2026. O script `scripts/lattes_chrome.py` (plano B2) funciona só no macOS com Google Chrome e foi testado no site do Lattes apenas na seção de cursos de curta duração.

## Referência

Conselho Nacional de Desenvolvimento Científico e Tecnológico. (2026). *Manual de preenchimento do Currículo Lattes* [Minuta]. Diretoria de Análise de Resultados e Soluções Digitais, Gerência de Plataformas e Serviços Digitais. https://www.gov.br/cnpq/pt-br/manuais-de-uso-das-plataformas-do-cnpq
