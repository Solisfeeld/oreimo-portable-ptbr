#!/usr/bin/env python3
"""Etapa gráfica (13/11): prévia da ponta superior esquerda dos carimbos de explosão (marcação vermelha do Mike).

  python3 previa_ponta.py K SAIDA.png "TÍTULO" [VAR]      (K = 1, 2, 5 ou 6; VAR = A ou B, padrão B)

Faixas no mesmo recorte (x 0–104, y 0–56) ampliado 8×, fundo xadrez = transparência:
  JP original | JP + geometria medida (ciano = anotação, não faz parte do recurso) | PT anterior |
  balão limpo v9 (sem texto) | v9 com o nome na posição anterior | v9 com o nome 4 px abaixo; embaixo, os inteiros.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
F = "/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"
FN, FT, FP = ImageFont.truetype(F, 19), ImageFont.truetype(F, 25), ImageFont.truetype(F, 17)
for f in (FN, FT, FP):
    try:
        f.set_variation_by_axes([600])
    except Exception:
        pass
X0, Y0, X1, Y1, Z = 0, 0, 104, 56, 8


def xad(im, t=4):
    a = np.array(im.convert("RGBA")).astype(float)
    yy, xx = np.indices(a.shape[:2])
    c = np.where((((yy // t) + (xx // t)) % 2)[..., None] == 0, 205, 170)
    al = a[..., 3:] / 255
    return Image.fromarray((a[..., :3] * al + c * (1 - al)).astype(np.uint8))


def zoom(im):
    return xad(im).crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST)


def geometria(t):
    d = ImageDraw.Draw(t)
    p = lambda x, y: ((x - X0) * Z, (y - Y0) * Z)
    yb = lambda x: 20.19 + 0.08 * (x - 41.5)
    cor = (0, 110, 255)
    d.line([p(4, 48.5), p(38.7, 49.07 - 0.252 * 38.7)], fill=cor, width=3)            # lado de cima do bico esquerdo
    d.line([p(38.7, 49.07 - 0.252 * 38.7), p(38.7, yb(38.7))], fill=cor, width=3)     # borda esquerda da ponta
    d.line([p(38.7, yb(38.7)), p(46.5, yb(46.5))], fill=cor, width=3)
    x = 46.5
    while x < 66.5:
        d.line([p(x, yb(x)), p(min(x + 1.5, 66.5), yb(min(x + 1.5, 66.5)))], fill=cor, width=3); x += 3
    d.line([p(66.5, yb(66.5)), p(70.6, 22.5)], fill=cor, width=3)
    d.line([p(70.6, 22.5), p(75.6, 9.7)], fill=cor, width=3)
    for (x, y), tx in (((2, 1), "azul = medição (anotação): cheio = borda que o JP mostra;"), ((2, 4), "tracejado = trecho escondido atrás do 介"),
                       ((78, 30), "vale"), ((78, 33), "(70,6; 22,5)"), ((2, 22), "ápice"), ((2, 25), "(38,7; 20,0)")):
        d.text(p(x, y), tx, fill=(0, 50, 160), font=FP, stroke_width=3, stroke_fill="white")
    return t


def main(k, saida, titulo, var="B"):
    R = E / "RECURSOS_CORRIGIDOS/imagens"
    jp = Image.open(E / f"_trabalho/png/d2/jp/image_main__s2_t00{k}.gim.png")
    pt = Image.open(E / f"_trabalho/png/d2/pt/image_main__s2_t00{k}.gim.png")
    mo = Image.open(E / f"_trabalho/v9/molde_s2_t00{k}.png")
    r0 = Image.open(R / f"d1d2_s2_t00{k}_v9{var}_r0.png")
    r4 = Image.open(R / f"d1d2_s2_t00{k}_v9{var}_r4.png")
    faixas = [("1. JP original", zoom(jp)), ("2. JP original + geometria medida da ponta", geometria(zoom(jp))),
              ("3. PT anterior (candidatas / entrega do Disco 1)", zoom(pt)),
              ("4. Balão limpo refeito (v9, sem texto): a ponta existe inteira", zoom(mo)),
              ("5. PT corrigido — opção P1: nome na mesma posição (a ponta fica atrás das letras)", zoom(r0)),
              ("6. PT corrigido — opção P2: nome 4 px abaixo (ápice e borda da ponta aparecem)", zoom(r4))]
    W, H = (X1 - X0) * Z, (Y1 - Y0) * Z
    im = Image.new("RGB", (W + 40, 60 + len(faixas) * (H + 38) + 200), "white")
    d = ImageDraw.Draw(im)
    d.text((20, 12), titulo, fill="black", font=FT)
    y = 60
    for rot, t in faixas:
        d.text((20, y), rot, fill=(20, 20, 20), font=FN)
        im.paste(t, (20, y + 30)); y += H + 38
    d.text((20, y), "Carimbo inteiro (1×):  JP  |  PT anterior  |  P1  |  P2", fill=(20, 20, 20), font=FN)
    for i, q in enumerate((jp, pt, r0, r4)):
        im.paste(xad(q).crop((0, 0, 206, 128)), (20 + i * 210, y + 32))
    im = im.crop((0, 0, W + 40, y + 32 + 128 + 16))
    im.save(saida)
    print(saida, im.size)


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3], *(sys.argv[4:5]))
