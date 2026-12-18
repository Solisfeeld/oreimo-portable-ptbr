#!/usr/bin/env python3
"""Folha (01/12): comparação em colunas (ex.: JP × EN × PT atual × PT corrigida) de vários recursos, em escalas por linha; sem marcações,
sobre cinza neutro (96). Uso: build/venv/bin/python folha_4col_01dez.py SAÍDA.png "Rótulo do recurso|esc1,esc2|col1=png;col2=png;…" [...]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
dst = Path(sys.argv[1]); FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14); linhas = []
for arg in sys.argv[2:]:
    rot, esc, cols = arg.split("|"); cols = [c.split("=", 1) for c in cols.split(";")]
    for k in (int(e) for e in esc.split(",")):
        ims = []
        for t, p in cols:
            im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im)
            ims.append((t, b.resize((im.width * k, im.height * k), Image.NEAREST).convert("RGB")))
        linhas.append((f"{rot} — {k}×: " + " | ".join(t for t, _ in ims), [i for _, i in ims]))
W = max(sum(i.width + 10 for i in ims) for _, ims in linhas) + 10; H = sum(max(i.height for i in ims) + 26 for _, ims in linhas) + 6
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 3
for t, ims in linhas:
    d.text((6, y), t, fill=(0, 0, 0), font=FT); x = 6
    for i in ims:
        f.paste(i, (x, y + 19)); x += i.width + 10
    y += max(i.height for i in ims) + 26
assert not dst.exists(), dst; f.save(dst); dst.chmod(0o444); print(dst, (W, H))
