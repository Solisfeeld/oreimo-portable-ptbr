#!/usr/bin/env python3
"""AG19b: folha das capturas reais (PPSSPP software 1x) das linhas marginais (485-489 u). Para cada captura: caixa de diálogo 1:1 e
ampliada 2x sem interpolação; abaixo da ampliada, uma régua separada (não desenhada sobre a captura) marca x=429 (início da decoração de corações medido nas capturas).
Uso: ag19b_folha_07dez.py SAIDA.png ROTULO=CAPTURA.png ..."""
import sys
from PIL import Image, ImageDraw
saida = sys.argv[1]
itens = [a.split("=", 1) for a in sys.argv[2:]]
BOX = (0, 180, 480, 272)
E = 2
w, h = BOX[2] - BOX[0], BOX[3] - BOX[1]
alt = h * E + 40
sheet = Image.new("RGB", (w * E + 20, len(itens) * alt), "white")
d = ImageDraw.Draw(sheet)
for i, (rot, f) in enumerate(itens):
    y = i * alt
    d.text((4, y + 2), rot, fill="black")
    im = Image.open(f).convert("RGB").crop(BOX)
    sheet.paste(im.resize((w * E, h * E), Image.NEAREST), (10, y + 14))
    ry = y + 14 + h * E + 4
    for x, cor in ((429, "red"),):
        d.line((10 + x * E, ry, 10 + x * E, ry + 14), fill=cor, width=2)
        d.text((10 + x * E + 4, ry + 2), f"x={x}", fill=cor)
sheet.save(saida)
print(saida, sheet.size)
