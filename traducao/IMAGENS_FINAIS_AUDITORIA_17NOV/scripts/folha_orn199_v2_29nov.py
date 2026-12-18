#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 'CUIDADO!' — JP D2 · D1 PT aprovado (referência de lettering) · reuso direto (REJEITADO) · v2 (base JP D2).
1×, 6× e focal 12× (linhas 28–47, colunas 0–47: borda/moldura inferior + vão + texto) em fundo cinza e escuro, com medidas."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("1 · D2 JP original", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
     ("2 · D1 PT aprovado (referência)", R / "traducao/disco1/sistema/historico_icones_ptbr/icones_ore/image_main@ORN99.gim/2026-10-25_1857_saida_3d5c6432.png"),
     ("3 · D2 reuso direto — REJEITADO", IF / "candidatas/d2/ORN199_main_CUIDADO_reuso_D1_ORN99.png"),
     ("4 · D2 v2 candidata (base JP D2)", IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png")]
ims = [Image.open(p).convert("RGBA") for _, p in V]; J = np.array(ims[0]).astype(int)


def comp(im, e, box=None, bg=(150, 150, 150)):
    c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); o = b.convert("RGB")
    if box and e >= 10:
        d = ImageDraw.Draw(o)
        for yy, cor in ((38, (255, 0, 255)), (39, (0, 200, 255))):
            y = (yy - box[1]) * e; d.line([(0, y), (o.width, y)], fill=cor, width=2)
    return o


W = 4 * (48 * 12 + 24) + 20; can = Image.new("RGB", (W, 1500), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) image_main — 'CUIDADO!': correção com BASE = JP do D2 (29/11)", font=FB, fill="black")
d.text((10, 32), "v2 = JP do D2 intacto fora do retângulo do texto (linhas 39–47 × colunas 0–47); lettering = o 'CUIDADO!' aprovado do D1. Linha 38 (vão sob a moldura) = JP.", font=F, fill="black")
y0 = 70; CW = 48 * 12 + 24
for i, (rot, _) in enumerate(V):
    x = 10 + i * CW; d.text((x, y0), rot, font=FB if i == 3 else F, fill=(200, 0, 0) if i == 2 else "black")
    can.paste(comp(ims[i], 1), (x, y0 + 30)); can.paste(comp(ims[i], 6), (x + 80, y0 + 30))
y1 = y0 + 30 + 48 * 6 + 20
d.text((10, y1), "Focal 12× — linhas 28–47, colunas 0–47 (moldura verde inferior, vão, texto). Magenta = linha 38 (vão sob a moldura); ciano = linha 39 (início do texto).", font=F, fill="black")
for k, bg in enumerate(((150, 150, 150), (25, 25, 25))):
    for i in range(4):
        can.paste(comp(ims[i], 12, (0, 28, 48, 48), bg), (10 + i * CW, y1 + 28 + k * (20 * 12 + 12)))
y2 = y1 + 28 + 2 * (20 * 12 + 12) + 10
lin = []
for i, (rot, _) in enumerate(V[1:], 1):
    A = np.array(ims[i]).astype(int); t = (slice(0, 39), slice(0, 64)); dd = (A[t] != J[t]).any(-1)
    lin.append(f"{rot}: linhas 0–38 (triângulo, moldura, vão) ≠ JP: {int(dd.sum())} px (Δmax {int(np.abs(A[t]-J[t]).max())}; alfa ≠ JP {int((A[t][...,3]!=J[t][...,3]).sum())}); "
               f"vão linha 38 alfa máx {int(A[38,:48,3].max())} (JP 23); px ≠ JP no total {int((A!=J).any(-1).sum())}")
lin += ["Causa do rejeitado: o arquivo do D1 foi requantizado (254 → 134 cores; Δ ≤ 29 no triângulo, alfa da borda incluso) e o vão sob a moldura recebeu verde",
        "(alfa 49–81), que emenda moldura e placa do texto → borda aparenta mais grossa. Na v2 o vão e toda a arte acima ficam idênticos ao JP do D2.",
        "Técnica v2: ciclo PNG→GIM no formato do JP do D2 (tipo 5) sem quantização e 0 px visíveis diferentes; 225 cores; 64×48; transparência do JP fora do texto."]
for k, t in enumerate(lin):
    d.text((10, y2 + k * 24), t, font=F, fill="black")
out = IF / "folhas/ORN199_CUIDADO_v2_base_D2_29nov.png"; can.crop((0, 0, W, y2 + len(lin) * 24 + 12)).save(out); print(out)
