#!/usr/bin/env python3
"""Folha de comparação das 3 versões do ICON0 D1 (só os arquivos existentes; nada é redesenhado):
  1. versão base anterior — peso ajustado (v1), ponta da cedilha clara: candidatas/_HISTORICO_ICON0/ICON0_figma_peso_ajustado_v1.png
  2. candidata ajustada (final), cedilha a 1 px:                          candidatas/_HISTORICO_ICON0/ICON0_figma_cedilha_1px.png
  3. resultado final aprovado, corpo +1 px para baixo:                    candidatas/d1/ICON0.PNG
Linhas: ícone 144×80 (1× e 3×) · legenda (8×) · INSTALAÇÃO (14×) · ÇÃO (28×, com o topo do traço verde marcado) ·
mapa de diferenças 2 × 3.  build/venv/bin/python folhas_icon0_tres_versoes.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"; H = OUT / "candidatas/_HISTORICO_ICON0"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
V = [("1. versão base anterior (peso ajustado v1)", H / "ICON0_figma_peso_ajustado_v1.png"),
     ("2. candidata ajustada (final) — cedilha a 1 px", H / "ICON0_figma_cedilha_1px.png"),
     ("3. resultado final APROVADO — corpo +1 px", OUT / "candidatas/d1/ICON0.PNG")]


def recorte(a, y0, y1, x0, x1, s, linha_traco=True):
    z = Image.fromarray(amp(a[y0:y1, x0:x1], s))
    if linha_traco and y0 <= 78 < y1:
        ImageDraw.Draw(z).line([(0, (78 - y0) * s), ((x1 - x0) * s, (78 - y0) * s)], fill=(255, 140, 0), width=1)
    return np.array(z)


def main():
    ims = [(n, np.array(Image.open(p).convert("RGB"))) for n, p in V]
    rows = [lin([rot(a, n.split(" (")[0].split(" —")[0]) for n, a in ims] + [rot(amp(a, 3), f"{n} — 3×") for n, a in ims[:1]]),
            lin([rot(amp(a, 3), f"{n} — 3×") for n, a in ims[1:]]),
            col([rot(recorte(a, 60, 80, 0, 144, 8), f"{n} — legenda, 8× (laranja = topo do traço verde)") for n, a in ims]),
            lin([rot(recorte(a, 60, 80, 66, 136, 14), f"{n.split(' —')[0].split(' (')[0]} — INSTALAÇÃO, 14×") for n, a in ims]),
            lin([rot(recorte(a, 60, 80, 110, 136, 28), f"{n.split(' —')[0].split(' (')[0]} — ÇÃO, 28×") for n, a in ims])]
    a2, a3 = ims[1][1], ims[2][1]
    dif = (a2 != a3).any(-1)
    mapa = np.full(a2.shape, 255, np.uint8); mapa[a3.mean(-1) < 200] = (200, 200, 200); mapa[dif] = (220, 0, 160)
    rows.append(rot(amp(mapa[56:80], 8), f"mapa de diferenças 2 × 3 (magenta) — 8× · {int(dif.sum())} px, linhas {int(np.where(dif.any(1))[0].min())}–{int(np.where(dif.any(1))[0].max())}"))
    t = ["1 → 2: só a cedilha e os acentos (afinamento só horizontal; a ponta da cedilha volta ao desenho do Figma); cedilha termina na linha 76 (1 px livre).",
         "2 → 3: corpo das 17 letras +1 px para baixo (linha só de haste repetida em cada letra); topo, til, acentos, largura, espaçamento e traço idênticos;",
         "       cedilha idêntica pixel a pixel, 1 px mais abaixo: termina na linha 77, encostada no traço verde (linha 78)."]
    im = Image.new("RGB", (1500, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D1_ICON0_tres_versoes.png")


if __name__ == "__main__":
    main()
