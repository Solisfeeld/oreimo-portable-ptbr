#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 'CUIDADO!' — JP D2 × V2 × v4 (retoque de peso) + D1 ORN99 aprovado (referência; mesmo lettering da V2).
1×, 6× (ícone inteiro) e 12× (área do texto, linhas 37–47) em fundo cinza e escuro, com medidas."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("JP D2 original", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
     ("V2 (candidata anterior)", IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"),
     ("v4 — retoque de peso (NOVA)", IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"),
     ("D1 ORN99 aprovado (referência)", R / "traducao/disco1/sistema/historico_icones_ptbr/icones_ore/image_main@ORN99.gim/2026-10-25_1857_saida_3d5c6432.png")]
ims = [Image.open(p).convert("RGBA") for _, p in V]


def comp(im, e, box=None, bg=(150, 150, 150)):
    c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); return b.convert("RGB")


def med(im):
    A = np.array(im).astype(float); L = 0.299 * A[..., 0] + 0.587 * A[..., 1] + 0.114 * A[..., 2]; dk = np.clip(190 - L, 0, None) * A[..., 3] / 255
    m = (L < 85) & (A[..., 3] > 200); rh = [len(r) for row in m[40:46, 2:46] for r in "".join("1" if v else "0" for v in row).split("0") if r]
    return f"largura média do traço escuro {np.mean(rh):.2f} px · escuridão linha 46 (sombra) {int(dk[46, 2:46].sum())} · linha 40 (topo) {int(dk[40, 2:46].sum())}"


CW = 48 * 12 + 30; W = 4 * CW + 20; can = Image.new("RGB", (W, 1400), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — 'CUIDADO!': retoque de peso tipográfico (v4) sobre a V2 — 29/11", font=FB, fill="black")
d.text((10, 32), "v4 = V2 com retoques pontuais na grade nativa (lista explícita no script): hastes duplas → 1 px escuro + verde-médio do JP; topos duplos de C/D/D aliviados; "
       "sombra sob as letras no tom do JP. Fora do texto = JP.", font=F, fill="black")
y0 = 64
for i, (rot, _) in enumerate(V):
    x = 10 + i * CW; d.text((x, y0), rot, font=FB if i == 2 else F, fill="black")
    can.paste(comp(ims[i], 1), (x, y0 + 28)); can.paste(comp(ims[i], 6), (x + 76, y0 + 28))
y1 = y0 + 28 + 48 * 6 + 16; d.text((10, y1), "12× — área do texto (linhas 37–47, colunas 0–47), fundo cinza e escuro", font=F, fill="black")
for k, bg in enumerate(((150, 150, 150), (25, 25, 25))):
    for i in range(4):
        can.paste(comp(ims[i], 12, (0, 37, 48, 48), bg), (10 + i * CW, y1 + 26 + k * (11 * 12 + 10)))
y2 = y1 + 26 + 2 * (11 * 12 + 10) + 8
for i, (rot, _) in enumerate(V):
    d.text((10, y2 + i * 22), f"{rot}: {med(ims[i])}", font=F, fill="black")
d.text((10, y2 + 4 * 22 + 6), "Altura (linhas 40–45), posição, linha de base, espaços entre letras e contraformas de C, D, A e O iguais à V2; triângulo, moldura, vão e transparência = JP.", font=F, fill="black")
out = IF / "folhas/ORN199_CUIDADO_v4_peso_29nov.png"; can.crop((0, 0, W, y2 + 5 * 22 + 16)).save(out); print(out)
