#!/usr/bin/env python3
"""Folhas de avaliação do PIC1 (créditos PT, 18/11): por disco, EN original × PT nova lado a lado (imagem inteira, 2×) e o
zoom do bloco de texto (6×, EN em cima e PT embaixo, mesma escala), com as medidas de medidas_PIC1.json.
Saída: folhas/D1_PIC1_EN_x_PT.png e folhas/D2_PIC1_EN_x_PT.png
  build/venv/bin/python folhas_pic1.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
BLOCO = (0, 0, 175, 36)                 # x0, y0, x1, y1 do zoom (o texto ocupa x 5–157, y 1–30)


def rotulo(txt, w, fonte=FT, h=26):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 4), txt, fill="black", font=fonte); return im


def empilha(ims, gap=8):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    out = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        out.paste(i, (0, y)); y += i.size[1] + gap
    return out


def lado(ims, gap=20):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    out = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        out.paste(i, (x, 0)); x += i.size[0] + gap
    return out


def main():
    med = json.load(open(OUT / "candidatas/medidas_PIC1.json")); fo = med["fonte"]
    for d in ("1", "2"):
        m = med[f"d{d}"]
        en = Image.open(ROOT / f"build/extraido/disco{d}_en/PIC1.PNG").convert("RGB")
        pt = Image.open(OUT / f"candidatas/d{d}/PIC1.PNG").convert("RGB")
        z = lambda im, s: im.resize((im.size[0] * s, im.size[1] * s), Image.NEAREST)
        cheio = lado([empilha([rotulo(f"D{d} EN original (2×)", 960), z(en, 2)], 0),
                      empilha([rotulo(f"D{d} PT nova (2×)", 960), z(pt, 2)], 0)])
        S = 6; ze = z(en.crop(BLOCO), S); zp = z(pt.crop(BLOCO), S)
        # guias finas no zoom: x 5 (margem), linhas de base do EN
        for im in (ze, zp):
            dr = ImageDraw.Draw(im)
            dr.line([(5 * S, 0), (5 * S, im.size[1])], fill=(0, 120, 255), width=1)
            for b in m["bases_en"]:
                dr.line([(0, int(b["base"] * S)), (im.size[0], int(b["base"] * S))], fill=(230, 0, 140), width=1)
        cor = Image.new("RGB", (60, 30), tuple(m["cor"]))
        lin_pt = ", ".join(f"y {l['tinta_y'][0]}–{l['tinta_y'][1]} x {l['tinta_x'][0]}–{l['tinta_x'][1]}" for l in m["pt_linhas"])
        lin_en = ", ".join(f"y {l['tinta_y'][0]}–{l['tinta_y'][1]} x {l['tinta_x'][0]}–{l['tinta_x'][1]}" for l in m["en_linhas"][:2])
        txt = [f"Zoom 6× do bloco de texto (x 0–{BLOCO[2]}, y 0–{BLOCO[3]}) — azul = margem x 5; magenta = linhas de base do EN "
               f"({m['bases_en'][0]['base']} e {m['bases_en'][1]['base']})",
               f"Fonte PT: Saira (OFL) peso {fo['peso']}, largura {fo['largura']}, inclinação {fo['inclinacao']} (itálico do EN), "
               f"corpo {fo['corpo_px']} px (versais 10 px = EN), espaçamento {fo['espacamento_px']} px",
               f"Tinta EN linhas 1–2: {lin_en}  |  PT: {lin_pt}",
               f"Tinta da 1ª linha (mesmo comprimento): EN {m['en_linhas'][0]['tinta']} × PT {m['pt_linhas'][0]['tinta']}  |  "
               f"cor = cor sólida do texto EN {tuple(m['cor'])}  |  pixels alterados fora do canto: {m['px_alterados_fora_de_x0_200_y0_45']}"]
        cab = empilha([rotulo(t, 1940) for t in txt], 0)
        corlin = lado([rotulo("Cor do texto (EN = PT):", 230), cor], 6)
        zoom = lado([empilha([rotulo(f"D{d} EN original", ze.size[0], FB), ze], 0),
                     empilha([rotulo(f"D{d} PT nova", zp.size[0], FB), zp], 0)])
        folha = empilha([rotulo(f"PIC1 D{d} — créditos: EN original × PT nova (base = PIC1 JP; só o bloco de texto muda)", 1940, FB, 30),
                         cheio, cab, corlin, zoom], 10)
        folha.save(OUT / f"folhas/D{d}_PIC1_EN_x_PT.png")
        print(OUT / f"folhas/D{d}_PIC1_EN_x_PT.png", folha.size)


if __name__ == "__main__":
    main()
