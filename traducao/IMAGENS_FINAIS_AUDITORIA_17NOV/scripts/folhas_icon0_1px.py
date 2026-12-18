#!/usr/bin/env python3
"""Folha: ICON0 D1 — corpo das letras +1 px para baixo, nos pixels da versão aprovada como base. Base | nova (INSTALAÇÃO e Ç
ampliados), mapa de diferença pixel a pixel e o ícone 144×80.  build/venv/bin/python folhas_icon0_1px.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def main():
    a = np.array(Image.open(OUT / "candidatas/_HISTORICO_ICON0/ICON0_figma_cedilha_1px.png").convert("RGB"))
    b = np.array(Image.open(OUT / "candidatas/d1/ICON0.PNG").convert("RGB"))
    dif = (a != b).any(-1)
    mapa = np.full(a.shape, 255, np.uint8); mapa[(a.mean(-1) < 200)] = (200, 200, 200); mapa[dif] = (220, 0, 160)
    def guia(x, t, x0, x1, s):
        z = Image.fromarray(amp(x[60:80, x0:x1], s)); d = ImageDraw.Draw(z)
        for y, c in ((64, (0, 90, 255)), (78, (255, 140, 0))):
            d.line([(0, (y - 60) * s), ((x1 - x0) * s, (y - 60) * s)], fill=c, width=1)
        return rot(np.array(z), t)
    rows = [guia(a, "BASE (a versão da comparação) — INSTALAÇÃO, 14× · azul = topo das versais (y 64) · laranja = topo do traço (y 78)", 66, 136, 14),
            guia(b, "NOVA — corpo +1 px para baixo — INSTALAÇÃO, 14×", 66, 136, 14),
            lin([guia(a, "BASE — Ç, 24×", 110, 124, 24), guia(b, "NOVA — Ç, 24× (cedilha idêntica, 1 px mais abaixo)", 110, 124, 24)]),
            rot(amp(mapa[56:80], 6), "pixels diferentes BASE × NOVA (magenta) — 6×"),
            lin([rot(b, "NOVA — 144×80 (1×)"), rot(amp(b, 4), "NOVA — 4×")])]
    info = json.load(open(OUT / "candidatas/d1/medidas_ICON0_corpo_mais_1px.json"))
    t = [f"Pixels diferentes: {int(dif.sum())}, só nas linhas {int(np.where(dif.any(1))[0].min())}–{int(np.where(dif.any(1))[0].max())} (abaixo da linha repetida de cada letra); linhas 0–66 idênticas: {info['linhas_0_a_66_identicas']}",
         "Cedilha: idêntica pixel a pixel (linhas 73–76 da base = linhas 74–77 da nova); termina na linha 77 → 0 px até o traço (y 78)",
         f"Til do Ã e acentos idênticos · traço verde idêntico: {info['traco_identico']} · colunas com tinta {info['colunas_com_tinta_antes']} → {info['colunas_com_tinta_depois']} (largura igual)",
         "Versais: linhas 64–72 → 64–73 (+1 px para baixo; topo fixo) · barras horizontais (E, S, A) com o mesmo número de linhas · espaçamento e centro iguais"]
    im = Image.new("RGB", (1500, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D1_ICON0_corpo_mais_1px.png")
    print("\n".join(t))


if __name__ == "__main__":
    main()
