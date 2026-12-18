#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — R atual (podre_P_haste_02dez) × retoque do Mike no Paint (anexo 19, registrado) × R corrigido.
1× (ícone inteiro), 6× (R e E), 12× (pernas do R), 24× (perna direita); mapa dos px alterados. O anexo aparece na resolução nativa
(6 px do anexo = 1 px do ícone) nas ampliações e pela média dos blocos 6×6 no 1×.
  build/venv/bin/python folha_podre_R_retoque_02dez.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

IF = Path(__file__).resolve().parent.parent; C = IF / "candidatas/d2/records"; O = C / "podre_R_retoque_02dez"
ANEXO = IF / "referencias_mike/ORN149_ref_R_retoque_anexo19_02dez.png"; OX, OY, E6 = 216, 17, 6
FUNDO = (70, 70, 70)


def comp(p):
    a = np.array(Image.open(p).convert("RGBA")).astype(float); al = a[..., 3:] / 255
    return np.round(a[..., :3] * al + 40 * (1 - al)).astype(np.uint8)


atual, novo, mapa = comp(C / "podre_P_haste_02dez/ORN149_ornament_P_haste.png"), comp(O / "ORN149_ornament_R_retoque.png"), comp(O / "px_alterados_R_retoque.png")
an128 = comp(O / "anexo19_na_grade_128.png"); anx = np.array(Image.open(ANEXO).convert("RGB"))


def corte(img, caixa, esc):
    y0, y1, x0, x1 = caixa
    return Image.fromarray(img[y0:y1, x0:x1]).resize(((x1 - x0) * esc, (y1 - y0) * esc), Image.NEAREST)


def corte_anexo(caixa, esc):
    y0, y1, x0, x1 = caixa
    a = anx[max(0, y0 * E6 - OY):y1 * E6 - OY, x0 * E6 - OX:x1 * E6 - OX]
    return Image.fromarray(a).resize((a.shape[1] * esc // E6, a.shape[0] * esc // E6), Image.NEAREST)


linhas = [("1× (ícone)", None, 1), ("6× — R e E", (30, 66, 84, 124), 6), ("12× — pernas do R", (44, 62, 86, 108), 12),
          ("24× — perna direita", (50, 60, 93, 104), 24)]
cols = ["R atual (podre_P_haste_02dez)", "retoque do Mike (anexo 19)", "R corrigido", "px alterados"]
celulas = []
for rot, caixa, esc in linhas:
    if caixa is None:
        row = [Image.fromarray(atual), Image.fromarray(an128), Image.fromarray(novo), Image.fromarray(mapa)]
    else:
        row = [corte(atual, caixa, esc), corte_anexo(caixa, esc), corte(novo, caixa, esc), corte(mapa, caixa, esc)]
    celulas.append((rot, row))
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13); M = 10; ROT = 170; TOP = 46
larg = [max(r[i].width for _, r in celulas) for i in range(4)]
alts = [max(c.height for c in r) for _, r in celulas]
W = ROT + sum(larg) + M * 5; H = TOP + sum(alts) + M * (len(alts) + 1)
fo = Image.new("RGB", (W, H), FUNDO); d = ImageDraw.Draw(fo)
d.text((M, 6), "ORN149 PODRE — R atual × retoque do Mike (anexo 19) × R corrigido", fill=(255, 255, 255), font=f)
x = ROT + M
for i, c in enumerate(cols):
    d.text((x, 24), c, fill=(255, 220, 120), font=f); x += larg[i] + M
y = TOP
for (rot, row), h in zip(celulas, alts):
    d.text((M, y + 4), rot, fill=(220, 220, 220), font=f); x = ROT + M
    for i, im in enumerate(row):
        fo.paste(im, (x, y)); x += larg[i] + M
    y += h + M
saida = IF / "folhas/ORN149_PODRE_R_retoque_02dez.png"; fo.save(saida); print(saida, fo.size)
