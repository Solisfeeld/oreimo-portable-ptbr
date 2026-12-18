#!/usr/bin/env python3
"""Folha (01/12): junções do anel entre letras de um balão do D2 (candidata atual), em 12× e 24×, sem marcações, sobre cinza neutro (96).
Uso: build/venv/bin/python folha_juncoes_01dez.py NOME PNG "rótulo:x0,y0,x1,y1" [...] → IF/folhas/<NOME>_juncoes_01dez.png (0444)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
IF = Path(__file__).resolve().parents[1]; nome, png = sys.argv[1], Path(sys.argv[2]); im = Image.open(png).convert("RGBA")
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
def z(box, k):
    b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im); b = b.crop(box); return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")
linhas = []
for arg in sys.argv[3:]:
    rot, c = arg.split(":"); box = tuple(int(v) for v in c.split(","))
    linhas.append((f"{rot} — 12× | 24× (centro)", [z(box, 12), z((box[0] + (box[2] - box[0]) // 4, box[1] + (box[3] - box[1]) // 4, box[2] - (box[2] - box[0]) // 4, box[3] - (box[3] - box[1]) // 4), 24)]))
W = max(sum(i.width + 14 for i in ims) for _, ims in linhas) + 12; H = sum(max(i.height for i in ims) + 30 for _, ims in linhas) + 8
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 4
for t, ims in linhas:
    d.text((8, y), t, fill=(0, 0, 0), font=FT); x = 8
    for i in ims:
        f.paste(i, (x, y + 22)); x += i.width + 14
    y += max(i.height for i in ims) + 30
s = IF / f"folhas/{nome}_juncoes_01dez.png"; assert not s.exists(); f.save(s); s.chmod(0o444); print(s, f.size)
