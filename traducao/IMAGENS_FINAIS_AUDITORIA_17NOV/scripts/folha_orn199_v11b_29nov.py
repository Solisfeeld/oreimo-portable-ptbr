#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 — 'A' do WARNING! × 'A' da V9 × 'A' da V10 × 'A' da v11b (12× e 24× com grade) + ícone completo 1× e 6×."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
C = IF / "candidatas/d2"
V = [("'A' do WARNING! (JP)", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png", 9),     # recorte: coluna inicial (borda + A + borda)
     ("'A' da V9", C / "ORN199_main_CUIDADO_v9_espaco_compartilhado_29nov.png", 24),
     ("'A' da V10", C / "ORN199_main_CUIDADO_v10_A_29nov.png", 24),
     ("'A' corrigido — v11b", C / "ORN199_main_CUIDADO_v11b_A_JP_29nov.png", 24)]
ims = [Image.open(p).convert("RGBA") for _, p, _ in V]
LARG = [7, 6, 6, 7]                                                         # JP e v11b: A de 5 colunas + bordas; V9/V10: 4 + bordas


def comp(im, e, box=None, bg=(235, 235, 235), grade=False):
    c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); o = b.convert("RGB")
    if grade:
        d = ImageDraw.Draw(o)
        for x in range(0, o.width + 1, e): d.line([(x, 0), (x, o.height)], fill=(120, 120, 120))
        for y in range(0, o.height + 1, e): d.line([(0, y), (o.width, y)], fill=(120, 120, 120))
    return o


W = 1700; can = Image.new("RGB", (W, 1500), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — 'A' com ápice pontiagudo: o 'A' do 'WARNING!' original nos próprios pixels (v11b) — 29/11", font=FB, fill="black")
d.text((10, 32), "Recortes: linhas 39–46, 'A' + 1 coluna de contorno de cada lado. 12× e 24× com grade.", font=F, fill="black")
y = 62; x = 10
for i, (rot, _, x0) in enumerate(V):
    box = (x0, 39, x0 + LARG[i], 47)
    d.text((x, y), rot, font=FB if i == 3 else F, fill="black")
    a = comp(ims[i], 12, box, grade=True); b = comp(ims[i], 24, box, grade=True)
    can.paste(a, (x, y + 26)); can.paste(b, (x, y + 26 + a.height + 10)); x += max(b.width, 200) + 40
y2 = y + 26 + 8 * 12 + 10 + 8 * 24 + 20
d.text((10, y2), "Ícone completo — 1× (claro e escuro) e 6×", font=F, fill="black")
full = [("WARNING! (JP)", ims[0]), ("V10", ims[2]), ("v11b — NOVA", ims[3])]
x = 10
for rot, im in full:
    d.text((x, y2 + 24), rot, font=FB if "NOVA" in rot else F, fill="black")
    can.paste(comp(im, 1), (x, y2 + 50)); can.paste(comp(im, 1, bg=(25, 25, 25)), (x, y2 + 104)); can.paste(comp(im, 6), (x + 76, y2 + 50)); x += 76 + 64 * 6 + 40
y3 = y2 + 50 + 48 * 6 + 14
nota = ["v11b: o 'A' é o glifo do 'WARNING!' original, pixel a pixel (linhas 40–45, 5 colunas: ápice de 1 px no centro, pernas diagonais, travessa na linha 44),",
        "exceto 1 px (25,40): no JP era antisserrilhado do 'W' vizinho; recebeu o espelho do lado direito do próprio 'A'. Contorno 39/46/47 sobre o 'A' = o da V10.",
        "Um ápice de 1 px exige largura ímpar: o 'A' de 4 colunas (V4/V9/V10) não pode ser pontiagudo e centrado. Para manter 1 px de contorno compartilhado com os dois D,",
        "o bloco D-O-! andou 1 px à direita, SEM alterar nenhuma letra (palavra 34 → 35 px, x 7–41). C, U, I, o 1º D e o contorno D/A = V10 pixel a pixel.",
        "Altura (linhas 40–45), linha de base 45, triângulo, moldura, vão e transparência inalterados. 256 cores; GIM sem quantização, ciclo 0."]
for k, t in enumerate(nota): d.text((10, y3 + k * 22), t, font=F, fill="black")
out = IF / "folhas/ORN199_CUIDADO_v11b_A_JP_29nov.png"; can.crop((0, 0, W, y3 + len(nota) * 22 + 10)).save(out); print(out)
