#!/usr/bin/env python3
"""Folha (01/12): faixa branca — balões representativos do D2: JP × ANTES × DEPOIS em 1× e recorte 6× da borda de baixo do texto (ANTES | DEPOIS),
sem marcações, sobre cinza neutro (96). Só lê arquivos existentes.
Uso: build/venv/bin/python folha_faixa_branca_representativos_01dez.py NOME [...] → IF/folhas/FAIXA_BRANCA_D2_representativos_01dez.png (0444)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import faixa_branca_baloes_01dez as K  # noqa: E402

F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); CINZA = (96, 96, 96, 255)


def sobre(im, k=1, caixa=None):
    b = Image.new("RGBA", im.size, CINZA); b.alpha_composite(im)
    if caixa:
        b = b.crop(caixa)
    return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")


linhas = []
for nome in sys.argv[1:]:
    jp = Image.open(K.R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA")
    a = Image.open(K.base_de(nome)).convert("RGBA"); d = Image.open(K.saida_de(nome)).convert("RGBA")
    ys, xs = np.where((np.array(a) != np.array(d)).any(-1)); yb = int(ys.max()); x0 = int(xs.min())
    cx = (x0 - 2, yb - 16, x0 + 86, yb + 6)
    situ = "reservado (candidata)" if not K.no_manifesto(nome) else "aprovado (correção = candidata)"
    linhas.append((f"{nome} — {situ} — JP | ANTES | DEPOIS (1×)", [sobre(jp), sobre(a), sobre(d)]))
    linhas.append((f"{nome} — borda de baixo do texto, 6×: ANTES | DEPOIS", [sobre(a, 6, cx), sobre(d, 6, cx)]))
W = max(sum(i.width + 12 for i in ims) for _, ims in linhas) + 12; H = sum(max(i.height for i in ims) + 30 for _, ims in linhas) + 10
f = Image.new("RGB", (W, H), (255, 255, 255)); dr = ImageDraw.Draw(f); y = 6
for t, ims in linhas:
    dr.text((8, y), t, fill=(0, 0, 0), font=F); x = 8
    for i in ims:
        f.paste(i, (x, y + 22)); x += i.width + 12
    y += max(i.height for i in ims) + 30
s = K.IF / "folhas/FAIXA_BRANCA_D2_representativos_01dez.png"; assert not s.exists(), s; f.save(s); s.chmod(0o444); print(s, f.size)
