#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 — JP × V2 × V4 (base escolhida) × v7 (letras e espaçamento da V4 + contorno no nível do JP).
1×, 6× e 12× (área do texto) em fundo claro e escuro; marcação das colunas livres entre letras; medidas de contorno e espaçamento."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("JP D2 original", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
     ("V2", IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"),
     ("V4 (base escolhida)", IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"),
     ("v7 — NOVA", IF / "candidatas/d2/ORN199_main_CUIDADO_v7_contorno_29nov.png")]
ims = [Image.open(p).convert("RGBA") for _, p in V]


def arr(im):
    A = np.array(im).astype(float); return A, 0.299 * A[..., 0] + 0.587 * A[..., 1] + 0.114 * A[..., 2]


def livres(im):            # colunas sem traço nem meio-tom (L ≥ 120) nas linhas 40–45, entre a 1ª e a última letra
    A, L = arr(im); esc = ((A[40:46, :48, 3] >= 200) & (L[40:46, :48] < 120)).any(0); c = np.where(esc)[0]
    return [x for x in range(c.min(), c.max()) if not esc[x]]


def comp(im, e, box=None, bg=(235, 235, 235), marca=None):
    c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); o = b.convert("RGB")
    if marca:
        d = ImageDraw.Draw(o)
        for x in marca:
            d.rectangle([x * e + 2, o.height - 5, x * e + e - 3, o.height - 1], fill=(255, 0, 200))
    return o


def med(im):
    A, L = arr(im); tr = (A[40:46, 2:46, 3] >= 200) & (L[40:46, 2:46] < 85)
    cont = [int(A[47, 0:48, 3].sum() / 255), int(A[39, 0:48, 3].sum() / 255), int((A[39:48, [0, 1, 46, 47], 3]).sum() / 255)]
    return (f"luminância do traço {L[40:46, 2:46][tr].mean():.0f} · contorno (soma de opacidade): linha 47 = {cont[0]}, linha 39 = {cont[1]}, "
            f"laterais = {cont[2]} · colunas verdes livres entre letras: {len(livres(im))}")


CW = 48 * 12 + 30; W = 4 * CW + 20; can = Image.new("RGB", (W, 1500), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — 'CUIDADO!': v7 = letras e espaçamento da V4 + contorno verde mais fino, no nível do JP (29/11)", font=FB, fill="black")
d.text((10, 32), "Glifos e espaçamento da V4 pixel a pixel; contorno = o da V4 (mesmas cores e transições) com a opacidade das faixas externas reduzida "
       "até a do contorno do JP (linha 47 ×0,70; linha 46 ×0,88; colunas 1–2 ×0,53). Fora do texto = JP.", font=F, fill="black")
y0 = 64
for i, (rot, _) in enumerate(V):
    x = 10 + i * CW; d.text((x, y0), rot, font=FB if i == 3 else F, fill="black")
    can.paste(comp(ims[i], 1), (x, y0 + 28)); can.paste(comp(ims[i], 6), (x + 76, y0 + 28))
    can.paste(comp(ims[i], 1, bg=(25, 25, 25)), (x, y0 + 28 + 56))
y1 = y0 + 28 + 48 * 6 + 16
d.text((10, y1), "12× — área do texto (linhas 37–47), fundo claro e escuro. Magenta = colunas verdes livres entre letras (sem traço nem meio-tom).", font=F, fill="black")
for k, bg in enumerate(((235, 235, 235), (25, 25, 25))):
    for i in range(4):
        can.paste(comp(ims[i], 12, (0, 37, 48, 48), bg, livres(ims[i])), (10 + i * CW, y1 + 26 + k * (11 * 12 + 10)))
y2 = y1 + 26 + 2 * (11 * 12 + 10) + 8
for i, (rot, _) in enumerate(V):
    d.text((10, y2 + i * 22), f"{rot}: {med(ims[i])}", font=F, fill="black")
d.text((10, y2 + 4 * 22 + 6), "Espaçamento: só há 2 px livres até o limite do lettering original; +1 px em só 2 dos 7 pares quebra o ritmo (teste v6b abaixo: 'CU I DA DO!') → mantido o da V4. "
       "v7: 95 px de traço = V4; 254 cores; triângulo, moldura, vão e transparência = JP.", font=F, fill="black")
y3 = y2 + 5 * 22 + 16; d.text((10, y3), "Teste de espaçamento NÃO adotado — v6b (+1 px em U–I e A–D), 1× e 12×:", font=F, fill=(120, 120, 120))
tv = Image.open(IF / "candidatas/d2/ORN199_main_CUIDADO_v6b_espaco_contorno_29nov.png").convert("RGBA")
can.paste(comp(tv, 1), (10, y3 + 26)); can.paste(comp(tv, 12, (0, 37, 48, 48), (235, 235, 235), livres(tv)), (90, y3 + 26))
out = IF / "folhas/ORN199_CUIDADO_v7_contorno_29nov.png"; can.crop((0, 0, W, y3 + 26 + 11 * 12 + 12)).save(out); print(out)
for i, (rot, _) in enumerate(V): print(rot, livres(ims[i]))
