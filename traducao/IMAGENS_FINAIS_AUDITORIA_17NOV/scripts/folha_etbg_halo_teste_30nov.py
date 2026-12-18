#!/usr/bin/env python3
"""Folha do TESTE (30/11): "ore no imouto" do et_bg D2 — EN original | PT anterior à V3 | novo tratamento (vizinhança). 1×, 6×, 12×, 24×
sem interpolação + mapa dos pixels alterados (núcleo / anel de 1 px / fora = 0)."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import etbg_acabamento_halo_30nov as H  # noqa: E402

IF = H.IF; C = H.C
EN = H.V4.EN_D2_ETBG; PRE = C / "d2/et_bg_D2_padrao20nov_29nov.png"; NOVO = H.TESTE
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
try:
    F = ImageFont.truetype(FN, 16); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 20)
except OSError:
    F = FB = ImageFont.load_default()


def ler(p): return Image.open(p).convert("RGBA")


def grade(im, k):
    im = im.resize((im.width * k, im.height * k), Image.NEAREST); d = ImageDraw.Draw(im)
    if k >= 12:
        for x in range(0, im.width, k): d.line([(x, 0), (x, im.height)], fill=(120, 120, 120, 255))
        for y in range(0, im.height, k): d.line([(0, y), (im.width, y)], fill=(120, 120, 120, 255))
    return im


def fim_en_palavra3():
    en = np.array(ler(EN).convert("RGB")).astype(float); L = H.lum(en)
    esc = (L[164:173] < 160).any(0); esc[:79] = False; xs = np.where(esc)[0]
    pal, ini, ant = [], xs[0], xs[0]
    for x in xs[1:]:
        if x - ant > 2: pal.append((ini, ant)); ini = x
        ant = x
    pal.append((ini, ant)); return pal[2][1]


_, _, _, pos, _ = H.V3.base_d2_etbg(); xpt1 = pos[10][2]; xen1 = fim_en_palavra3()
CORTES = [("EN original", ler(EN), 72, xen1 + 3), ("PT anterior à V3", ler(PRE), 72, xpt1 + 3), ("NOVO tratamento", ler(NOVO), 72, xpt1 + 3)]
Y0, Y1 = 158, 178
W = 2400; can = Image.new("RGB", (W, 9000), "white"); d = ImageDraw.Draw(can); y = 8
d.text((10, y), "TESTE — 'ore no imouto' do et_bg D2: EN original | PT anterior à V3 | NOVO tratamento por vizinhança, mistura (30/11)", font=FB, fill="black"); y += 28
d.text((10, y), "Núcleo de 20/11 = tinta do EN misturada ao fundo com a cobertura medida no EN; anel de 1 px = creme e antisserrilhado médios do EN por vizinhança; fundo intocado fora do anel.",
       font=F, fill="black"); y += 26
# 1× (placa inteira)
x = 10
for rot, im, a, b in CORTES:
    d.text((x, y), rot + " — 1×", font=F, fill="black"); can.paste(im.convert("RGB"), (x, y + 20)); x += im.width + 30
y += 272 + 34
for k in (6, 12, 24):
    d.text((10, y), f"{k}× sem interpolação" + (" (com grade)" if k >= 12 else ""), font=FB, fill="black"); y += 26
    for rot, im, a, b in CORTES:
        if k == 24:
            b = a + 14 + 13                                                    # 24×: só 'ore' (cabe na largura)
        cr = grade(im.crop((a, Y0, b + 1, Y1)), k).convert("RGB")
        d.text((10, y), rot, font=F, fill="black"); can.paste(cr, (10, y + 20)); y += cr.height + 28
    y += 6
# mapa
base = np.array(ler(PRE)); novo = np.array(ler(NOVO)); mud = (base != novo).any(-1)
out, b_, nucm, regiao, med = H.tratar("D2 et_bg", x_max=xpt1)
fora = int((mud & ~regiao).sum())
m = np.full(base.shape[:2] + (3,), 245, np.uint8); m[regiao] = (190, 220, 255); m[mud & regiao] = (230, 0, 200); m[mud & ~regiao] = (255, 0, 0)
d.text((10, y), f"Mapa (linhas 155–184, 4×): azul-claro = região autorizada (núcleo + anel de 1 px); magenta = pixel alterado; vermelho = alterado FORA da região. "
       f"Alterados {int(mud.sum())}; fora da região: {fora} (imagem inteira).", font=F, fill="black"); y += 22
mi = Image.fromarray(m[155:185, 60:140]).resize((80 * 4, 30 * 4), Image.NEAREST); can.paste(mi, (10, y)); y += 130
out = IF / "folhas/ETBG_halo_TESTE_ore_no_imouto_mistura_30nov.png"
assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y, "fora", fora)
