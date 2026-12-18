#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 — 'A' do WARNING! × 'A' da v11b × 'A' da v12 (12× e 24× com grade; pixels alterados em magenta) + ícone 1× e 6×."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas/d2"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("'A' do WARNING! (JP) + haste do 'R'", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png", 9),
     ("'A' da v11b + haste do 'D'", C / "ORN199_main_CUIDADO_v11b_A_JP_29nov.png", 24),
     ("'A' da v12 — NOVA + haste do 'D'", C / "ORN199_main_CUIDADO_v12_A_pe_29nov.png", 24)]
ims = [Image.open(p).convert("RGBA") for _, p, _ in V]
dif = (np.array(ims[2]) != np.array(ims[1])).any(-1)
ref = {(15, 44), (15, 45)}                                                    # os 2 px no JP


def zoom(im, e, x0, marca=()):
    c = im.crop((x0, 39, x0 + 8, 47)).resize((8 * e, 8 * e), Image.NEAREST); b = Image.new("RGBA", c.size, (235, 235, 235, 255)); b.alpha_composite(c)
    o = b.convert("RGB"); d = ImageDraw.Draw(o)
    for x in range(0, o.width + 1, e): d.line([(x, 0), (x, o.height)], fill=(120, 120, 120))
    for y in range(0, o.height + 1, e): d.line([(0, y), (o.width, y)], fill=(120, 120, 120))
    for (x, y) in marca:
        X, Y = (x - x0) * e, (y - 39) * e; d.rectangle([X + 2, Y + 2, X + e - 3, Y + e - 3], outline=(255, 0, 200), width=3 if e >= 20 else 2)
    if e >= 20:
        for k in range(8): d.text((k * e + 4, 2), str(x0 + k), font=F, fill=(255, 255, 255))
    return o


def comp(im, e, bg=(235, 235, 235)):
    c = im.resize((im.width * e, im.height * e), Image.NEAREST); b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); return b.convert("RGB")


W = 1500; can = Image.new("RGB", (W, 1400), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — 'A': os 2 pixels verticais do pé direito do 'A' do WARNING! incorporados (v12) — 29/11", font=FB, fill="black")
d.text((10, 32), "Recorte de 8 colunas (linhas 39–46): 'A' + a haste da letra vizinha à direita. Magenta: no JP = os 2 px de referência; na v12 = os 2 px alterados.", font=F, fill="black")
y = 62; x = 10
for i, (rot, _, x0) in enumerate(V):
    mk = ref if i == 0 else (set((int(xx), int(yy)) for yy, xx in zip(*np.where(dif))) if i == 2 else ())
    d.text((x, y), rot, font=FB if i == 2 else F, fill="black")
    a = zoom(ims[i], 12, x0, mk); b = zoom(ims[i], 24, x0, mk)
    can.paste(a, (x, y + 26)); can.paste(b, (x, y + 26 + a.height + 10)); x += max(b.width, int(d.textlength(rot, font=FB)) + 20) + 30
y2 = y + 26 + 8 * 12 + 10 + 8 * 24 + 20
d.text((10, y2), "Ícone completo — 1× (claro e escuro) e 6×", font=F, fill="black")
x = 10
for rot, im in (("WARNING! (JP)", ims[0]), ("v11b", ims[1]), ("v12 — NOVA", ims[2])):
    d.text((x, y2 + 24), rot, font=FB if "NOVA" in rot else F, fill="black")
    can.paste(comp(im, 1), (x, y2 + 50)); can.paste(comp(im, 1, (25, 25, 25)), (x, y2 + 104)); can.paste(comp(im, 6), (x + 76, y2 + 50)); x += 76 + 64 * 6 + 30
y3 = y2 + 50 + 48 * 6 + 14
nota = ["Pixels alterados (coluna, linha): (30,44) e (30,45) — cópia exata dos pixels do JP (15,44) verde-escuro e (15,45) núcleo: o pé direito do 'A' passa a encostar",
        "na haste do 'D' nessas 2 linhas, como o 'A' encosta no 'R' no original. Nas linhas 40–43 a coluna 30 continua o contorno compartilhado de 1 px.",
        "Nenhum outro pixel mudou (0 px ≠ v11b fora desses 2): ápice, altura, base, posição, espaçamento, contorno, D e demais letras intactos. Sem cores novas;",
        "GIM sem quantização, ciclo 0. Triângulo, moldura, vão e transparência = JP."]
for k, t in enumerate(nota): d.text((10, y3 + k * 22), t, font=F, fill="black")
out = IF / "folhas/ORN199_CUIDADO_v12_A_pe_29nov.png"; can.crop((0, 0, W, y3 + len(nota) * 22 + 10)).save(out); print(out)
