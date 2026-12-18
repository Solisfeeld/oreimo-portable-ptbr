#!/usr/bin/env python3
"""Folha (01/12): fio/mancha no miolo — balões representativos do D2: JP × ANTES × DEPOIS em 1× e o maior trecho corrigido em 8×, sem
marcações, sobre cinza neutro (96). Só lê arquivos existentes.
Uso: build/venv/bin/python folha_fundo_bordas_representativos_01dez.py NOME [...] → IF/folhas/FUNDO_BORDAS_D2_representativos_01dez.png (0444)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fundo_bordas_baloes_01dez as F  # noqa: E402
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
def z(im, box, k):
    b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im); b = b.crop(box); return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")
linhas = []
for nome in sys.argv[1:]:
    V = [Image.open(F.R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA"), Image.open(F.base_de(nome)).convert("RGBA"), Image.open(F.saida_de(nome)).convert("RGBA")]
    mud = (np.array(V[1]) != np.array(V[2])).any(-1); lab, n = ndi.label(ndi.binary_dilation(mud, np.ones((5, 9), bool)))
    i = max(range(1, n + 1), key=lambda k: ((lab == k) & mud).sum()); ys, xs = np.where((lab == i) & mud)
    cx, cy = int((xs.min() + xs.max()) / 2), int((ys.min() + ys.max()) / 2); box = (cx - 22, cy - 9, cx + 23, cy + 10)
    sit = "reservado" if not F.no_manifesto(nome) else "aprovado"
    linhas.append((f"{nome} ({sit}; {int(mud.sum())} px) — 1×: JP | ANTES | DEPOIS", [z(im, (0, 0) + im.size, 1) for im in V]))
    linhas.append((f"{nome} — maior trecho (x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()}) 8×: JP | ANTES | DEPOIS", [z(im, box, 8) for im in V]))
W = max(sum(i.width + 12 for i in ims) for _, ims in linhas) + 12; H = sum(max(i.height for i in ims) + 30 for _, ims in linhas) + 8
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 4
for t, ims in linhas:
    d.text((8, y), t, fill=(0, 0, 0), font=FT); x = 8
    for i in ims:
        f.paste(i, (x, y + 22)); x += i.width + 12
    y += max(i.height for i in ims) + 30
s = F.IF / "folhas/FUNDO_BORDAS_D2_representativos_01dez.png"; assert not s.exists(); f.save(s); s.chmod(0o444); print(s, f.size)
