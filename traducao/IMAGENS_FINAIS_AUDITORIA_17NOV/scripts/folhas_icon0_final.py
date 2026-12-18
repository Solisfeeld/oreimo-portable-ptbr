#!/usr/bin/env python3
"""Folha final do ICON0 D1: kanas JP | candidata atual (peso ajustado v1) | candidata ajustada (cedilha/acentos preservados) —
legenda a 10× e o ícone final em 144×80; espessuras medidas e distância do Ç ao traço.  build/venv/bin/python folhas_icon0_final.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col
from folhas_icon0_peso import mede

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
H = OUT / "candidatas/_HISTORICO_ICON0"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def cedilha(c, x0=110, x1=122):
    ult = max(int(np.where(c[:, x] > 0.02)[0].max()) for x in range(x0, x1) if (c[74:78, x] > 0.02).any())
    return ult, 78 - ult - 1


def main():
    jp = np.array(Image.open(ROOT / "build/extraido/disco1_jp/ICON0.PNG").convert("RGB"))
    v1 = np.array(Image.open(H / "ICON0_figma_peso_ajustado_v1.png").convert("RGB"))
    nova = np.array(Image.open(OUT / "candidatas/d1/ICON0.PNG").convert("RGB"))
    b = jp.astype(float)[63:78]; lum = b.mean(-1); cj = np.zeros(jp.shape[:2]); cj[63:78] = np.clip((255 - lum) / (255 - lum.min()), 0, 1)
    c0 = np.load(H / "cobertura_ICON0_figma_peso_original.npy"); c1 = np.load(H / "cobertura_ICON0_figma_peso_ajustado_v1.npy")
    c2 = np.load(OUT / "candidatas/d1/cobertura_ICON0_figma.npy")
    mj, m0, m1, m2 = mede(cj, 63, 78), mede(c0), mede(c1), mede(c2)
    rows = [rot(amp(jp[58:80], 10), "1. kanas JP originais — legenda, 10×"),
            rot(amp(v1[58:80], 10), "2. candidata atual (peso ajustado; ponta da cedilha clara) — 10×"),
            rot(amp(nova[58:80], 10), "3. candidata ajustada (cedilha e acentos com o desenho do Figma) — 10×"),
            lin([rot(nova, "4. resultado final, 144×80 (1×)"), rot(amp(nova, 4), "4. resultado final — 4×")])]
    u1, l1 = cedilha(c1); u2, l2 = cedilha(c2); u0, l0 = cedilha(c0)
    t = ["Espessura efetiva (cobertura somada nas corridas ≥ 0,5 + bordas; px da textura):",
         f"kanas JP: haste {mj['haste']} · barra {mj['barra']}",
         f"Figma antes de qualquer ajuste: haste {m0['haste']} · barra {m0['barra']} (o '≈ 3 px' citado antes era outra régua: só o comprimento da corrida ≥ 0,5)",
         f"candidata atual: haste {m1['haste']} · barra {m1['barra']} · cedilha até y {u1} → {l1} px livre até o traço (y 78)",
         f"candidata ajustada (final): haste {m2['haste']} · barra {m2['barra']} · versais y {m2['versais_y'][0]}–{m2['versais_y'][1]} ({m2['altura']} linhas) · "
         f"x {m2['solida_x'][0]}–{m2['solida_x'][1]} · centro {m2['centro']} · cedilha até y {u2} → {l2} px livre até o traço (Figma: até y {u0}, {l0} px)",
         "Logotipo, fundo, cores e traço verde = JP (0 px alterados fora da faixa da legenda)."]
    im = Image.new("RGB", (1500, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D1_ICON0_final_peso_cedilha.png")
    print(dict(kanas=mj, figma=m0, atual=m1, final=m2, cedilha_atual=(u1, l1), cedilha_final=(u2, l2)))


if __name__ == "__main__":
    main()
