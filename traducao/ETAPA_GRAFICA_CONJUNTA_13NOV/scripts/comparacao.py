#!/usr/bin/env python3
"""Etapa gráfica: comparação vertical rotulada (uma imagem por faixa), com fundo xadrez para transparência e zoom opcional.

  comparacao.py SAIDA.png "TÍTULO" ESCALA img1 "rótulo1" img2 "rótulo2" ... [--recorte x0,y0,x1,y1 ESCALA_ZOOM]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FN = ImageFont.truetype("/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf", 22)
FT = ImageFont.truetype("/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf", 28)


def xadrez(w, h, t=8):
    im = Image.new("RGB", (w, h), (205, 205, 205))
    d = ImageDraw.Draw(im)
    for y in range(0, h, t):
        for x in range(0, w, t):
            if (x // t + y // t) % 2:
                d.rectangle([x, y, x + t - 1, y + t - 1], fill=(170, 170, 170))
    return im


def main():
    args = sys.argv[1:]
    rec = None
    if "--recorte" in args:
        i = args.index("--recorte")
        rec = (tuple(int(v) for v in args[i + 1].split(",")), int(args[i + 2]))
        args = args[:i] + args[i + 3:]
    saida, titulo, esc = args[0], args[1], int(args[2])
    pares = list(zip(args[3::2], args[4::2]))
    faixas = []
    for f, rot in pares:
        im = Image.open(f).convert("RGBA")
        vers = [(im, esc, rot)]
        if rec:
            vers.append((im.crop(rec[0]), rec[1], rot + f" — ampliação {rec[1]}×"))
        for img, e, r in vers:
            img = img.resize((img.width * e, img.height * e), Image.NEAREST)
            bg = xadrez(img.width, img.height)
            bg.paste(img, (0, 0), img)
            faixas.append((bg, r))
    W = max(b.width for b, _ in faixas) + 20
    H = 50 + sum(b.height + 40 for b, _ in faixas)
    out = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(out)
    d.text((10, 8), titulo, fill="black", font=FT)
    y = 50
    for b, r in faixas:
        d.text((10, y + 4), r, fill=(30, 30, 30), font=FN)
        out.paste(b, (10, y + 36))
        y += b.height + 40
    Path(saida).parent.mkdir(parents=True, exist_ok=True)
    out.save(saida)
    print(saida, out.size)


if __name__ == "__main__":
    main()
