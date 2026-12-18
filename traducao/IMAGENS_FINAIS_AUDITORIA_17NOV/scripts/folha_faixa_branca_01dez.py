#!/usr/bin/env python3
"""Folha (01/12): faixa branca sob o texto — JP × ANTES × DEPOIS (v2) em 1×, 6×, 12× e 24×, sem marcações, sobre cinza neutro (96).
Recortes: borda de baixo do texto (6×: largura do texto; 12× e 24×: trecho entre palavras). Só lê arquivos existentes.
Uso: build/venv/bin/python folha_faixa_branca_01dez.py NOME → IF/folhas/<NOME>_faixa_branca_01dez.png (0444)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import faixa_branca_baloes_01dez as K  # noqa: E402

IF = K.IF; nome = sys.argv[1]
V = [("JP", Image.open(K.R / f"build/imagens/disco2/jp/image_tukkomi__{nome}.gim.png").convert("RGBA")),
     ("ANTES", Image.open(K.base_de(nome)).convert("RGBA")), ("DEPOIS (v2)", Image.open(K.OUT / f"{nome}_v2.png").convert("RGBA"))]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16); CINZA = (96, 96, 96, 255)
a0 = np.array(V[1][1]).astype(int); a2 = np.array(V[2][1]).astype(int); ys, xs = np.where((a0 != a2).any(-1))
yb = ys.max(); cx = int(np.median(xs))
C6 = (xs.min() - 4, ys.min() - 2, xs.max() + 5, yb + 6); C12 = (cx - 22, yb - 14, cx + 22, yb + 6); C24 = (cx - 11, yb - 9, cx + 11, yb + 5)


def sobre(im, k, caixa=None):
    b = Image.new("RGBA", im.size, CINZA); b.alpha_composite(im)
    if caixa:
        b = b.crop(caixa)
    return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")


blocos = [[(f"{t} 1×", sobre(im, 1))] for t, im in V]
blocos += [[(f"{t} 6×", sobre(im, 6, C6))] for t, im in V]
blocos += [[(f"{t} 12×", sobre(im, 12, C12)) for t, im in V]]
blocos += [[(f"{t} 24×", sobre(im, 24, C24)) for t, im in V]]
W = max(sum(b.width + 16 for _, b in l) for l in blocos) + 10; H = sum(max(b.height for _, b in l) + 34 for l in blocos) + 10
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 6
for l in blocos:
    x = 8
    for t, b in l:
        d.text((x, y), t, fill=(0, 0, 0), font=F); f.paste(b, (x, y + 24)); x += b.width + 16
    y += max(b.height for _, b in l) + 34
s = IF / f"folhas/{nome}_faixa_branca_01dez.png"; assert not s.exists(), s; f.save(s); s.chmod(0o444); print(s, f.size)
