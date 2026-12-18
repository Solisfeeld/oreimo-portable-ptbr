#!/usr/bin/env python3
"""G-13 (17/12/2026) — folhas de conferência do 「人生相談」 no 7º ícone dos Extras (D2 et_icon2): JP × EN × PT aprovada (G-11, 15/12), ícone
inteiro em 1× e 8× (vizinho mais próximo) e o cartaz CG312A JP × PT (referência tipográfica). Só leitura; nada é alterado. PNG sem perda.
Saída: AG/G13_JINSEI_SOUDAN_17DEZ/folhas/."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path("/home/mike/Documentos/Oreimo"); S = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G13_JINSEI_SOUDAN_17DEZ/folhas"; S.mkdir(parents=True, exist_ok=True)
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 16); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
ICON = [("JP (D2 original)", ROOT / "build/imagens/disco2/jp/image_title__image_title__et_icon2.gim.gz.png"),
        ("EN (D2 original)", ROOT / "build/imagens/disco2/en/image_title__image_title__et_icon2.gim.gz.png"),
        ("PT aprovada (G-11, reserva l.369)", ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_ET_ICON_ORDEM_15DEZ/candidatas/D2_et_icon2_v6_ordem_QUEBRA-BLOCOS_TROCA-ROUPA_E5A.png")]
CART = [("Cartaz CG312A — JP", ROOT / "build/imagens/disco2/jp/image_event__CG312A.gim.png"),
        ("Cartaz CG312A — PT (22NOV_ap l.487)", ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos/d2_CG312A_v10.png")]


def plano(p, fundo=(255, 255, 255)):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, fundo + (255,)); b.alpha_composite(im); return b.convert("RGB")


def grade(itens, cols, titulo, nota, gap=24, cab=30):
    w = max(i[1].size[0] for i in itens); h = max(i[1].size[1] for i in itens); lin = (len(itens) + cols - 1) // cols
    F = Image.new("RGB", (cols * w + (cols + 1) * gap, 70 + lin * (h + cab + gap) + gap), (235, 235, 235)); d = ImageDraw.Draw(F)
    d.text((gap, 12), titulo, font=FB, fill=(0, 0, 0)); d.text((gap, 42), nota, font=FT, fill=(60, 60, 60))
    for i, (r, im) in enumerate(itens):
        x = gap + (i % cols) * (w + gap); y = 70 + (i // cols) * (h + cab + gap)
        d.text((x, y + 4), r, font=FT, fill=(0, 0, 0)); F.paste(im, (x, y + cab))
    return F


CX = (330, 0, 378, 56)   # 7º ícone inteiro (pictograma x 337–366, y 4–34; rótulo y 36–51)
z = lambda im, f: im.resize((im.size[0] * f, im.size[1] * f), Image.NEAREST)  # noqa: E731
grade([(r, z(plano(p).crop(CX), 1)) for r, p in ICON], 3, "G-13 · 7º ícone dos Extras (D2 et_icon2) — 1:1",
      "Recorte x 330–377, y 0–55 sobre branco.").save(S / "G13_icone_1x.png")
grade([(r, z(plano(p).crop(CX), 8)) for r, p in ICON], 3, "G-13 · 7º ícone dos Extras (D2 et_icon2) — 8× (vizinho mais próximo)",
      "Pictograma 「人生相談」: x 337–366, y 4–34 (30×31 px); EN e PT mantêm o kanji (PT = JP, 0 px visíveis). Rótulo PT: y 36–51.").save(S / "G13_icone_8x.png")
grade([(r, plano(p)) for r, p in CART], 2, "G-13 · referência: cartaz 「高坂大介のぼっこぼこ人生相談室」 (CG312A), 1:1",
      "O pictograma do ícone é a 'placa' desta sala; o cartaz já está em PT.").save(S / "G13_cartaz_CG312A_JP_PT_1x.png")
for p in sorted(S.iterdir()):
    print(p.name, Image.open(p).size)
