#!/usr/bin/env python3
"""Folha (30/11) da limpeza do OLHO do 'e': candidata e_largo/u_miolo (antes) × olho do 'e' limpo (depois), D1 e D2; 'u' a 12×, 24×, 48×; palavra 1× e 6×;
pixels retocados marcados."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

P = Path("/home/mike/Documentos/Oreimo/traducao/PROPAGACAO_PEGOU_V12_17NOV/e_largo_30nov")
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 18); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)
DX = {"1": -1, "2": 0}; DY = {"1": -3, "2": 0}


def xadrez(w, h, k=4):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def sobre(im):
    bg = xadrez(*im.size); bg.alpha_composite(im); return bg.convert("RGB")


def amp(im, box, k, marca=None):
    c = im.crop(box).resize(((box[2] - box[0]) * k, (box[3] - box[1]) * k), Image.NEAREST); d = ImageDraw.Draw(c)
    if k >= 12:
        for x in range(0, c.width + 1, k): d.line([(x, 0), (x, c.height)], fill=(70, 70, 70))
        for y in range(0, c.height + 1, k): d.line([(0, y), (c.width, y)], fill=(70, 70, 70))
    if marca is not None and k >= 12:
        for yy, xx in np.argwhere(marca[box[1]:box[3], box[0]:box[2]]):
            d.rectangle([xx * k + 1, yy * k + 1, xx * k + k - 2, yy * k + k - 2], outline=(0, 200, 255), width=max(2, k // 10))
    return c


W = 3000; can = Image.new("RGB", (W, 20000), "white"); dr = ImageDraw.Draw(can); y = 10
dr.text((10, y), "'Pegou!' — olho do 'e' limpo (30/11): candidata e_largo/u_miolo (ANTES) × olho do 'e' retocado (DEPOIS) — geometria inalterada", font=FB, fill="black"); y += 32
for t in ["Antes: no olho do 'e' (acima da barra), os contornos brancos não se fecham no centro → miolo de 2×3 px com contorno parcial (0,44–0,84): branco misturado",
          "com o fundo (embaçado; rosado no LOLICON). Depois: mesmo tratamento do 'u' — miolo (contorno ≤ 0,8, 3 px) com o tom de sombra do GET! da mesma textura;",
          "borda (0,8–0,95, 2 px) metade sombra + metade branco (antisserrilhado), só cores neutras da paleta (D1 40: sem cinza claro → tom da sombra). Contorno branco",
          "cheio do olho, letra, abertura inferior, 'u' (já limpo) e demais letras intactos; 5 px por textura. Retocados marcados em azul (12×/24×/48×)."]:
    dr.text((10, y), t, font=F, fill="black"); y += 24
y += 8
for d, k, nome in [("2", 146, "D2 CUT_ORN146 — LOLICON"), ("2", 113, "D2 CUT_ORN113 — claro"), ("1", 5, "D1 CUT_ORN05"), ("1", 40, "D1 CUT_ORN40 — transparência")]:
    a = Image.open(P / f"u_miolo/final/D{d}/CUT_ORN{k:02d}.png").convert("RGBA"); b = Image.open(P / f"u_miolo/e_olho/final/D{d}/CUT_ORN{k:02d}.png").convert("RGBA")
    mud = (np.array(a) != np.array(b)).any(-1)
    dr.text((10, y), nome + f" — {int(mud.sum())} px retocados", font=FB, fill="black"); y += 30; x = 10
    for r, im in (("ANTES — 1×", a), ("DEPOIS — 1×", b)):
        dr.text((x, y), r, font=F, fill="black"); can.paste(sobre(im), (x, y + 22)); x += 128 + 80
    for r, im in (("ANTES — 6×", a), ("DEPOIS — 6×", b)):
        c = sobre(im).crop((0, 60, 128, 128)).resize((768, 408), Image.NEAREST); dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 22)); x += 768 + 20
        if x + 768 > W: break
    y += 440
    x = 10
    for r, im in (("DEPOIS — 6×", b),):
        pass
    for kk, bx in ((12, (26, 86, 54, 124)), (24, (32, 90, 48, 110)), (48, (35, 94, 44, 104))):
        bb = (bx[0] + DX[d], bx[1] + DY[d], bx[2] + DX[d], bx[3] + DY[d])
        dr.text((10, y), f"'e' {kk}× com grade", font=FB, fill="black"); y += 28; x = 10; hmax = 0
        for r, im, m in (("ANTES", a, None), ("DEPOIS (retocados em azul)", b, mud)):
            c = amp(sobre(im), bb, kk, m); dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 22)); x += c.width + 30; hmax = max(hmax, c.height)
        y += hmax + 36
out = P / "u_miolo/e_olho/PEGOU_e_olho_30nov.png"; assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)
