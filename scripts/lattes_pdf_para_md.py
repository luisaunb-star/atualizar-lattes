#!/usr/bin/env python3
"""Converte o PDF do Currículo Lattes em .md, sem perder texto.

Uso: python3 lattes_pdf_para_md.py "Currículo.pdf" [-o saida.md]
Requer pdftotext e pdfinfo (poppler). Nunca sobrescreve um arquivo existente.
"""
import argparse
import os
import re
import subprocess

TITULOS = [
    "Identificação", "Endereço", "Idiomas", "Prêmios e títulos", "Formação acadêmica/titulação",
    "Pós-doutorado", "Formação complementar", "Atuação profissional", "Linhas de pesquisa",
    "Projetos", "Revisor de periódico", "Membro de corpo editorial", "Áreas de atuação",
    "Producão", "Produção", "Artigos completos publicados em periódicos",
    "Artigos aceitos para publicação", "Livros publicados", "Capítulos de livros publicados",
    "Textos em jornais", "Trabalhos publicados em anais de eventos", "Artigos em revistas",
    "Apresentação de trabalho e palestra", "Outras produções bibliográficas", "Produção técnica",
    "Trabalhos técnicos", "Demais produções técnicas", "Inovação",
    "Educação e Popularização de C&T", "Orientações e Supervisões", "Eventos", "Bancas",
    "Totais de produção",
]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, check=True).stdout.decode("utf-8", "ignore")


def visiveis(texto):
    return len(re.sub(r"\s", "", texto))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pdf")
    p.add_argument("-o", "--saida")
    a = p.parse_args()

    paginas = int(re.search(r"Pages:\s+(\d+)", run(["pdfinfo", a.pdf])).group(1))
    destino = a.saida or os.path.splitext(a.pdf)[0] + ".md"
    base, ext = os.path.splitext(destino)
    n = 2
    while os.path.exists(destino):
        destino = f"{base} ({n}){ext}"
        n += 1

    linhas, sem_texto, marcas = [], [], 0
    secoes = []
    for pag in range(1, paginas + 1):
        texto = run(["pdftotext", "-layout", "-f", str(pag), "-l", str(pag), a.pdf, "-"]).replace("\f", "")
        if visiveis(texto) < 50:
            sem_texto.append(pag)
        linhas.append(f"<!-- página {pag} -->")
        marcas += visiveis(linhas[-1])
        for linha in texto.split("\n"):
            limpa = linha.strip()
            recuo = len(linha) - len(linha.lstrip())
            if recuo <= 6 and any(limpa == t or limpa.startswith(t + " (") for t in TITULOS):
                secoes.append((limpa, len(linhas) + 1))
                linhas.append("## " + limpa)
                marcas += 2
            elif limpa:
                linhas.append(linha.rstrip())

    conteudo = "\n".join(linhas) + "\n"
    with open(destino, "w", encoding="utf-8") as fh:
        fh.write(conteudo)

    original = visiveis(run(["pdftotext", "-layout", a.pdf, "-"]))
    convertido = visiveis(conteudo) - marcas
    data = re.search(r"Última atualização do currículo em\s*([\d/]+)", conteudo)

    print(f"Arquivo: {destino}")
    print(f"Páginas: {paginas}; linhas: {len(linhas)}")
    print(f"Última atualização do currículo: {data.group(1) if data else 'não encontrada'}")
    print(f"Texto no PDF e no .md (caracteres visíveis): {original} e {convertido}"
          + (" (confere)" if original == convertido else " (DIVERGE, revisar)"))
    if sem_texto:
        print(f"Páginas quase sem texto, abrir como imagem: {sem_texto}")
    print("\nSeções (título e linha inicial), para ler em blocos até o fim:")
    for titulo, linha in secoes:
        print(f"  {linha:5}  {titulo}")


if __name__ == "__main__":
    main()
