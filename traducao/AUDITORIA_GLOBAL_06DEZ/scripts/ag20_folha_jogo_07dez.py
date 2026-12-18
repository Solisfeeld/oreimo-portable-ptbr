#!/usr/bin/env python3
"""AG20: folha das capturas reais do PPSSPP (software 1x) da pausa do minijogo do D2: JP x PT vigente (ISO EXP) x candidata AG20,
com o Personagens NAO selecionado e SELECIONADO. Recorte 1:1 e ampliado 3x sem interpolação. Só leitura das capturas.
Uso: ag20_folha_jogo_07dez.py SAIDA.png JP_DIR EXP_DIR AG20_DIR"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
saida, dirs = Path(sys.argv[1]), dict(zip(("JP", "PT vigente (ISO EXP)", "candidata AG20"), sys.argv[2:5]))
BOX = (40, 100, 480, 185)   # faixa dos três rótulos da pausa (480x272)
SHOTS = (("p_titulo", "Personagens NAO selecionado"), ("p_personagens2", "Personagens SELECIONADO"))
ESC = 3
w, h = BOX[2] - BOX[0], BOX[3] - BOX[1]
linhas = []
for shot, rot in SHOTS:
    for nome, d in dirs.items():
        im = Image.open(Path(d) / "capturas" / f"{shot}_a.png").convert("RGB").crop(BOX)
        linhas.append((f"{nome} - {rot} ({shot})", im))
W = w * ESC + w + 30
sheet = Image.new("RGB", (W, len(linhas) * (h * ESC + 22)), "white")
dr = ImageDraw.Draw(sheet)
y = 0
for txt, im in linhas:
    dr.text((4, y + 4), txt + "   [1:1 | 3x sem interpolacao]", fill="black")
    sheet.paste(im, (4, y + 20))
    sheet.paste(im.resize((w * ESC, h * ESC), Image.NEAREST), (w + 20, y + 20))
    y += h * ESC + 22
sheet.save(saida)
print(saida, sheet.size)
