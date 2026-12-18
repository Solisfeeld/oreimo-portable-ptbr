#!/usr/bin/env python3
"""G-11 (17/12) — folhas de conferência do bd_tbg do D1: JP × EN × PT vigente (entrega 1ea0b2ba) × PT candidata V3 (D1), em 1:1 e ampliadas
(vizinho mais próximo, sem filtro), PNG sem perda. Transparência (x 480–511) mostrada sobre xadrez cinza. Saída: AG/G11_BD_TBG_V3_D1_17DEZ/folhas/."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V3_D1_17DEZ")
T = R / "texturas"; S = R / "folhas"; S.mkdir(exist_ok=True)
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
PAINEIS = [("JP (D1 original)", T / "D1_JP_bd_tbg.png"),
           ("EN (D1 original) — idêntico ao JP (md5 89fd7660)", T / "D1_EN_bd_tbg.png"),
           ("PT vigente (entrega D1 1ea0b2ba)", T / "D1_PT_vigente_entrega_bd_tbg.png"),
           ("PT candidata V3 (D1, 17/12)", R / "candidata/D1_bd_tbg_subtitulo_v3_17dez.png")]
REF = ("Referência: V3 do D2 APROVADA em 01/12 (manifesto 22NOV_ap l.352)",
       Path("/home/mike/Documentos/Oreimo/traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/bd_tbg_subtitulo_v3_01dez.png"))


def plano(p):
    im = Image.open(p).convert("RGBA"); xa = Image.new("RGBA", im.size)
    d = ImageDraw.Draw(xa)
    for y in range(0, im.size[1], 8):
        for x in range(0, im.size[0], 8):
            d.rectangle([x, y, x + 7, y + 7], fill=(150, 150, 150, 255) if (x // 8 + y // 8) % 2 else (190, 190, 190, 255))
    xa.alpha_composite(im); return xa.convert("RGB")


def amp(im, box, f):
    c = im.crop(box); return c.resize((c.size[0] * f, c.size[1] * f), Image.NEAREST)


def grade(itens, cols, titulo, nota, gap=24, cab=34):
    w, h = itens[0][1].size
    W = cols * w + (cols + 1) * gap; linhas = (len(itens) + cols - 1) // cols
    H = 70 + linhas * (h + cab + gap) + gap + 26
    F = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(F)
    d.text((gap, 14), titulo, font=FB, fill=(0, 0, 0)); d.text((gap, 44), nota, font=FT, fill=(60, 60, 60))
    for i, (rot, im) in enumerate(itens):
        x = gap + (i % cols) * (w + gap); y = 70 + (i // cols) * (h + cab + gap)
        d.text((x, y + 6), rot, font=FT, fill=(0, 0, 0)); F.paste(im, (x, y + cab))
        d.rectangle([x - 1, y + cab - 1, x + w, y + cab + h], outline=(0, 0, 0))
    return F


ims = [(r, plano(p)) for r, p in PAINEIS]
grade(ims, 2, "G-11 · D1 image_block/title/bd_tbg.gim — 1:1 (resolução nativa 512×272)",
      "Xadrez = transparente (x 480–511, fora da tela de 480 px). Sem filtro, sem perda.").save(S / "G11_D1_bd_tbg_1x.png")
CX = (118, 28, 362, 188)
grade([(r, amp(im, CX, 4)) for r, im in ims], 2, f"G-11 · D1 bd_tbg — logotipo e subtítulo, 4× (vizinho mais próximo; recorte x {CX[0]}–{CX[2]-1}, y {CX[1]}–{CX[3]-1})",
      "Só a linha do subtítulo muda na candidata; logotipo, ■ e fundo = JP pixel a pixel.").save(S / "G11_D1_bd_tbg_ampliada_4x.png")
CS = (208, 88, 360, 112)
grade([(r, amp(im, CS, 8)) for r, im in ims + [(REF[0], plano(REF[1]))]], 1,
      f"G-11 · D1 bd_tbg — linha do subtítulo, 8× (vizinho mais próximo; recorte x {CS[0]}–{CS[2]-1}, y {CS[1]}–{CS[3]-1})",
      "Faixa alterada pela V3: linhas 94–106, colunas 216–353 (o ■ do JP fica).").save(S / "G11_D1_bd_tbg_subtitulo_8x.png")
CQ = (214, 90, 290, 110)
grade([(r, amp(im, CQ, 16)) for r, im in ims], 2, "G-11 · D1 bd_tbg — ■ e início do subtítulo, 16× (antisserrilhado e cores)",
      f"Recorte x {CQ[0]}–{CQ[2]-1}, y {CQ[1]}–{CQ[3]-1}.").save(S / "G11_D1_bd_tbg_detalhe_16x.png")
for p in sorted(S.iterdir()):
    print(p.name, Image.open(p).size)
