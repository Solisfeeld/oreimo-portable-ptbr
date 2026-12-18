#!/usr/bin/env python3
"""Folha de trabalho: JP × PT anterior × versões novas do "Pegou!" (recorte da metade de baixo, ampliado)."""
import glob, sys
from PIL import Image, ImageDraw
E = "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
saida, Z, itens, pastas = sys.argv[1], int(sys.argv[2]), sys.argv[3].split(","), sys.argv[4:]
def abre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (60, 60, 70, 255)); bg.alpha_composite(im); return bg
cols = []
for it in itens:
    d, k = it.split(":"); nome = f"CUT_ORN{int(k):02d}" if d == "1" else f"CUT_ORN{k}"
    lin = [abre(glob.glob(f"{E}/_trabalho/png/d{d}/jp/*__{nome}.gim.png")[0]), abre(glob.glob(f"{E}/_trabalho/png/d{d}/pt/*__{nome}.gim.png")[0])]
    for p in pastas:
        lin.append(abre(f"{p}/d{d}/{nome}.png" if "{d}" not in p else p.format(d=d) + f"/{nome}.png"))
    cols.append(lin)
w, h = 128 * Z, 64 * Z
im = Image.new("RGB", (len(cols[0]) * (w + 6), len(cols) * (h + 6)), "white")
for r, lin in enumerate(cols):
    for c, a in enumerate(lin):
        im.paste(a.crop((0, 64, 128, 128)).resize((w, h), Image.NEAREST), (c * (w + 6), r * (h + 6)))
im.save(saida); print(im.size)
