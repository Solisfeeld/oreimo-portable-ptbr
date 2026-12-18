#!/usr/bin/env python3
"""Folha (01/12): antes × depois de uma região de um balão, em 12× e 24×, sem marcações, sobre cinza neutro (96). Só lê arquivos existentes.
Uso: build/venv/bin/python folha_antes_depois_regiao_01dez.py ANTES.png DEPOIS.png x0,y0,x1,y1(12×) x0,y0,x1,y1(24×) "rótulo" SAÍDA.png (0444)"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
A, D = (Image.open(p).convert("RGBA") for p in sys.argv[1:3]); b12, b24 = (tuple(int(v) for v in s.split(",")) for s in sys.argv[3:5]); rot, dst = sys.argv[5], Path(sys.argv[6])
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
def z(im, box, k):
    b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im); b = b.crop(box); return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")
linhas = [(f"{rot} — 12×: ANTES | DEPOIS", [z(A, b12, 12), z(D, b12, 12)]), (f"{rot} — 24×: ANTES | DEPOIS", [z(A, b24, 24), z(D, b24, 24)])]
W = max(sum(i.width + 14 for i in ims) for _, ims in linhas) + 12; H = sum(max(i.height for i in ims) + 30 for _, ims in linhas) + 8
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 4
for t, ims in linhas:
    d.text((8, y), t, fill=(0, 0, 0), font=FT); x = 8
    for i in ims:
        f.paste(i, (x, y + 22)); x += i.width + 14
    y += max(i.height for i in ims) + 30
assert not dst.exists(), dst; f.save(dst); dst.chmod(0o444); print(dst, f.size)
