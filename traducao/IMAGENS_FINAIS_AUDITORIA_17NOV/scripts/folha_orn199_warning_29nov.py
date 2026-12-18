#!/usr/bin/env python3
"""Folha (29/11): reuso do 'CUIDADO!' aprovado do D1 (image_main/ORN99, GIM entregue md5 3d5c6432…) no D2 image_main/ORN199 (JP idêntico).
Só comparação; nada é gerado além da folha. Colunas: D1 JP · D1 PT aprovado · D2 JP · D2 PT (reuso), a 1× e 6× (vizinho mais próximo)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
ims = [("D1 JP image_main/ORN99", R / "build/imagens/jp/image_main__ORN99.gim.png"),
       ("D1 PT APROVADO (ISO entregue)", R / "traducao/disco1/sistema/historico_icones_ptbr/icones_ore/image_main@ORN99.gim/2026-10-25_1857_saida_3d5c6432.png"),
       ("D2 JP image_main/ORN199", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
       ("D2 PT = reuso do D1", IF / "candidatas/d2/ORN199_main_CUIDADO_reuso_D1_ORN99.png")]
CEL = 64 * 6 + 20; can = Image.new("RGB", (CEL * 4 + 20, 600), "white"); d = ImageDraw.Draw(can)
d.text((10, 8), "ORN199 (D2) — ícone WARNING!: reuso direto do 'CUIDADO!' aprovado do D1 (ORN99) — 29/11", font=FB, fill="black")
d.text((10, 36), "D1 JP = D2 JP pixel a pixel (GIM md5 57538150…). Reuso codificado no formato do D2 = GIM byte a byte igual ao aprovado do D1 (3d5c6432…).", font=F, fill="black")
for i, (rot, p) in enumerate(ims):
    im = Image.open(p).convert("RGBA"); x = 10 + i * CEL
    d.text((x, 70), rot, font=F, fill="black")
    for e, y in ((1, 100), (6, 170)):
        j = im.resize((im.width * e, im.height * e), Image.NEAREST); b = Image.new("RGBA", j.size, (150, 150, 150, 255)); b.alpha_composite(j)
        can.paste(b.convert("RGB"), (x, y))
    d.text((x, 470), "1× (acima) · 6× (abaixo); fundo cinza = transparência", font=F, fill=(90, 90, 90))
out = IF / "folhas/ORN199_WARNING_reuso_D1_29nov.png"; can.crop((0, 0, can.width, 500)).save(out); print(out)
