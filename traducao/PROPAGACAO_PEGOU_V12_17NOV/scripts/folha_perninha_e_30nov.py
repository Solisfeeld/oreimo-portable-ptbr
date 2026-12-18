#!/usr/bin/env python3
"""Folha (30/11) da perninha do "e": GET! JP ("e") | POLIDA (lote) | POLIDA + perninha. "e" a 12×, 24×, 48× (grade, pixels da perninha marcados) e a
palavra inteira em resolução nativa (1×) e 3×, nas 5 amostras (D2 113 claro, D2 146 LOLICON; D1 05, 10, 40)."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); C = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
E = C / "matriz_polida_e_30nov"; L = C / "lote_polida_30nov"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 18); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)
JP = {("2", 113): R / "build/imagens/disco2/jp/image_cutin__CUT_ORN113.gim.png", ("2", 146): R / "build/imagens/disco2/jp/image_cutin__CUT_ORN146.gim.png",
      ("1", 5): R / "build/imagens/jp/image_cutin__CUT_ORN05.gim.png", ("1", 10): R / "build/imagens/jp/image_cutin__CUT_ORN10.gim.png",
      ("1", 40): R / "build/imagens/jp/image_cutin__CUT_ORN40.gim.png"}
DX = {"1": -1, "2": 0}; DY = {"1": -3, "2": 0}


def xadrez(w, h, k=4):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def sobre(im):
    bg = xadrez(*im.size); bg.alpha_composite(im); return bg.convert("RGB")


def amp(im, box, k, marca=None):
    c = im.crop(box).resize(((box[2] - box[0]) * k, (box[3] - box[1]) * k), Image.NEAREST); d = ImageDraw.Draw(c)
    for x in range(0, c.width + 1, k): d.line([(x, 0), (x, c.height)], fill=(70, 70, 70))
    for y in range(0, c.height + 1, k): d.line([(0, y), (c.width, y)], fill=(70, 70, 70))
    if marca is not None:
        for yy, xx in np.argwhere(marca[box[1]:box[3], box[0]:box[2]]):
            d.rectangle([xx * k + 2, yy * k + 2, xx * k + k - 3, yy * k + k - 3], outline=(0, 200, 255), width=max(2, k // 8))
    return c


W = 3400; can = Image.new("RGB", (W, 30000), "white"); dr = ImageDraw.Draw(can); y = 10
dr.text((10, y), "'Pegou!' — perninha do 'e' (30/11): GET! JP | POLIDA (lote) | POLIDA + perninha — só 7 px por textura mudam (marcados em azul)", font=FB, fill="black"); y += 32
for t in ["A abertura inferior do 'e' já tinha, no mestre, uma fenda vertical na ponta esquerda (contorno parcialmente aberto, cobertura 0,38–0,93) que em 1× virava",
          "um borrão claro. Agora: furo nítido de 1 px × 4 linhas no contorno, começando na fenda horizontal (como o 'Γ' do GET!), com borda branca dos dois lados;",
          "dentro aparece o fundo com a sombra do próprio compositor (cinza/escuro como no GET!). Letra, abertura, peso, linha de base e demais letras inalterados."]:
    dr.text((10, y), t, font=F, fill="black"); y += 24
y += 8
for d, k, nome in [("2", 146, "D2 CUT_ORN146 — LOLICON"), ("2", 113, "D2 CUT_ORN113 — claro"), ("1", 5, "D1 CUT_ORN05"), ("1", 10, "D1 CUT_ORN10 — azul"),
                   ("1", 40, "D1 CUT_ORN40 — transparência")]:
    jp = Image.open(JP[(d, k)]).convert("RGBA"); po = Image.open(L / f"final_b/D{d}/CUT_ORN{k:02d}.png").convert("RGBA")
    pe = Image.open(E / f"final_e/D{d}/CUT_ORN{k:02d}.png").convert("RGBA")
    mud = (np.array(po) != np.array(pe)).any(-1)
    dr.text((10, y), nome, font=FB, fill="black"); y += 30
    # palavra inteira: 1× e 3×
    x = 10
    for r, im in (("GET! JP", jp), ("POLIDA", po), ("POLIDA + perninha", pe)):
        dr.text((x, y), r + " — 1× (nativo)", font=F, fill="black"); can.paste(sobre(im), (x, y + 22)); x += 128 + 40
    for r, im in (("POLIDA", po), ("POLIDA + perninha", pe)):
        c = sobre(im).crop((0, 60, 128, 128)).resize((384, 204), Image.NEAREST); dr.text((x, y), r + " — 3×", font=F, fill="black"); can.paste(c, (x, y + 22)); x += 384 + 30
    y += 232
    be = (24 + DX[d], 88 + DY[d], 50 + DX[d], 122 + DY[d]); bg = (56, 88, 92, 124)            # 'e' do Pegou! e 'e' do GET!
    for kk, box_e, box_g in ((12, be, bg), (24, (32 + DX[d], 100 + DY[d], 48 + DX[d], 118 + DY[d]), (60, 104, 76, 122)),
                             (48, (36 + DX[d], 104 + DY[d], 45 + DX[d], 114 + DY[d]), (62, 108, 71, 118))):
        dr.text((10, y), f"'e' {kk}× com grade", font=FB, fill="black"); y += 28; x = 10; hmax = 0
        for r, im, b, m in (("GET! JP ('e')", jp, box_g, None), ("POLIDA", po, box_e, None), ("POLIDA + perninha", pe, box_e, mud)):
            c = amp(sobre(im), b, kk, m)
            if x + c.width > W: x = 10; y += hmax + 30; hmax = 0
            dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 22)); x += c.width + 24; hmax = max(hmax, c.height)
        y += hmax + 36
out = C / "PEGOU_perninha_e_30nov.png"; assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)
