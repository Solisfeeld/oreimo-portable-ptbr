#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 — WARNING! × V12 × v13 (centralizada). 1×, 6× e 12×, com o eixo do triângulo (vermelho), o eixo/centróide do
lettering (azul) e as margens laterais do contorno em relação à base opaca do triângulo."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas/d2"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("WARNING! (JP)", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
     ("V12", C / "ORN199_main_CUIDADO_v12_A_pe_29nov.png"),
     ("v13 — centralizada (−1 px)", C / "ORN199_main_CUIDADO_v13_centralizada_29nov.png")]
ims = [Image.open(p).convert("RGBA") for _, p in V]
EIXO_TRI = 24.0; BASE = (4, 44)                                             # eixo do triângulo (coluna 24,0); base opaca do triângulo x4–44


def med(im):
    A = np.array(im).astype(float)[:, :48]; L = 0.299 * A[..., 0] + 0.587 * A[..., 1] + 0.114 * A[..., 2]
    gl = (A[40:46, :, 3] >= 200) & (L[40:46] < 85); ct = A[39:48, :, 3] >= 128
    cg = np.where(gl.any(0))[0]; cc = np.where(ct.any(0))[0]
    dk = np.clip(190 - L[39:48], 0, None) * A[39:48, :, 3] / 255; cen = (dk.sum(0) * np.arange(48)).sum() / dk.sum()
    return dict(g=(int(cg.min()), int(cg.max())), c=(int(cc.min()), int(cc.max())), cen=float(cen))


def comp(im, e, box=None, bg=(235, 235, 235), linhas=True):
    c = im.crop(box) if box else im; x0 = box[0] if box else 0
    c = c.resize((c.width * e, c.height * e), Image.NEAREST); b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); o = b.convert("RGB")
    if linhas and e >= 6:
        d = ImageDraw.Draw(o); m = med(im)
        X = lambda v: int((v + 0.5 - x0) * e)
        d.line([(X(EIXO_TRI), 0), (X(EIXO_TRI), o.height)], fill=(230, 0, 0), width=2)
        d.line([(X(m["cen"]), 0), (X(m["cen"]), o.height)], fill=(0, 90, 255), width=2)
    return o


W = 3 * (48 * 12 + 30) + 20; can = Image.new("RGB", (W, 1300), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — centralização final do 'CUIDADO!' (v13 = V12 deslocada 1 px à esquerda, bloco único) — 29/11", font=FB, fill="black")
d.text((10, 32), "Vermelho = eixo do triângulo (coluna 24,0). Azul = centróide do preto do lettering. Nenhum glifo, contorno, cor, altura ou linha de base alterado; "
       "sem interpolação; sem deslocamento vertical.", font=F, fill="black")
CW = 48 * 12 + 30; y0 = 64
for i, (rot, _) in enumerate(V):
    x = 10 + i * CW; d.text((x, y0), rot, font=FB if i == 2 else F, fill="black")
    can.paste(comp(ims[i], 1), (x, y0 + 28)); can.paste(comp(ims[i], 1, bg=(25, 25, 25)), (x, y0 + 84)); can.paste(comp(ims[i], 6, box=(0, 0, 48, 48)), (x + 76, y0 + 28))
y1 = y0 + 28 + 48 * 6 + 16; d.text((10, y1), "12× — área do texto e base do triângulo (linhas 34–47, colunas 0–47), fundo claro e escuro", font=F, fill="black")
for k, bg in enumerate(((235, 235, 235), (25, 25, 25))):
    for i in range(3):
        can.paste(comp(ims[i], 12, (0, 34, 48, 48), bg), (10 + i * CW, y1 + 26 + k * (14 * 12 + 10)))
y2 = y1 + 26 + 2 * (14 * 12 + 10) + 10
for i, (rot, _) in enumerate(V):
    m = med(ims[i])
    t = (f"{rot}: letras x {m['g'][0]}–{m['g'][1]} (eixo {sum(m['g']) / 2:.1f}) · contorno opaco x {m['c'][0]}–{m['c'][1]} (eixo {sum(m['c']) / 2:.1f}) · "
         f"margens do contorno até a base opaca do triângulo (x {BASE[0]}–{BASE[1]}): esq. {m['c'][0] - BASE[0]} px, dir. {BASE[1] - m['c'][1]} px · "
         f"centróide do preto {m['cen']:.2f} (eixo do triângulo 24,0; diferença {m['cen'] - EIXO_TRI:+.2f})")
    d.text((10, y2 + i * 24), t, font=F, fill="black")
d.text((10, y2 + 3 * 24 + 6), "Largura ímpar (35 px de letras): não há centro exato; das duas posições da grade, −1 px deixa o centróide em 23,62 (≈ WARNING! 23,54) "
       "contra 24,62 na V12 → posição visualmente mais equilibrada.", font=F, fill="black")
out = IF / "folhas/ORN199_CUIDADO_v13_centralizada_29nov.png"; can.crop((0, 0, W, y2 + 4 * 24 + 16)).save(out); print(out)
for i in range(3): print(V[i][0], med(ims[i]))
