#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 — JP × V2 × V4 (REJEITADA) × v5 (V2 + preto definido + contorno compacto). 1×, 6× e 12× (área do texto) + medidas."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("JP D2 original", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
     ("V2", IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"),
     ("V4 — REJEITADA", IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"),
     ("v5 — NOVA (V2 + preto + contorno compacto)", IF / "candidatas/d2/ORN199_main_CUIDADO_v5_contorno_29nov.png")]
ims = [Image.open(p).convert("RGBA") for _, p in V]


def comp(im, e, box=None, bg=(150, 150, 150)):
    c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); return b.convert("RGB")


def med(im):
    A = np.array(im).astype(float); L = 0.299 * A[..., 0] + 0.587 * A[..., 1] + 0.114 * A[..., 2]; op = A[..., 3] >= 200
    tr = op[40:46, 2:46] & (L[40:46, 2:46] < 85)
    borda = int((op[39] | op[46] | op[47])[0:48].sum()) + int(op[39:48, [0, 1, 2, 45, 46, 47]].sum())
    return (f"px de traço {int(tr.sum())} · luminância média do traço {L[40:46, 2:46][tr].mean():.0f} (menor = mais preto) · "
            f"px opacos no contorno externo (linhas 39/46/47 + margens) {borda}")


CW = 48 * 12 + 30; W = 4 * CW + 20; can = Image.new("RGB", (W, 1400), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — 'CUIDADO!': v5 = V2 com preto mais definido e contorno verde compacto (29/11)", font=FB, fill="black")
d.text((10, 32), "Forma dos glifos da V2 intacta (os mesmos pixels de traço); só os tons do traço escurecem e o contorno verde segue as letras como no JP. Fora do texto = JP.", font=F, fill="black")
y0 = 64
for i, (rot, _) in enumerate(V):
    x = 10 + i * CW; d.text((x, y0), rot, font=FB if i == 3 else F, fill=(200, 0, 0) if i == 2 else "black")
    can.paste(comp(ims[i], 1), (x, y0 + 28)); can.paste(comp(ims[i], 6), (x + 76, y0 + 28))
y1 = y0 + 28 + 48 * 6 + 16; d.text((10, y1), "12× — área do texto (linhas 37–47, colunas 0–47), fundo cinza e escuro", font=F, fill="black")
for k, bg in enumerate(((150, 150, 150), (25, 25, 25))):
    for i in range(4):
        can.paste(comp(ims[i], 12, (0, 37, 48, 48), bg), (10 + i * CW, y1 + 26 + k * (11 * 12 + 10)))
y2 = y1 + 26 + 2 * (11 * 12 + 10) + 8
for i, (rot, _) in enumerate(V):
    d.text((10, y2 + i * 22), f"{rot}: {med(ims[i])}", font=F, fill="black")
out = IF / "folhas/ORN199_CUIDADO_v5_contorno_29nov.png"; can.crop((0, 0, W, y2 + 4 * 22 + 12)).save(out); print(out)
