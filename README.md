# atualizar-lattes

Skill para o Claude Code que ajuda a atualizar o Currículo Lattes a partir de e-mails e de uma pasta de documentos, com confirmação antes de cada lançamento. Ela nunca envia o currículo ao CNPq. As instruções estão em `SKILL.md`.

Para instalar, clone este repositório em `~/.claude/skills/atualizar-lattes` e abra uma conversa nova. Depois de editar no GitHub, atualize a cópia local com `git -C ~/.claude/skills/atualizar-lattes pull`.

O manual do CNPq não está no repositório. Quem tiver o PDF pode salvá-lo em `references/manual-lattes-cnpq-minuta.pdf`.

Os scripts de navegador funcionam no macOS com Google Chrome e foram testados no site do Lattes apenas na seção de cursos de curta duração.
