#!/usr/bin/env python3
"""Auditoria (só leitura) da cor RGB dos pixels TRANSPARENTES vizinhos de pixels visíveis ("cor de sangramento").

Com filtragem bilinear (sprite escalado, posição fracionária, resolução interna > 1×) a GPU interpola RGBA não pré-multiplicado:
a borda do sprite puxa para o RGB do texel transparente vizinho. O JP usa, em geral, branco (255,255,255,0); se a conversão PT
gravou preto (0,0,0,0), aparece um contorno escuro que não existe no original.

Uso: auditar_bordas_transparentes.py SAIDA.tsv DIR_TEXTURAS rotJP:rotPT [rotJP:rotPT ...]
     (DIR_TEXTURAS/<rot>/<arquivo>.png, como gera extrair_texturas.py)
Colunas: par, arquivo, n_borda_jp, lum_media_jp, frac_escura_jp, n_borda_pt, lum_media_pt, frac_escura_pt, alerta
alerta = ESCURECEU quando frac_escura_pt - frac_escura_jp > 0,3 (borda transparente ficou escura onde o JP era claro).
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image


def borda_rgb(a):
    vis = a[..., 3] > 0
    viz = np.zeros_like(vis)
    viz[1:] |= vis[:-1]; viz[:-1] |= vis[1:]; viz[:, 1:] |= vis[:, :-1]; viz[:, :-1] |= vis[:, 1:]
    return a[(~vis) & viz][:, :3]


def medir(b):
    if len(b) == 0:
        return 0, -1.0, -1.0
    lum = b.mean(1)
    return len(b), float(lum.mean()), float((lum < 64).mean())


def main():
    saida, base, pares = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
    linhas = []
    for par in pares:
        rj, rp = par.split(":")
        for f in sorted((base / rp).glob("*.png")):
            fj = base / rj / f.name
            if not fj.exists():
                continue
            A = np.array(Image.open(fj).convert("RGBA")).astype(int)
            B = np.array(Image.open(f).convert("RGBA")).astype(int)
            if A.shape != B.shape or (A == B).all():
                continue
            nj, lj, ej = medir(borda_rgb(A))
            np_, lp, ep = medir(borda_rgb(B))
            alerta = "ESCURECEU" if np_ and ep - max(ej, 0) > 0.3 else ""
            linhas.append([par, f.name, nj, round(lj), round(ej, 2), np_, round(lp), round(ep, 2), alerta])
    saida.parent.mkdir(parents=True, exist_ok=True)
    with open(saida, "w", encoding="utf-8") as s:
        s.write("par\tarquivo\tn_borda_jp\tlum_media_jp\tfrac_escura_jp\tn_borda_pt\tlum_media_pt\tfrac_escura_pt\talerta\n")
        for l in linhas:
            s.write("\t".join(map(str, l)) + "\n")
    print(saida, len(linhas), "texturas alteradas;", sum(1 for l in linhas if l[-1]), "com alerta")


if __name__ == "__main__":
    main()
