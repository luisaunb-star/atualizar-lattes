# Operar o Lattes e o e-mail pelo navegador (planos A e B)

## Plano A e plano B

Pergunte ao pesquisador qual prefere.

**Plano A: navegador do Claude.** Abra lattes.cnpq.br no painel de navegador do app e peça que o pesquisador faça o login ali. Não exige instalar nada nem mexer no Chrome, e o Claude só alcança o que for aberto nesse painel. Limitação conhecida: em novembro de 2026 os cliques nos menus não abriam as janelas das seções. Por isso, teste primeiro abrindo uma seção. Se a janela não aparecer depois de duas tentativas, avise e proponha o plano B, em vez de insistir. Não use execução de código na página para contornar: nesse navegador ela serve só para inspecionar.

**Plano B: o Claude controla o navegador do pesquisador.**

- **B1. Extensão Claude in Chrome** (preferida). Instalar, entrar com a mesma conta do Claude e fazer o login no Lattes no Chrome. O Claude clica e digita como uma pessoa.
- **B2. Chrome no macOS com o script desta skill.** O pesquisador ativa "Visualizar > Desenvolvedor > Permitir JavaScript de eventos da Apple". Essa opção permite que programas no computador executem código nas páginas abertas, inclusive nas que têm login. Explique isso antes, deixe a ativação para o pesquisador e lembre de desligar no fim.

Se nenhum plano funcionar, entregue o quadro campo a campo para o pesquisador digitar.

O login feito num navegador não vale no outro.

## Entrar no Lattes

Peça que o pesquisador acesse lattes.cnpq.br no navegador combinado, clique em "Atualizar currículo", faça o login e avise quando a área de edição estiver aberta. Não entre nem abra a página por conta própria antes do aviso. Espere a tela de edição (endereço com `cvlattesweb`). Estar logado no Claude ou na busca pública não é o mesmo que estar logado no Lattes. A sessão expira.

## Como a tela funciona

Cada seção abre numa janela sobre a página, dentro de um quadro (iframe). A lista de itens é a primeira janela e o formulário é a segunda. "Salvar" grava o item. "Enviar", no topo da página, submete o currículo e não é usado.

## Script

`scripts/lattes_chrome.py` opera a aba de edição aberta no Chrome (plano B2). Foi montado a partir do preenchimento de "Curso de curta duração ministrado". Em outras seções, rode `fields` antes de preencher, porque os nomes dos campos mudam, e confira o resultado na tela.

```bash
python3 scripts/lattes_chrome.py status
python3 scripts/lattes_chrome.py sections
python3 scripts/lattes_chrome.py open "Curso de curta duração ministrado"
python3 scripts/lattes_chrome.py items --filter "parte do título"
python3 scripts/lattes_chrome.py item NUMERO_DO_REGISTRO
python3 scripts/lattes_chrome.py close
python3 scripts/lattes_chrome.py new
python3 scripts/lattes_chrome.py fields --options
python3 scripts/lattes_chrome.py fill campos.json
python3 scripts/lattes_chrome.py find-author "sobrenome"
python3 scripts/lattes_chrome.py pick-author "Nome Completo (SOBRENOME, N.)"
python3 scripts/lattes_chrome.py new-author "Nome Completo" "SOBRENOME, N."
python3 scripts/lattes_chrome.py move-author "SOBRENOME" up
python3 scripts/lattes_chrome.py authors
python3 scripts/lattes_chrome.py save
```

`campos.json` é um objeto com o nome do campo e o valor. Em listas, vale o texto da opção. Em botões de opção, o valor do botão (`fields --options` mostra os valores). Exemplo para curso de curta duração:

```json
{
  "F_COD_PROD": "2B9",
  "f_titulo": "Título do curso",
  "f_ano": "2026",
  "f_pais": "Brasil",
  "F_IDIOMA": "Português",
  "f_participacao": "Docente",
  "f_duracao": "2",
  "f_unidade": "horas",
  "f_inst": "Instituição promotora",
  "f_local": "Local",
  "f_cidade": "Cidade",
  "f_ref": "Data, horário e duração real."
}
```

Em `F_COD_PROD`, os códigos de 2B1 a 2B9 são os níveis do curso. Confirme na tela qual corresponde a cada nível (2B9 é "Outro").

## Cuidados aprendidos no uso

- Botão de opção marcado não diz qual opção está marcada. Leia o valor (`fields` mostra), não conclua que é "sim".
- O mesmo nome pode ter várias formas de citação na lista de autores. Use a que o pesquisador prefere.
- Coautores entram na ordem em que são escolhidos. Confira com `authors` e ajuste com `move-author`.
- Antes de criar alguém com `new-author`, procure a pessoa em "Listar todos" e por sobrenome ou primeiro nome (`find-author`). Só crie se ela não estiver lá, com o nome completo confirmado.
- Instituições, cursos e periódicos escolhidos pela lupa não são preenchidos pelo script. Peça que o pesquisador escolha ou use a extensão.
- Se aparecer uma mensagem de validação ao salvar, o script a devolve em `alerta`. Resolva antes de tentar de novo, para não duplicar.
- Depois de `save`, sempre rode `items` e reabra o item.

## Cuidados com a extensão Claude in Chrome (plano B1)

Aprendidos no uso, em dezembro de 2026:

- **A aba pode sair do grupo que a extensão controla** quando o pesquisador abre ou recarrega a página. Se a aba do Lattes sumir da lista, peça que ele a deixe aberta e avise, e retome nela. Não abra outra sessão do Lattes por conta própria.
- **A conexão com o navegador pode cair no meio de um formulário.** Ao voltar, leia o formulário antes de repetir qualquer passo, para não duplicar autores ou salvar duas vezes.
- **O próprio nome do pesquisador pode não ser aceito quando escolhido por script.** Se o Lattes recusar o salvamento dizendo que o nome do pesquisador não está entre os autores ou membros, remova a linha e escolha a sugestão com um clique de mouse.
- **Periódico que não aparece pelo nome** costuma aparecer pelo ISSN na janela da lupa.
- **Curso ou programa ausente da lista da instituição:** não escolha um parecido. Deixe o campo em branco, salve se o Lattes aceitar e avise o pesquisador.
- **Coordenação digitada sem vínculo a um currículo** gera um aviso de que o Lattes não consegue validar o projeto. O item é salvo mesmo assim. Avise o pesquisador e, se a pessoa tiver currículo, prefira escolhê-la pela lista.

## Ler uma caixa de e-mail no navegador

Prefira o conector de e-mail. Para uma conta sem conector, peça que o pesquisador abra o webmail dela no navegador combinado e avise. Não procure nas abas sem esse pedido. Use a busca do próprio webmail com os grupos de `buscas_por_secao.md` e leia a lista de resultados. Abra mensagens só quando a lista não bastar, sem marcar, responder, mover ou apagar, e devolva a aba à caixa de entrada ao terminar.

No Gmail, a lista de resultados fica em linhas `tr.zA` e a mensagem aberta em `div.a3s`. Em outros provedores (Outlook, Zimbra, Roundcube), leia a estrutura da página antes, porque ela é outra.
