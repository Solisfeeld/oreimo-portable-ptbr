#!/usr/bin/env python3
"""Folha (01/12): só os trechos alterados — JP × ANTES × DEPOIS em 12× e 24×, sem marcações, sobre cinza neutro (96). Trechos = agrupamentos dos
pixels alterados, ordenados pela soma do desvio (|antes − depois|); MAX por balão. Uso:
build/venv/bin/python folha_trechos_12_24_01dez.py SAÍDA.png MAX[/DESVIO_MIN] NOME:ANTES.png:DEPOIS.png [...]   (0444; só lê arquivos existentes)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
R = Path("/home/mike/Documentos/Oreimo"); dst = Path(sys.argv[1]); maxt, _, dmin = sys.argv[2].partition("/"); maxt = int(maxt); dmin = int(dmin or 1)
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
def z(im, box, k):
    b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im); b = b.crop(box); return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")
linhas = []
for arg in sys.argv[3:]:
    nome, pa, pd = arg.split(":"); V = [Image.open(R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA"), Image.open(pa).convert("RGBA"), Image.open(pd).convert("RGBA")]
    A, D = (np.array(V[i]).astype(int) for i in (1, 2)); dif = np.abs(A - D).max(-1); mud = dif >= dmin
    lab, n = ndi.label(ndi.binary_dilation(mud, np.ones((7, 7), bool)))
    for k in sorted(range(1, n + 1), key=lambda k: -dif[(lab == k) & mud].sum())[:maxt]:
        ys, xs = np.where((lab == k) & mud); cx, cy = int(np.average(xs, weights=dif[ys, xs])), int(np.average(ys, weights=dif[ys, xs]))
        rot = f"{nome} — x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()} ({len(xs)} px)"
        linhas.append((rot + " — 12×: JP | ANTES | DEPOIS", [z(im, (cx - 8, cy - 6, cx + 9, cy + 7), 12) for im in V]))
        linhas.append((rot + " — 24×: JP | ANTES | DEPOIS", [z(im, (cx - 4, cy - 3, cx + 5, cy + 4), 24) for im in V]))
W = max(sum(i.width + 10 for i in ims) for _, ims in linhas) + 10; H = sum(max(i.height for i in ims) + 26 for _, ims in linhas) + 6
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 3
for t, ims in linhas:
    d.text((6, y), t, fill=(0, 0, 0), font=FT); x = 6
    for i in ims:
        f.paste(i, (x, y + 19)); x += i.width + 10
    y += max(i.height for i in ims) + 26
assert not dst.exists(), dst; f.save(dst); dst.chmod(0o444); print(dst, (W, H))
