#!/usr/bin/env python3
"""Folha (01/12): JP × EN × PT (candidata mais recente) de um balão do D2, em 1× (nativo) e 3× (recorte do balão), sem marcações,
sobre cinza neutro (96). Só lê arquivos existentes.
Uso: build/venv/bin/python folha_balao_atual_01dez.py NOME PNG_PT [1,3,6] → IF/folhas/<NOME>_JP_EN_PT_atual_01dez.png (padrão 1,3) ou
<NOME>_JP_EN_PT_1x_3x_6x_01dez.png (6× e acima = recorte da área do texto) (0444)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; TR = R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/png/d2"
nome, pt = sys.argv[1], Path(sys.argv[2]); ESC = [int(k) for k in (sys.argv[3] if len(sys.argv) > 3 else "1,3").split(",")]
V = [("JP", Image.open(TR / f"jp/image_tukkomi__{nome}.gim.png").convert("RGBA")), ("EN", Image.open(TR / f"en/image_tukkomi__{nome}.gim.png").convert("RGBA")),
     (f"PT ({pt.name})", Image.open(pt).convert("RGBA"))]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); CINZA = (96, 96, 96, 255)
al = np.zeros(V[0][1].size[::-1], bool)
for _, im in V:
    al |= np.array(im)[..., 3] > 0
ys, xs = np.where(al); cx = (max(xs.min() - 4, 0), max(ys.min() - 4, 0), xs.max() + 5, ys.max() + 5)


def sobre(im, k=1, caixa=None):
    b = Image.new("RGBA", im.size, CINZA); b.alpha_composite(im)
    if caixa:
        b = b.crop(caixa)
    return b.resize((b.width * k, b.height * k), Image.NEAREST).convert("RGB")


tinta = np.zeros_like(al)
for _, im in V:
    m = np.array(im); tinta |= (m[..., 3] >= 240) & (m[..., :3].max(-1) < 60)
ty, tx = np.where(tinta); ct = (max(tx.min() - 8, 0), max(ty.min() - 8, 0), tx.max() + 9, ty.max() + 9)      # área do texto (6× e acima)
blocos = []
for k in ESC:
    blocos += [(f"{t} — 1× (nativo)", sobre(im)) if k == 1 else (f"{t} — {k}×" + (" (área do texto)" if k >= 6 else ""), sobre(im, k, cx if k < 6 else ct)) for t, im in V]
W = max(b.width for _, b in blocos) + 16; H = sum(b.height + 28 for _, b in blocos) + 8
f = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(f); y = 4
for t, b in blocos:
    d.text((8, y), t, fill=(0, 0, 0), font=F); f.paste(b, (8, y + 20)); y += b.height + 28
SUF = f"_{sys.argv[4]}" if len(sys.argv) > 4 else ""                                                   # sufixo opcional (versão)
s = IF / f"folhas/{nome}_JP_EN_PT_atual_01dez{SUF}.png" if ESC == [1, 3] else IF / f"folhas/{nome}_JP_EN_PT_{"_".join(f"{k}x" for k in ESC)}_01dez{SUF}.png"; assert not s.exists(), s; f.save(s); s.chmod(0o444); print(s, f.size)
