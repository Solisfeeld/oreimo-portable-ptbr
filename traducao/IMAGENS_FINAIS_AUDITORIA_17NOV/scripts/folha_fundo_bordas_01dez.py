#!/usr/bin/env python3
"""Folha (01/12): fio branco no miolo — JP × ANTES × DEPOIS de um balão do D2 em 1× e, para cada trecho alterado (agrupamento dos pixels
corrigidos), 6×, 12× e 24×, sem marcações, sobre cinza neutro (96). Só lê arquivos existentes.
Uso: build/venv/bin/python folha_fundo_bordas_01dez.py NOME → IF/folhas/<NOME>_fundo_bordas_01dez.png (0444)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fundo_bordas_baloes_01dez as F  # noqa: E402

nome = sys.argv[1]
V = [("JP", Image.open(F.R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA")),
     ("ANTES", Image.open(F.base_de(nome)).convert("RGBA")), ("DEPOIS", Image.open(F.saida_de(nome)).convert("RGBA"))]
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
mud = (np.array(V[1][1]) != np.array(V[2][1])).any(-1)
lab, n = ndi.label(ndi.binary_dilation(mud, np.ones((5, 9), bool)))
trechos = []
for i in range(1, n + 1):
    ys, xs = np.where((lab == i) & mud); cx, cy = int((xs.min() + xs.max()) / 2), int((ys.min() + ys.max()) / 2)
    trechos.append((f"x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()}", cx, cy))
trechos.sort(key=lambda t: (t[2], t[1]))


def z(im, box, k):
    b = Image.new("RGBA", im.size, (96, 96, 96, 255)); b.alpha_composite(im); b = b.crop(box)
    return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")


linhas = [("1× (nativo): JP | ANTES | DEPOIS", [z(im, (0, 0) + im.size, 1) for _, im in V])]
for t, cx, cy in trechos:
    for k, (w, h) in ((6, (20, 10)), (12, (10, 6)), (24, (5, 4))):
        box = (cx - w, cy - h, cx + w + 1, cy + h + 1)
        linhas.append((f"trecho {t} — {k}×: JP | ANTES | DEPOIS", [z(im, box, k) for _, im in V]))
W = max(sum(i.width + 12 for i in ims) for _, ims in linhas) + 12; H = sum(max(i.height for i in ims) + 30 for _, ims in linhas) + 8
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 4
for t, ims in linhas:
    d.text((8, y), t, fill=(0, 0, 0), font=FT); x = 8
    for i in ims:
        f.paste(i, (x, y + 22)); x += i.width + 12
    y += max(i.height for i in ims) + 30
s = F.IF / f"folhas/{nome}_fundo_bordas_01dez.png"; assert not s.exists(), s; f.save(s); s.chmod(0o444); print(s, f.size, len(trechos), "trechos")
