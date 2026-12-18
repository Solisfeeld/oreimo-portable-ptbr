#!/usr/bin/env python3
"""Etapa gráfica (13/11), lote 3: ponta superior esquerda — P1 × P2 × P3, v10 (fonte 31/26, Bold, acabamento JP).

  python3 previa_ponta_p123.py K SAIDA.png "TÍTULO"       (K = 1, 2, 5 ou 6)

Mesmo recorte (x 0–150, y 0–90) ampliado 6×; fundo xadrez = transparência. A linha azul da faixa 2 é só anotação.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
F = "/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"
FN, FT, FP = ImageFont.truetype(F, 19), ImageFont.truetype(F, 25), ImageFont.truetype(F, 16)
for f in (FN, FT, FP):
    f.set_variation_by_axes([600])
X0, Y0, X1, Y1, Z = 0, 0, 150, 90, 6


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
    d.line([p(4, 48.5), p(38.7, 49.07 - 0.252 * 38.7)], fill=cor, width=3)
    d.line([p(38.7, 49.07 - 0.252 * 38.7), p(38.7, yb(38.7))], fill=cor, width=3)
    d.line([p(38.7, yb(38.7)), p(46.5, yb(46.5))], fill=cor, width=3)
    x = 46.5
    while x < 66.5:
        d.line([p(x, yb(x)), p(min(x + 1.5, 66.5), yb(min(x + 1.5, 66.5)))], fill=cor, width=3); x += 3
    d.line([p(66.5, yb(66.5)), p(70.6, 22.5)], fill=cor, width=3)
    d.line([p(70.6, 22.5), p(75.6, 9.7)], fill=cor, width=3)
    for (x, y), tx in (((2, 1), "azul = medição no JP (anotação): cheio = borda visível; tracejado = trecho atrás do 介"),
                       ((2, 24), "ápice (38,7; 20,0)"), ((62, 4), "vale (70,6; 22,5)")):
        d.text(p(x, y), tx, fill=(0, 50, 160), font=FP, stroke_width=3, stroke_fill="white")
    return t


def folga(im, k):
    """menor distância vertical (px) entre a tinta marrom do nome e a da frase, nas colunas em que as duas existem"""
    a = np.array(im.convert("RGBA")).astype(int)
    marrom = (a[..., 0] < 200) & (a[..., 3] > 128) & (a[..., 0] - a[..., 2] > 30)
    melhor = None
    for x in range(0, 140):
        ys = np.where(marrom[:95, x])[0]
        if len(ys) < 2:
            continue
        saltos = np.diff(ys)
        i = saltos.argmax()
        if saltos[i] > 1 and ys[i] < 50 <= ys[i + 1] + 8:
            g = int(saltos[i] - 1)
            melhor = g if melhor is None else min(melhor, g)
    return melhor


def main(k, saida, titulo):
    R = E / "RECURSOS_CORRIGIDOS/imagens"
    jp = Image.open(E / f"_trabalho/png/d2/jp/image_main__s2_t00{k}.gim.png")
    pt = Image.open(E / f"_trabalho/png/d2/pt/image_main__s2_t00{k}.gim.png")
    v = {n: Image.open(R / f"d1d2_s2_t00{k}_v10B_{n}.png") for n in ("p1", "p2", "p3")}
    faixas = [("1. JP original", zoom(jp)), ("2. JP original + geometria medida da ponta", geometria(zoom(jp))),
              ("3. PT anterior (candidatas / entrega do Disco 1)", zoom(pt)),
              ("4. P1 — nome na posição anterior: ponta inteira, mas atrás das letras", zoom(v["p1"])),
              ("5. P2 — nome 4 px abaixo: ponta visível; nome perto da frase", zoom(v["p2"])),
              ("6. P3 — nome 3 px abaixo" + ("; frase 5 px abaixo (linha de base das outras explosões)" if k == 1 else "; frase como em P1/P2"), zoom(v["p3"]))]
    W, H = (X1 - X0) * Z, (Y1 - Y0) * Z
    im = Image.new("RGB", (W + 40, 60 + len(faixas) * (H + 38) + 200), "white")
    d = ImageDraw.Draw(im)
    d.text((20, 12), titulo, fill="black", font=FT)
    y = 60
    for rot, t in faixas:
        d.text((20, y), rot, fill=(20, 20, 20), font=FN)
        im.paste(t, (20, y + 30)); y += H + 38
    d.text((20, y), "Carimbo inteiro (1×):  JP  |  PT anterior  |  P1  |  P2  |  P3", fill=(20, 20, 20), font=FN)
    for i, q in enumerate((jp, pt, v["p1"], v["p2"], v["p3"])):
        im.paste(xad(q).crop((0, 0, 176, 128)), (20 + i * 180, y + 32))
    im = im.crop((0, 0, W + 40, y + 32 + 128 + 16))
    im.save(saida)
    print(saida, im.size, "| folga nome–frase (px): P1", folga(v["p1"], k), "P2", folga(v["p2"], k), "P3", folga(v["p3"], k))


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3])
