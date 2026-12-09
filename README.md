# atualizar-lattes

Skill para o Claude que ajuda qualquer pesquisador a atualizar o Currículo Lattes. Ela procura nas fontes que você autorizar (contas de e-mail, pasta de documentos no computador ou na nuvem, bases bibliográficas como Crossref e ORCID), compara com o seu currículo atual, gera um arquivo com o que falta incluir e só lança no Lattes o que você aprovar, item por item. Ela nunca envia o currículo ao CNPq: o botão "Enviar" é sempre seu.

## Baixar

Arquivo da versão mais recente: [atualizar-lattes.zip](https://github.com/luisaunb-star/atualizar-lattes/releases/latest/download/atualizar-lattes.zip)

O mesmo conteúdo também está em [atualizar-lattes.skill](https://github.com/luisaunb-star/atualizar-lattes/releases/latest/download/atualizar-lattes.skill), formato que o app Claude reconhece como skill. As versões anteriores ficam na página de [versões](https://github.com/luisaunb-star/atualizar-lattes/releases).

O arquivo tem uma pasta `atualizar-lattes` com o `SKILL.md` (as instruções) e as pastas `references`, `scripts` e `assets`. Não é preciso abrir nem editar nada para instalar.

## Instalar no app Claude (site, computador ou celular)

Este é o caminho para quem não usa terminal.

1. Baixe o `atualizar-lattes.zip` pelo link acima. Não descompacte.
2. No Claude, abra as Configurações e procure a área de Skills (em algumas versões ela fica em "Capacidades" ou "Personalizar").
3. Clique para enviar ou adicionar uma skill e escolha o arquivo baixado.
4. Confira se a skill aparece na lista e está ativada.
5. Abra uma conversa nova e escreva, por exemplo, "quero atualizar meu Lattes".

Se a área de Skills não aparecer, veja se o seu plano oferece skills e se a opção de execução de código e criação de arquivos está ligada nas Configurações. Os nomes dos menus mudam entre versões do app.

Uma skill instalada assim não se atualiza sozinha. Quando sair uma versão nova, baixe o arquivo de novo e envie no lugar da anterior.

## Instalar no Claude Code, baixando o arquivo

1. Baixe o `atualizar-lattes.zip` pelo link acima e descompacte.
2. Mova a pasta `atualizar-lattes` para a pasta de skills do Claude Code:
   - macOS e Linux: `~/.claude/skills/` (a pasta `.claude` fica oculta na sua pasta de usuário; no Finder, use Cmd+Shift+. para ver)
   - Windows: `%USERPROFILE%\.claude\skills\`

   Se a pasta `skills` não existir, crie. No fim, o arquivo deve estar em `~/.claude/skills/atualizar-lattes/SKILL.md`.
3. Abra uma conversa nova no Claude Code e digite `/atualizar-lattes` ou "quero atualizar meu Lattes".

Se você baixar pelo botão "Code > Download ZIP" desta página, a pasta vem com o nome `atualizar-lattes-main`. Renomeie para `atualizar-lattes` antes de mover.

## Instalar no Claude Code com git

```bash
git clone https://github.com/luisaunb-star/atualizar-lattes.git ~/.claude/skills/atualizar-lattes
```

Para atualizar depois:

```bash
git -C ~/.claude/skills/atualizar-lattes pull
```

## O que mais é preciso

Nada disso é obrigatório para começar. A skill pergunta o que você tem e se adapta.

| Recurso | Para que serve | Sem ele |
|---|---|---|
| Conector de e-mail no Claude (Gmail, Microsoft 365) | Buscar nas mensagens sem abrir o navegador | Você abre o webmail no navegador e a skill lê por lá |
| Conector do Google Drive ou OneDrive | Ler certificados e documentos na nuvem, com sua autorização | Você indica uma pasta no computador |
| Extensão [Claude in Chrome](https://chromewebstore.google.com/detail/fcoeoabgfenejglbffodgkkbkcdhcgfn) | Preencher os formulários do Lattes no seu navegador | A skill entrega um quadro campo a campo para você digitar |
| Python 3 e poppler (`pdftotext`), no Claude Code | Converter o PDF do currículo em texto para a leitura completa | A skill usa outra forma de leitura do PDF |
| macOS com Google Chrome | O script `scripts/lattes_chrome.py` (plano B2), alternativa à extensão | Use a extensão |

O preenchimento pela extensão Claude in Chrome funciona em qualquer sistema e foi usado num teste completo em dezembro de 2026. O script do plano B2 foi testado no site do Lattes apenas na seção de cursos de curta duração.

## Como funciona

1. A skill avisa o que vai ler e pergunta fontes, contas, período e como você quer abrir o Lattes.
2. Lê o seu currículo atual inteiro (PDF de conferência ou área de edição).
3. Procura nas fontes autorizadas, por área do Lattes, tudo o que pode ser incluído.
4. Gera um arquivo `Lattes - novas adicoes AAAA-MM-DD.md` com cada item, a evidência, a seção proposta e como foi conferido contra o currículo.
5. Você escolhe o que lançar. Ela confirma os detalhes e pergunta quando há dúvida sobre a seção.
6. Preenche e, só com sua autorização, salva cada item. Depois confere o que foi salvo.

Login e senha são sempre digitados por você. A skill não responde, não move e não apaga mensagens ou arquivos, e não exclui itens do Lattes sem pedido seu.

## Manual do CNPq

Para tirar dúvidas de preenchimento, o texto do manual do CNPq está em [references/manual_lattes.md](references/manual_lattes.md), com sumário e números de página. É um documento público do CNPq, convertido do PDF sem alterar o conteúdo, e as imagens de tela ficaram de fora. Os direitos sobre o manual são do CNPq.

## Problemas e sugestões

Se algo não funcionar, abra uma [issue](https://github.com/luisaunb-star/atualizar-lattes/issues) descrevendo o passo em que parou. Não cole dados pessoais, e-mails ou trechos do seu currículo.

## Referência

Conselho Nacional de Desenvolvimento Científico e Tecnológico. (2026). *Manual de preenchimento do Currículo Lattes* [Minuta]. Diretoria de Análise de Resultados e Soluções Digitais, Gerência de Plataformas e Serviços Digitais. https://www.gov.br/cnpq/pt-br/manuais-de-uso-das-plataformas-do-cnpq
