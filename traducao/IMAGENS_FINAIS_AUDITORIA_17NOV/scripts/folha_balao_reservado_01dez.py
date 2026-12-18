#!/usr/bin/env python3
"""Folha de apresentação (01/12) de um balão reservado do D2: JP × EN × PT v1 (29/11) × PT com contorno corrigido (30/11),
em 1× e 2× sobre fundo cinza, mais zoom 8× da região dos pixels corrigidos (mapa_*.npy). Só lê arquivos existentes; não gera candidata.
Uso: build/venv/bin/python folha_balao_reservado_01dez.py CKUR_0016TA [saída.png]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; TR = R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/png/d2"
nome = sys.argv[1]; saida = Path(sys.argv[2]) if len(sys.argv) > 2 else IF / f"folhas/{nome}_JP_EN_PT_01dez.png"
corr = IF / f"candidatas/contorno_baloes_30nov/d2/{nome}.png"
V = [("JP (original)", TR / f"jp/image_tukkomi__{nome}.gim.png"), ("EN (original)", TR / f"en/image_tukkomi__{nome}.gim.png"),
     ("PT v1 (29/11)", IF / f"candidatas/d2/baloes_reservados_29nov/final/{nome}_v1.png")]
if corr.exists():
    V.append(("PT contorno corrigido (30/11) — candidata", corr))
ims = [(t, Image.open(p).convert("RGBA")) for t, p in V]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
FUNDO = (96, 96, 96, 255)

def sobre(im, k):
    b = Image.new("RGBA", im.size, FUNDO); b.alpha_composite(im)
    return b.resize((im.width * k, im.height * k), Image.NEAREST)

# caixa de tinta comum (união do alfa de todas) para recortar o 2×
a = np.zeros(ims[0][1].size[::-1], bool)
for _, im in ims: a |= np.array(im)[..., 3] > 0
ys, xs = np.where(a); x0, x1, y0, y1 = max(xs.min() - 6, 0), xs.max() + 7, max(ys.min() - 6, 0), ys.max() + 7
blocos = []
for t, im in ims:
    blocos.append((f"{t} — 1×", sobre(im, 1)))
for t, im in ims:
    blocos.append((f"{t} — 2× (recorte)", sobre(im.crop((x0, y0, x1, y1)), 2)))
mapa = IF / f"candidatas/contorno_baloes_30nov/d2/mapa_{nome}.npy"
if corr.exists() and mapa.exists():
    m = np.load(mapa); my, mx = np.where(m)
    if len(mx):
        cx0, cx1, cy0, cy1 = max(mx.min() - 14, 0), mx.max() + 15, max(my.min() - 10, 0), my.max() + 11
        for t, im in (ims[2], ims[3]):
            z = sobre(im.crop((cx0, cy0, cx1, cy1)), 8)
            if t.startswith("PT contorno"):
                d = ImageDraw.Draw(z)
                for y, x in zip(my, mx):
                    d.rectangle(((x - cx0) * 8, (y - cy0) * 8, (x - cx0) * 8 + 7, (y - cy0) * 8 + 7), outline=(255, 0, 255, 255))
            blocos.append((f"{t.split(' — ')[0]} — 8× região corrigida ({len(mx)} px marcados em magenta)", z))
W = max(b.width for _, b in blocos) + 20; H = sum(b.height + 30 for _, b in blocos) + 10
folha = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(folha); y = 5
for t, b in blocos:
    d.text((10, y), t, fill=(0, 0, 0), font=F); folha.paste(b.convert("RGB"), (10, y + 22)); y += b.height + 30
folha.save(saida); saida.chmod(0o444); print(saida, folha.size)
