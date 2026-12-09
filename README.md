# atualizar-lattes

Skill para o Claude Code que ajuda a atualizar o Currículo Lattes a partir de e-mails e de uma pasta de documentos, com confirmação antes de cada lançamento. Ela nunca envia o currículo ao CNPq. As instruções estão em `SKILL.md`.

Para instalar, clone este repositório em `~/.claude/skills/atualizar-lattes` e abra uma conversa nova. Depois de editar no GitHub, atualize a cópia local com `git -C ~/.claude/skills/atualizar-lattes pull`.

Para tirar dúvidas de preenchimento, o texto do manual do CNPq (minuta de agosto de 2026) está em [references/manual_lattes.md](references/manual_lattes.md), com sumário. As imagens de tela ficaram de fora.

Os scripts de navegador funcionam no macOS com Google Chrome e foram testados no site do Lattes apenas na seção de cursos de curta duração.
