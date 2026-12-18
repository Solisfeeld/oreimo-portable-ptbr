#!/usr/bin/env python3
"""Folha (01/12): JP × ANTES × DEPOIS de balões do D2 em 1× e os maiores trechos alterados em 12×, sem marcações, sobre cinza neutro (96).
Uso: build/venv/bin/python folha_trechos_01dez.py SAÍDA.png MAX_TRECHOS NOME:ANTES.png:DEPOIS.png [...]   (0444; só lê arquivos existentes)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
R = Path("/home/mike/Documentos/Oreimo"); dst = Path(sys.argv[1]); maxt = int(sys.argv[2])
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
def z(im, box, k):
    b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im); b = b.crop(box); return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")
linhas = []
for arg in sys.argv[3:]:
    nome, pa, pd = arg.split(":"); V = [Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA"), Image.open(pa).convert("RGBA"), Image.open(pd).convert("RGBA")]
    mud = (np.array(V[1]) != np.array(V[2])).any(-1); lab, n = ndi.label(ndi.binary_dilation(mud, np.ones((7, 7), bool)))
    linhas.append((f"{nome} ({int(mud.sum())} px) — 1×: JP | ANTES | DEPOIS", [z(im, (0, 0) + im.size, 1) for im in V]))
    grupos = sorted(range(1, n + 1), key=lambda k: -((lab == k) & mud).sum())[:maxt]
    for k in grupos:
        ys, xs = np.where((lab == k) & mud); cx, cy = int((xs.min() + xs.max()) / 2), int((ys.min() + ys.max()) / 2); box = (cx - 9, cy - 7, cx + 10, cy + 8)
        linhas.append((f"{nome} — trecho x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()} ({int(((lab == k) & mud).sum())} px) — 12×: JP | ANTES | DEPOIS", [z(im, box, 12) for im in V]))
W = max(sum(i.width + 12 for i in ims) for _, ims in linhas) + 12; H = sum(max(i.height for i in ims) + 30 for _, ims in linhas) + 8
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 4
for t, ims in linhas:
    d.text((8, y), t, fill=(0, 0, 0), font=FT); x = 8
    for i in ims:
        f.paste(i, (x, y + 22)); x += i.width + 12
    y += max(i.height for i in ims) + 30
assert not dst.exists(), dst; f.save(dst); f.close() if hasattr(f, "close") else None; dst.chmod(0o444); print(dst, (W, H))
