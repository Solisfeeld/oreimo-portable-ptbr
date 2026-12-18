#!/usr/bin/env python3
"""T-8 (17/12/2026): folha de contato (PNG sem perda) das capturas reais das Dicas. Uso: <dir_capturas> <padrão glob> <saída.png> [colunas] [escala]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
d, pad, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
col = int(sys.argv[4]) if len(sys.argv) > 4 else 6
esc = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
fs = sorted(d.glob(pad))
w, h = int(480 * esc), int(272 * esc)
lin = (len(fs) + col - 1) // col
img = Image.new("RGB", (col * w, lin * (h + 14)), (40, 40, 40))
dr = ImageDraw.Draw(img)
for i, f in enumerate(fs):
    x, y = (i % col) * w, (i // col) * (h + 14)
    img.paste(Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS if esc < 1 else Image.NEAREST), (x, y + 14))
    dr.text((x + 3, y + 1), f.stem.replace("_a", ""), fill=(255, 255, 0))
img.save(out)
print(out, len(fs))
