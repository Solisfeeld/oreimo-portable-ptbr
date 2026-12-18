#!/usr/bin/env python3
"""Folha do fl_info2 — altura do corpo das letras × kanas, SEM moldura, guias ou marcações: recorte do INTERIOR da faixa do
título (dentro da moldura pontilhada original do painel), em 1× e 12× (vizinho mais próximo), sobre a cor do painel.
JP | PT aprovada (atual) | prévia +1 px; tabela de medidas em texto.  build/venv/bin/python folhas_fl_info2_altura.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FTm = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 13)
Y0, Y1, X0, X1 = 4, 21, 4, 120                 # interior da faixa (linhas 4–20; a linha 21 é a pontilhada da moldura)


def rgb(a):
    al = a[..., 3:].astype(float) / 255; fundo = a[30, 100, :3].astype(float)
    return np.clip(a[..., :3] * al + fundo * (1 - al), 0, 255).astype(np.uint8)


def medidas(a):
    fundo = a[30, 100, :3].astype(float)
    c = np.clip((fundo[2] - a[..., 2].astype(float)) / fundo[2], 0, 1); c[:4] = 0; c[21:] = 0; c[:, :5] = 0; c[:, 125:] = 0
    s = c >= 0.5; cols = s.any(0); seg = []; i = 0
    while i < len(cols):
        if cols[i]:
            j = i
            while j < len(cols) and cols[j]:
                j += 1
            ys = np.where(s[:, i:j].any(1))[0]; seg.append((i, j - 1, int(ys.min()), int(ys.max()))); i = j
        else:
            i += 1
    xs = np.where((c > 0.02).any(0))[0]; ys = np.where((c > 0.02).any(1))[0]
    return seg, (int(xs.min()), int(xs.max())), (int(ys.min()), int(ys.max()))


def main():
    itens = [("1. JP original", np.array(Image.open(ROOT / "build/imagens/disco2/jp/image_main__fl_info2.gim.png").convert("RGBA"))),
             ("2. PT anterior (aprovada)", np.array(Image.open(OUT / "candidatas/d2/fl_info2.gim.gz.png").convert("RGBA"))),
             ("3. PT corrigida (prévia +1 px)", np.array(Image.open(OUT / "candidatas/_testes_FLINFO2/fl_info2_corpo_mais_1px.png").convert("RGBA")))]
    rows = [lin([rot(rgb(a)[Y0:Y1, X0:X1], n) for n, a in itens])]
    rows += [rot(amp(rgb(a)[Y0:Y1, X0:X1], 12), f"{n} — interior da faixa do título, 12× (sem moldura nem guias)") for n, a in itens]
    t = ["Medidas (cobertura ≥ 0,5; y = linha da textura; corpo sem til e sem cedilha):"]
    for n, a in itens:
        seg, xs, ys = medidas(a)
        if n.startswith("1"):
            gr = [g for g in seg if g[3] - g[2] >= 9]; pq = [g for g in seg if 5 <= g[3] - g[2] < 9]
            t.append(f"{n}: kanas normais y {gr[0][2]}–{gr[0][3]} = {gr[0][3]-gr[0][2]+1} px · kanas pequenos (ォ ョ) y {pq[0][2]}–{pq[0][3]} = {pq[0][3]-pq[0][2]+1} px · "
                     f"largura x {xs[0]}–{xs[1]} = {xs[1]-xs[0]+1} px · total y {ys[0]}–{ys[1]}")
        else:
            I = seg[0]; minus = [g for k, g in enumerate(seg) if k in (1, 3, 4, 5, 6, 9, 10)]       # n o r m a e s (sem ç e õ)
            yb = sorted({g[3] for g in minus}); yt = sorted({g[2] for g in minus})
            t.append(f"{n}: I maiúsculo y {I[2]}–{I[3]} = {I[3]-I[2]+1} px · minúsculas (n o r m a e s) topo y {yt} base y {yb} → "
                     f"corpo {min(g[3]-g[2]+1 for g in minus)}–{max(g[3]-g[2]+1 for g in minus)} px · largura x {xs[0]}–{xs[1]} = {xs[1]-xs[0]+1} px · "
                     f"total com til/cedilha y {ys[0]}–{ys[1]} = {ys[1]-ys[0]+1} px")
    t.append("A borda pontilhada preta NÃO está nesta folha: é a moldura original do painel (pixels do JP, iguais na PT) e fica fora do recorte do interior da faixa.")
    im = Image.new("RGB", (1700, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D2_fl_info2_altura_limpa.png")
    print("\n".join(t))


if __name__ == "__main__":
    main()
