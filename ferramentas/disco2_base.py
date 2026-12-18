#!/usr/bin/env python3
"""Base de sistema do Disco 2 a partir das decisões aprovadas do Disco 1 (03/11/2026).

Gera em traducao/disco2/sistema/ (só cria; nunca sobrescreve um arquivo existente):
  envpsp.tsv          estrutura do envpsp.dat JP do Disco 2; PT = o do Disco 1 quando a string JP é idêntica
                      (NT "Disco 1 token N"); EN = alinhamento com o envpsp.dat EN do Disco 2.
  envpsp_numeros.tsv  os ajustes numéricos do Disco 1 (Histórico e Fluxograma) levados à posição equivalente,
                      localizada pela janela de tokens vizinhos; sem posição única, fica de fora e é relatado.
  album.tsv           títulos do AlbumList.txt JP do Disco 2; PT = o do Disco 1 quando o título JP é idêntico.
O Disco 1 é só lido.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import envpsp  # noqa: E402
from oreimo_core import gpda  # noqa: E402
import album  # noqa: E402

D1, D2 = ROOT / "traducao" / "disco1" / "sistema", ROOT / "traducao" / "disco2" / "sistema"
EXT = ROOT / "build" / "extraido"
JANELA = 6


def _ler(tsv):
    with open(tsv, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def _gravar(caminho, campos, linhas, rel):
    if caminho.exists():
        rel.append(f"{caminho.name}: já existe, mantido")
        return
    with open(caminho, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    rel.append(f"{caminho.name}: {len(linhas)} linhas")


def envpsp_tsv(rel):
    pt1 = {}
    for r in _ler(D1 / "envpsp.tsv"):
        if r["pt"]:
            pt1.setdefault(r["jp"], (r["pt"], r["token"]))
    _h, tj = envpsp.tokenize((EXT / "disco2_jp" / "envpsp.dat").read_bytes())
    _h, te = envpsp.tokenize((EXT / "disco2_en" / "envpsp.dat").read_bytes())
    amap = envpsp.align_strings(tj, te)
    linhas, reusadas = [], 0
    for i, (k, v) in enumerate(tj):
        if k != "s":
            continue
        jp = v.replace("\n", "\\n")
        en = " / ".join(amap.get(i, [])).replace("\n", "\\n")
        pt, nt = "", ""
        if jp in pt1:
            pt, tok = pt1[jp]
            nt = f"Disco 1 token {tok}"
            reusadas += 1
        linhas.append(dict(token=i, jp=jp, en=en, pt=pt, nt=nt))
    _gravar(D2 / "envpsp.tsv", ["token", "jp", "en", "pt", "nt"], linhas, rel)
    rel.append(f"  strings: {len(linhas)}; PT do Disco 1 (JP idêntico): {reusadas}")


def numeros_tsv(rel):
    _h, t1 = envpsp.tokenize((EXT / "disco1_jp" / "envpsp.dat").read_bytes())
    _h, t2 = envpsp.tokenize((EXT / "disco2_jp" / "envpsp.dat").read_bytes())
    linhas = []
    for r in _ler(D1 / "envpsp_numeros.tsv"):
        i = int(r["token"])
        viz = t1[i - JANELA:i + JANELA + 1]
        cand = [j for j in range(JANELA, len(t2) - JANELA) if t2[j - JANELA:j + JANELA + 1] == viz]
        if len(cand) == 1:
            linhas.append(dict(token=cand[0], original=r["original"], novo=r["novo"],
                               nota=f"Disco 1 token {i}: {r['nota']}"))
        else:
            rel.append(f"  número do token {i} (Disco 1): {len(cand)} posições no Disco 2 — não levado")
    _gravar(D2 / "envpsp_numeros.tsv", ["token", "original", "novo", "nota"], linhas, rel)


def album_tsv(rel):
    pt1 = {r["jp"]: r["pt"] for r in _ler(D1 / "album.tsv") if r["pt"]}
    res = (EXT / "disco2_jp" / "RES.DAT").read_bytes()
    off, sz = gpda.find_path(res, album.CAMINHO)
    linhas, k = [], 0
    for l in res[off:off + sz].split(b"\n"):
        if l.startswith(b'"'):
            jp = l[1:l.index(b'"', 1)].decode("cp932")
            linhas.append(dict(n=k, jp=jp, pt=pt1.get(jp, ""), nota="Disco 1" if jp in pt1 else ""))
            k += 1
    _gravar(D2 / "album.tsv", ["n", "jp", "pt", "nota"], linhas, rel)
    rel.append(f"  títulos: {k}; PT do Disco 1: {sum(1 for x in linhas if x['pt'])}")


def main():
    D2.mkdir(parents=True, exist_ok=True)
    rel = []
    envpsp_tsv(rel)
    numeros_tsv(rel)
    album_tsv(rel)
    print("\n".join(rel))


if __name__ == "__main__":
    main()
