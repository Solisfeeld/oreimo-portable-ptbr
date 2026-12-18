#!/usr/bin/env python3
"""Folha (01/12): CKUR_0016TC — detalhes do retoque pontual, ANTES (faixa_branca v2) × DEPOIS (retoque v3) em 12× e 24×, sem marcações,
sobre cinza neutro (96). Regiões: acima do 1º "d" de "entendido" e junção "É"/"um". Só lê arquivos existentes."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
IF = Path(__file__).resolve().parents[1]
A = Image.open(IF / "candidatas/d2/faixa_branca_01dez/CKUR_0016TC_v2.png").convert("RGBA"); D = Image.open(IF / "candidatas/d2/retoque_01dez/CKUR_0016TC_v3.png").convert("RGBA")
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
REG = [("acima do 1º 'd' de 'entendido'", {12: (318, 42, 342, 62), 24: (324, 46, 337, 58)}), ("junção 'É' / 'um'", {12: (134, 40, 158, 74), 24: (138, 47, 151, 70)})]
def z(im, box, k):
    b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im); b = b.crop(box); return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")
linhas = [(f"{t} — {k}×: ANTES | DEPOIS", [z(A, bx[k], k), z(D, bx[k], k)]) for t, bx in REG for k in (12, 24)]
W = max(sum(i.width + 14 for i in ims) for _, ims in linhas) + 12; H = sum(max(i.height for i in ims) + 30 for _, ims in linhas) + 8
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 4
for t, ims in linhas:
    d.text((8, y), t, fill=(0, 0, 0), font=F); x = 8
    for i in ims:
        f.paste(i, (x, y + 22)); x += i.width + 14
    y += max(i.height for i in ims) + 30
s = IF / "folhas/CKUR_0016TC_retoque_12x_24x_01dez.png"; assert not s.exists(); f.save(s); s.chmod(0o444); print(s, f.size)
