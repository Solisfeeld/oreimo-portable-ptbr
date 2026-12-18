#!/usr/bin/env python3
"""Folhas (01/12) do anel contínuo de um balão do D2: JP × ANTES (contorno 30/11) × DEPOIS (v2, anel contínuo), sem marcações.
Visão 1×/2× e recortes dos dois lados (onde o texto sai do balão) em 12× e 24×, sobre cinza neutro (96).
Uso: build/venv/bin/python folha_anel_continuo_01dez.py NOME  → IF/folhas/<NOME>_anel_continuo_{12x,24x}_01dez.png (0444)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditar_anel_escurecido_01dez as Q  # noqa: E402
import anel_continuo_baloes_01dez as K  # noqa: E402

IF = Q.IF; nome = sys.argv[1]
V = [("JP", Image.open(Q.jp_de("2", nome)).convert("RGBA")), ("ANTES (30/11)", Image.open(K.base_de(nome)).convert("RGBA")),
     ("DEPOIS (v2)", Image.open(K.OUT / f"{nome}_v2.png").convert("RGBA"))]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16); CINZA = (96, 96, 96, 255)
a0 = np.array(V[1][1]).astype(int); a2 = np.array(V[2][1]).astype(int)
ys, xs = np.where((a0 != a2).any(-1)); meio = (xs.min() + xs.max()) // 2
lados = []
for sel in (xs <= meio, xs > meio):
    cx, cy = int(np.median(xs[sel])), int(np.median(ys[sel])); lados.append((cx - 9, cy - 18, cx + 9, cy + 18))


def sobre(im, k, caixa=None):
    b = Image.new("RGBA", im.size, CINZA); b.alpha_composite(im)
    if caixa:
        b = b.crop(caixa)
    return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")


def folha(k, saida, visao):
    blocos = []
    if visao:
        for t, im in V:
            blocos.append([(f"{t} — 1×", sobre(im, 1))])
        al = np.array(V[2][1])[..., 3] > 0; yy, xx = np.where(al); cx = (max(xx.min() - 4, 0), max(yy.min() - 4, 0), xx.max() + 5, yy.max() + 5)
        for t, im in V:
            blocos.append([(f"{t} — 2×", sobre(im, 2, cx))])
    for i, c in enumerate(lados):
        blocos.append([(f"{'esq.' if i == 0 else 'dir.'} {t.split(' ')[0]} {k}×", sobre(im, k, c)) for t, im in V])
    W = max(sum(b.width + 16 for _, b in linha) for linha in blocos) + 10; H = sum(max(b.height for _, b in linha) + 34 for linha in blocos) + 10
    f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 6
    for linha in blocos:
        x = 8
        for t, b in linha:
            d.text((x, y), t, fill=(0, 0, 0), font=F); f.paste(b, (x, y + 24)); x += b.width + 16
        y += max(b.height for _, b in linha) + 34
    assert not saida.exists(), saida; f.save(saida); saida.chmod(0o444); print(saida, f.size)


folha(12, IF / f"folhas/{nome}_anel_continuo_12x_01dez.png", True)
folha(24, IF / f"folhas/{nome}_anel_continuo_24x_01dez.png", False)
