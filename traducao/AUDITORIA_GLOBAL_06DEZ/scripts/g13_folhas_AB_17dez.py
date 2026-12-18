#!/usr/bin/env python3
"""G-13 (17/12) — folhas A × B do 7º ícone dos Extras (D2 et_icon2): JP, A (kanji mantido = PT aprovada no G-11) e B (candidata
"CONSELHOS / DE VIDA" com o lettering do cartaz PT), em 1:1 e 8×, e simulação no menu do jogo: a captura real de 11/12 (D2 EXP,
1:1, fundo branco puro sob o ícone, posição 384,178 por casamento exato) com o 7º ícone trocado pela B. Só leitura. PNG sem perda.
Saída: AG/G13_JINSEI_SOUDAN_17DEZ/folhas_AB/."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ROOT = Path("/home/mike/Documentos/Oreimo"); A = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"; S = A / "G13_JINSEI_SOUDAN_17DEZ/folhas_AB"; S.mkdir(exist_ok=True)
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 16); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
JP = ROOT / "build/imagens/disco2/jp/image_title__image_title__et_icon2.gim.gz.png"
AA = A / "G11_ET_ICON_ORDEM_15DEZ/candidatas/D2_et_icon2_v6_ordem_QUEBRA-BLOCOS_TROCA-ROUPA_E5A.png"
BB = A / "G13_JINSEI_SOUDAN_17DEZ/candidata_B/D2_et_icon2_G13B_CONSELHOS_DE_VIDA_17dez.png"
CAP = A / "CONFERENCIA_MIKE_12DEZ_EDITORIAL/05_menu_extras_D2_EXP_jogo_1x.png"
CX = (330, 0, 378, 56); POS = (384, 178)


def branco(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); return b.convert("RGB")


def z(im, f): return im.resize((im.size[0] * f, im.size[1] * f), Image.NEAREST)


def grade(itens, cols, titulo, nota, gap=22, cab=28):
    w = max(i[1].size[0] for i in itens); h = max(i[1].size[1] for i in itens); lin = (len(itens) + cols - 1) // cols
    F = Image.new("RGB", (max(cols * w + (cols + 1) * gap, 900), 70 + lin * (h + cab + gap) + gap), (235, 235, 235)); d = ImageDraw.Draw(F)
    d.text((gap, 10), titulo, font=FB, fill=(0, 0, 0)); d.text((gap, 40), nota, font=FT, fill=(60, 60, 60))
    for i, (r, im) in enumerate(itens):
        x = gap + (i % cols) * (w + gap); y = 70 + (i // cols) * (h + cab + gap)
        d.text((x, y + 2), r, font=FT, fill=(0, 0, 0)); F.paste(im, (x, y + cab))
    return F


ic = [("JP", branco(JP).crop(CX)), ("A — manter o kanji (PT aprovada no G-11)", branco(AA).crop(CX)), ("B — candidata \"CONSELHOS / DE VIDA\"", branco(BB).crop(CX))]
grade([(r, z(im, 8)) for r, im in ic], 3, "G-13 · 7º ícone dos Extras (D2) — A × B, 8×",
      "Pictograma: x 337–366, y 4–34. B = lettering do cartaz PT aprovado (CG312A), reduzido na mesma escala (0,134), nas cores do kanji.").save(S / "G13_AB_icone_8x.png")
grade([(r, z(im, 3)) for r, im in ic], 3, "G-13 · 7º ícone dos Extras (D2) — A × B, 3×", "Vizinho mais próximo, sem filtro.").save(S / "G13_AB_icone_3x.png")
cap = Image.open(CAP).convert("RGB"); sim = cap.copy(); sim.paste(branco(BB).crop(CX), POS)
faixa = (0, 150, 480, 240)
grade([("A — captura real no jogo (11/12, D2 EXP)", cap.crop(faixa)), ("B — simulação: mesma captura com o 7º ícone trocado pela B", sim.crop(faixa))], 1,
      "G-13 · menu Extras — 1:1", "Na captura, o 1º ícone ainda tem a ordem antiga (v5); a ordem aprovada no G-11 não muda.").save(S / "G13_AB_menu_jogo_1x.png")
grade([("A — captura real", z(cap.crop(faixa), 3)), ("B — simulação", z(sim.crop(faixa), 3))], 1, "G-13 · menu Extras — 3× (vizinho mais próximo)", "").save(S / "G13_AB_menu_jogo_3x.png")
for p in sorted(S.iterdir()):
    print(p.name, Image.open(p).size)
