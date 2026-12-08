#!/usr/bin/env python3
"""Opera a aba de edição do Currículo Lattes aberta no Google Chrome (macOS).

Requer: o pesquisador logado no Lattes e a opção do Chrome
"Visualizar > Desenvolvedor > Permitir JavaScript de eventos da Apple" ativada.

Não existe comando para "Enviar" (submeter o currículo ao CNPq) nem para
excluir itens. É proposital.
"""
import argparse
import json
import subprocess
import sys
import time

APPLESCRIPT = """
on run argv
  tell application "Google Chrome"
    repeat with w in windows
      repeat with t in tabs of w
        if URL of t contains "wwws.cnpq.br/cvlattesweb" then
          return execute t javascript (item 1 of argv)
        end if
      end repeat
    end repeat
  end tell
  return "__SEM_ABA__"
end run
"""

HELPERS = r"""
var frames = function(){ return Array.from(document.querySelectorAll('iframe')).filter(function(f){ return f.offsetWidth > 0; }); };
var formDoc = function(){ var f = frames(); if(!f.length) throw new Error('nenhuma janela aberta'); return f[f.length-1].contentDocument; };
var listDoc = function(){ var f = frames(); if(!f.length) throw new Error('nenhuma lista aberta'); var l = f.filter(function(x){ return /_lista/.test(x.src); }); return (l[0] || f[0]).contentDocument; };
var txt = function(e){ return (e.textContent || e.value || '').replace(/\s+/g, ' ').trim(); };
var norm = function(s){ return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); };
var links = function(d, re){ return Array.from(d.querySelectorAll('a,button,input[type=button],input[type=submit]')).filter(function(a){ return re.test(txt(a)) && a.offsetParent !== null; }); };
var holder = function(){ var h = formDoc().getElementById('autorHolder'); if(!h) throw new Error('este formulario nao tem lista de autores'); return h; };
var authorRows = function(){ return Array.from(holder().querySelectorAll('tr')).filter(function(r){ return r.querySelector('img[src*="lixeira"]'); }); };
var authorList = function(){ return authorRows().map(function(r, i){ return (i+1) + '. ' + txt(r).replace(/^autor /, ''); }); };
"""

BODIES = {
    "status": r"""
      var t = document.body.innerText;
      return {titulo: document.title,
              ultima_atualizacao: (t.match(/Última atualização:[^\n]*/) || [''])[0],
              ultima_publicacao: (t.match(/Última publicação:[^\n]*/) || [''])[0],
              alteracoes_nao_enviadas: /ainda não foram enviadas/.test(t),
              janelas_abertas: frames().length};
    """,
    "sections": r"""
      var n = Array.from(document.querySelectorAll('a')).filter(function(a){ return /modalCV1\.setarUrl/.test(a.getAttribute('onclick') || ''); }).map(txt).filter(Boolean);
      return {secoes: Array.from(new Set(n)).sort()};
    """,
    "open": r"""
      var a = Array.from(document.querySelectorAll('a')).filter(function(x){ var o = x.getAttribute('onclick') || ''; return /modalCV1\.setarUrl/.test(o) && !/divulgacao_cientifica=S/.test(o) && norm(txt(x)) === norm(ARGS.name); })[0];
      if(!a) throw new Error('secao nao encontrada; use o comando sections');
      a.click(); return {aberta: txt(a)};
    """,
    "items": r"""
      var rows = Array.from(listDoc().querySelectorAll('tr[onclick]')).filter(function(r){ return /f_seq=/.test(r.getAttribute('onclick')); });
      var out = rows.map(function(r){ return {seq: r.getAttribute('onclick').match(/f_seq=(\d+)/)[1], linha: Array.from(r.cells).map(txt).filter(Boolean).join(' | ')}; });
      if(ARGS.filter) out = out.filter(function(i){ return norm(i.linha).indexOf(norm(ARGS.filter)) >= 0; });
      return {total_na_secao: rows.length, itens: out};
    """,
    "item": r"""
      var re = new RegExp('f_seq=' + ARGS.seq + '(?!\\d)');
      var r = Array.from(listDoc().querySelectorAll('tr[onclick]')).filter(function(x){ return re.test(x.getAttribute('onclick')); })[0];
      if(!r) throw new Error('item nao encontrado na lista aberta');
      r.click(); return {aberto: ARGS.seq};
    """,
    "new": r"""
      var a = links(listDoc(), /Incluir novo item/)[0];
      if(!a) throw new Error('botao Incluir novo item nao encontrado');
      a.click(); return {formulario: 'novo'};
    """,
    "fields": r"""
      var d = formDoc(), out = {}, opts = {};
      Array.from(d.querySelectorAll('input,textarea,select')).forEach(function(e){
        if(e.type === 'hidden' || !e.name) return;
        if(e.type === 'radio' || e.type === 'checkbox'){
          (opts[e.name] = opts[e.name] || []).push(e.value);
          if(e.checked) out[e.name] = e.value; else if(!(e.name in out)) out[e.name] = null;
        } else if(e.tagName === 'SELECT'){
          out[e.name] = e.selectedIndex >= 0 ? e.options[e.selectedIndex].text : '';
          if(e.options.length <= 12) opts[e.name] = Array.from(e.options).map(function(o){ return o.text; });
        } else { out[e.name] = e.value; }
      });
      return ARGS.options ? {campos: out, opcoes: opts} : {campos: out};
    """,
    "fill": r"""
      var d = formDoc(), done = {}, failed = {};
      Object.keys(ARGS.values).forEach(function(n){
        var v = String(ARGS.values[n]);
        var els = Array.from(d.querySelectorAll('[name="' + n + '"]'));
        if(!els.length){ failed[n] = 'campo inexistente'; return; }
        var e = els[0];
        if(e.type === 'radio'){
          var r = els.filter(function(x){ return x.value === v; })[0];
          if(!r){ failed[n] = 'opcao inexistente'; return; }
          r.click(); done[n] = v; return;
        }
        if(e.tagName === 'SELECT'){
          var o = Array.from(e.options).filter(function(x){ return x.text === v || x.value === v; })[0];
          if(!o){ failed[n] = 'opcao inexistente'; return; }
          e.value = o.value;
        } else { e.value = v; }
        ['input','change','blur'].forEach(function(t){ e.dispatchEvent(new Event(t, {bubbles: true})); });
        done[n] = v;
      });
      return {preenchidos: done, falhas: failed};
    """,
    "authors": r"""
      return {autores: authorList()};
    """,
    "list_all_authors": r"""
      links(holder(), /^Listar todos$/)[0].click(); return {ok: true};
    """,
    "find_author": r"""
      var m = Array.from(formDoc().querySelectorAll('.tree-wrapper a')).filter(function(a){ return a.offsetParent !== null && norm(txt(a)).indexOf(norm(ARGS.query)) >= 0; }).map(txt);
      return {encontrados: m};
    """,
    "pick_author": r"""
      var a = Array.from(formDoc().querySelectorAll('.tree-wrapper a')).filter(function(x){ return x.offsetParent !== null && txt(x) === ARGS.label; })[0];
      if(!a) return {nao_encontrado: true};
      a.click(); return {autores: authorList()};
    """,
    "new_author_open": r"""
      links(holder(), /^Incluir novo$/)[0].click(); return {ok: true};
    """,
    "new_author_confirm": r"""
      var d = formDoc();
      [['nomeAutor', ARGS.name], ['nomeAutorComoCitado', ARGS.citation]].forEach(function(p){
        var e = d.getElementById(p[0]); e.focus(); e.value = p[1];
        ['input','change','keyup','blur'].forEach(function(t){ e.dispatchEvent(new Event(t, {bubbles: true})); });
      });
      var w = d.getElementById('nomeAutor');
      while(w.parentElement){ w = w.parentElement; var b = links(w, /^confirmar$/); if(b.length){ b[0].click(); return {autores: authorList()}; } }
      throw new Error('botao confirmar nao encontrado');
    """,
    "move_author": r"""
      var r = authorRows().filter(function(x){ return norm(txt(x)).indexOf(norm(ARGS.query)) >= 0; });
      if(r.length !== 1) throw new Error('o filtro deve corresponder a um unico autor');
      var img = r[0].querySelector('img[src*="' + (ARGS.direction === 'up' ? 'up' : 'down') + '-arrow"]');
      img.click(); return {autores: authorList()};
    """,
    "save": r"""
      var d = formDoc(), b = links(d, /^Salvar$/)[0];
      if(!b) throw new Error('nenhum formulario com botao Salvar na janela de cima');
      window.__alertaLattes = '';
      d.defaultView.alert = function(m){ window.__alertaLattes = String(m); };
      b.click(); return {clicado: 'Salvar'};
    """,
    "after_save": r"""
      return {alerta: window.__alertaLattes || '', janelas_abertas: frames().length};
    """,
    "close": r"""
      var m = Array.from(document.querySelectorAll('.modal_holder')).filter(function(x){ return getComputedStyle(x).display !== 'none'; });
      if(!m.length) return {abertas: 0};
      m[m.length-1].querySelector('img[src*="modal_fechar"]').click();
      return {abertas: m.length - 1};
    """,
}


def build_js(command, args=None):
    """Monta o JavaScript de um comando. Os argumentos viajam como JSON."""
    return (
        "(function(){ try { var ARGS = %s; %s var r = (function(){ %s })(); return JSON.stringify(r); }"
        " catch(e) { return JSON.stringify({erro: e.message}); } })()"
    ) % (json.dumps(args or {}, ensure_ascii=False), HELPERS, BODIES[command])


def run(command, args=None):
    proc = subprocess.run(
        ["osascript", "-e", APPLESCRIPT, build_js(command, args)],
        capture_output=True, text=True,
    )
    out = proc.stdout.strip()
    if proc.returncode != 0:
        sys.exit("Falha no AppleScript: " + proc.stderr.strip())
    if out == "__SEM_ABA__":
        sys.exit("Nenhuma aba de edição do Lattes aberta no Chrome. Peça o login do pesquisador.")
    try:
        result = json.loads(out)
    except ValueError:
        sys.exit("Resposta inesperada do Chrome: " + out[:300])
    if "erro" in result:
        sys.exit("Erro na página: " + result["erro"])
    return result


def show(result):
    print(json.dumps(result, ensure_ascii=False, indent=2))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    for name in ("status", "sections", "new", "authors", "save", "close"):
        s.add_parser(name)
    s.add_parser("open").add_argument("name")
    s.add_parser("items").add_argument("--filter", default="")
    s.add_parser("item").add_argument("seq", type=int)
    s.add_parser("fields").add_argument("--options", action="store_true")
    s.add_parser("fill").add_argument("json_file")
    s.add_parser("find-author").add_argument("query")
    s.add_parser("pick-author").add_argument("label")
    na = s.add_parser("new-author")
    na.add_argument("name")
    na.add_argument("citation")
    mv = s.add_parser("move-author")
    mv.add_argument("query")
    mv.add_argument("direction", choices=["up", "down"])
    a = p.parse_args()

    if a.cmd in ("status", "sections", "authors", "close"):
        show(run(a.cmd))
    elif a.cmd in ("open", "item", "new"):
        show(run(a.cmd, {k: v for k, v in vars(a).items() if k != "cmd"}))
        time.sleep(4)
    elif a.cmd == "items":
        show(run("items", {"filter": a.filter}))
    elif a.cmd == "fields":
        show(run("fields", {"options": a.options}))
    elif a.cmd == "fill":
        with open(a.json_file, encoding="utf-8") as fh:
            show(run("fill", {"values": json.load(fh)}))
    elif a.cmd == "find-author":
        run("list_all_authors")
        time.sleep(1)
        show(run("find_author", {"query": a.query}))
    elif a.cmd == "pick-author":
        result = run("pick_author", {"label": a.label})
        if result.get("nao_encontrado"):
            run("list_all_authors")
            time.sleep(1)
            result = run("pick_author", {"label": a.label})
        show(result)
    elif a.cmd == "new-author":
        run("new_author_open")
        time.sleep(1)
        show(run("new_author_confirm", {"name": a.name, "citation": a.citation}))
    elif a.cmd == "move-author":
        show(run("move_author", {"query": a.query, "direction": a.direction}))
    elif a.cmd == "save":
        run("save")
        time.sleep(5)
        result = run("after_save")
        result["conferir"] = "rode items e reabra o item salvo"
        show(result)


if __name__ == "__main__":
    main()
