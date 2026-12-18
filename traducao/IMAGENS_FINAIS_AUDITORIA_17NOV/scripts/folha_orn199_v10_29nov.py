#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 — JP × V9 × v10 (ajuste local do 'A'). 1×, 6×, 12× (claro/escuro) + zoom 30× do 'A' com grade e pixels alterados marcados."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("JP D2 original", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
     ("V9 atual", IF / "candidatas/d2/ORN199_main_CUIDADO_v9_espaco_compartilhado_29nov.png"),
     ("v10 — NOVA (só o 'A')", IF / "candidatas/d2/ORN199_main_CUIDADO_v10_A_29nov.png")]
ims = [Image.open(p).convert("RGBA") for _, p in V]
dif = (np.array(ims[2]) != np.array(ims[1])).any(-1)


def comp(im, e, box=None, bg=(235, 235, 235)):
    c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); return b.convert("RGB")


CW = 48 * 12 + 30; W = 3 * CW + 20; can = Image.new("RGB", (W, 1400), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — 'CUIDADO!' v10: V9 com ajuste local do lado direito do 'A' (29/11)", font=FB, fill="black")
d.text((10, 32), "Perna direita do 'A' passa da coluna 27 (colada ao ápice) para a 28, espelhando a perna esquerda com os mesmos tons da letra; 9 px alterados, "
       "todos no 'A'; o resto = V9.", font=F, fill="black")
y0 = 64
for i, (rot, _) in enumerate(V):
    x = 10 + i * CW; d.text((x, y0), rot, font=FB if i == 2 else F, fill="black")
    can.paste(comp(ims[i], 1), (x, y0 + 28)); can.paste(comp(ims[i], 1, bg=(25, 25, 25)), (x, y0 + 84)); can.paste(comp(ims[i], 6), (x + 76, y0 + 28))
y1 = y0 + 28 + 48 * 6 + 16; d.text((10, y1), "12× — área do texto (linhas 37–47), fundo claro e escuro", font=F, fill="black")
for k, bg in enumerate(((235, 235, 235), (25, 25, 25))):
    for i in range(3):
        can.paste(comp(ims[i], 12, (0, 37, 48, 48), bg), (10 + i * CW, y1 + 26 + k * (11 * 12 + 10)))
y2 = y1 + 26 + 2 * (11 * 12 + 10) + 10
d.text((10, y2), "Zoom 30× do 'A' (colunas 23–30, linhas 39–46) com grade; magenta = pixels alterados na v10", font=F, fill="black")
E = 30
for i in (1, 2):
    z = comp(ims[i], E, (23, 39, 31, 47)); dz = ImageDraw.Draw(z)
    for gx in range(0, z.width + 1, E): dz.line([(gx, 0), (gx, z.height)], fill=(120, 120, 120))
    for gy in range(0, z.height + 1, E): dz.line([(0, gy), (z.width, gy)], fill=(120, 120, 120))
    if i == 2:
        for yy, xx in zip(*np.where(dif)):
            X, Y = (xx - 23) * E, (yy - 39) * E; dz.rectangle([X + 2, Y + 2, X + E - 3, Y + E - 3], outline=(255, 0, 200), width=3)
    for k in range(8): dz.text((k * E + 8, 2), str(23 + k), font=F, fill=(255, 255, 255))
    x = 10 + (i - 1) * (8 * E + 40); d.text((x, y2 + 26), V[i][0], font=F, fill="black"); can.paste(z, (x, y2 + 50))
nota = ["Pixels alterados (coluna, linha): (28,41) ombro direito = antisserrilhado do esquerdo; (27,42) e (27,43) viram contraforma como a coluna 26;",
        "(28,42), (28,43) perna direita = perna esquerda; (27,44)/(28,44) travessa espelhada; (27,45)/(28,45) pé direito = pé esquerdo.",
        "Restante da palavra intacto: 0 px diferentes da V9 fora dessas 9 posições (outras letras, colunas de contorno compartilhadas 24 e 29, contorno, altura, base, largura).",
        "Triângulo, moldura, vão e transparência = JP. Sem cores novas; GIM sem quantização, ciclo 0."]
for k, t in enumerate(nota): d.text((10 + 2 * (8 * E + 40), y2 + 60 + k * 24), t, font=F, fill="black")
out = IF / "folhas/ORN199_CUIDADO_v10_A_29nov.png"; can.crop((0, 0, W, y2 + 50 + 8 * E + 16)).save(out); print(out)
