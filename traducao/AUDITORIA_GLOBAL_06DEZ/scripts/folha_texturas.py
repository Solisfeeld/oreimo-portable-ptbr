#!/usr/bin/env python3
"""Folha comparativa de texturas: colunas = fontes (d2jp, d2en, d2pt, d1pt…), linhas = fundos (xadrez, branco, preto, cinza),
cada célula ampliada por fator inteiro (vizinho mais próximo). Só leitura das texturas.

Uso: folha_texturas.py SAIDA.png ESCALA DIR_TEXTURAS NOME_ARQUIVO_PNG rot1 rot2 ... [--recorte x0,y0,x1,y1]
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rotulos import fonte  # noqa: E402

FUNDOS = (("xadrez", None), ("branco", (255, 255, 255)), ("preto", (0, 0, 0)), ("cinza", (128, 128, 128)),
          ("laranja", (240, 150, 40)))


def xadrez(w, h, c=8):
    im = Image.new("RGB", (w, h), (200, 200, 200))
    d = ImageDraw.Draw(im)
    for y in range(0, h, c):
        for x in range(0, w, c):
            if (x // c + y // c) % 2:
                d.rectangle([x, y, x + c - 1, y + c - 1], fill=(150, 150, 150))
    return im


def main():
    args = sys.argv[1:]
    rec = None
    if "--recorte" in args:
        i = args.index("--recorte")
        rec = tuple(int(v) for v in args[i + 1].split(","))
        args = args[:i] + args[i + 2:]
    saida, esc, base, nome, rots = Path(args[0]), int(args[1]), Path(args[2]), args[3], args[4:]
    ims = []
    for r in rots:
        p = base / r / nome
        im = Image.open(p).convert("RGBA") if p.exists() else None
        if im is not None and rec:
            im = im.crop(rec)
        ims.append(im)
    w = max(i.width for i in ims if i) * esc
    h = max(i.height for i in ims if i) * esc
    pad, top = 6, 16
    folha = Image.new("RGB", (len(rots) * (w + pad) + pad, len(FUNDOS) * (h + pad + top) + pad), (40, 40, 40))
    d = ImageDraw.Draw(folha)
    for j, (fn, cor) in enumerate(FUNDOS):
        for k, (r, im) in enumerate(zip(rots, ims)):
            x, y = pad + k * (w + pad), pad + j * (h + pad + top)
            d.text((x, y), f"{r} / {fn}", fill=(255, 255, 255), font=fonte(11))
            if im is None:
                continue
            big = im.resize((im.width * esc, im.height * esc), Image.NEAREST)
            fundo = xadrez(big.width, big.height, max(esc * 2, 8)) if cor is None else Image.new("RGB", big.size, cor)
            fundo.paste(big, (0, 0), big)
            folha.paste(fundo, (x, y + top))
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida)
    print(saida, folha.size)


if __name__ == "__main__":
    main()
