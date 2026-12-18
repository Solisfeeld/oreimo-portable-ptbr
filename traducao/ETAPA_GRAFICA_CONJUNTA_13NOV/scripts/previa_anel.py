#!/usr/bin/env python3
"""Etapa gráfica (13/11): prévia G14 — contorno externo das letras dos balões de réplica do Disco 2 (verde → laranja).

  python3 previa_anel.py SAIDA.png RECURSO [RECURSO...]      (ex.: DSAO_0003TB)

Para cada balão: JP original | PT anterior (candidata F14) | PT corrigido, em 1×, e ampliação 6× do trecho da borda das
letras com mais pixels repintados (o mesmo recorte nas três versões). Fundo xadrez = transparência.
"""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
F = "/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"
FN, FT = ImageFont.truetype(F, 18), ImageFont.truetype(F, 24)
Z, RW, RH = 6, 84, 44


def xad(im, t=4):
    a = np.array(im.convert("RGBA")).astype(float)
    yy, xx = np.indices(a.shape[:2])
    c = np.where((((yy // t) + (xx // t)) % 2)[..., None] == 0, 120, 90)
    al = a[..., 3:] / 255
    return Image.fromarray((a[..., :3] * al + c * (1 - al)).astype(np.uint8))


def main(saida, nomes):
    blocos = []
    for n in nomes:
        j = Image.open(glob.glob(str(E / f"_trabalho/png/d2/jp/*{n}.gim.png"))[0]).convert("RGBA")
        p = Image.open(glob.glob(str(E / f"_trabalho/png/d2/pt/*{n}.gim.png"))[0]).convert("RGBA")
        c = Image.open(E / f"RECURSOS_CORRIGIDOS/imagens/baloes_d2_anel/{n}_v1.png").convert("RGBA")
        mud = (np.array(p) != np.array(c)).any(2)
        ys, xs = np.where(mud)
        # janela com mais pixels repintados
        ii = np.pad(mud.astype(int).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        soma = ii[RH:, RW:] - ii[:-RH, RW:] - ii[RH:, :-RW] + ii[:-RH, :-RW]
        y0, x0 = np.unravel_index(soma.argmax(), soma.shape)
        # o JP tem outro texto: recorte JP = janela equivalente na borda esquerda das letras JP
        ja = np.array(j).astype(int)
        lar = (ja[..., 0] > ja[..., 2] + 60) & (ja[..., 3] > 200)
        mj = np.zeros_like(lar); 
        import cv2
        preto = ((ja[..., :3].max(2) < 70) & (ja[..., 3] > 200)).astype(np.uint8)
        perto = cv2.dilate(preto, np.ones((15, 15), np.uint8)) > 0
        ij = np.pad((lar & perto).astype(int).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        sj = ij[RH:, RW:] - ij[:-RH, RW:] - ij[RH:, :-RW] + ij[:-RH, :-RW]
        yj, xj = np.unravel_index(sj.argmax(), sj.shape)
        w = 512 + 20 + RW * Z
        b = Image.new("RGB", (w, 3 * (max(128, RH * Z) + 30) + 40), "white")
        d = ImageDraw.Draw(b)
        d.text((0, 4), f"{n}.gim — {int(mud.sum())} pixels repintados (só a cor; alfa, letras e posição iguais)", fill="black", font=FT)
        y = 40
        for rot, im, (rx, ry) in (("JP original", j, (xj, yj)), ("PT anterior (candidata F14): anel verde", p, (x0, y0)),
                                  ("PT corrigido: anel na cor da borda do balão", c, (x0, y0))):
            d.text((0, y), rot, fill=(20, 20, 20), font=FN)
            t = xad(im)
            ImageDraw.Draw(t).rectangle([rx, ry, rx + RW - 1, ry + RH - 1], outline=(255, 0, 255))
            b.paste(t, (0, y + 26 + (RH * Z - 128) // 2))
            b.paste(xad(im).crop((rx, ry, rx + RW, ry + RH)).resize((RW * Z, RH * Z), Image.NEAREST), (532, y + 26))
            y += RH * Z + 30
        blocos.append(b)
    W = max(b.width for b in blocos)
    im = Image.new("RGB", (W + 40, sum(b.height for b in blocos) + 20 * len(blocos) + 20), "white")
    y = 20
    for b in blocos:
        im.paste(b, (20, y)); y += b.height + 20
    im.save(saida); print(saida, im.size)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
