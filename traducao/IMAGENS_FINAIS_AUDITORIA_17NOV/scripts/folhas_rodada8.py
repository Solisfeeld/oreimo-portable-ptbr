#!/usr/bin/env python3
"""Rodada 8 — marcas d'água dos ORN102/103 no tamanho da referência do meio (ENSINO / MÉDIO, versal 30 px).
  folhas/ORN102_103_marcas_rodada8.png — ORN102: referência (FUNDAMENTAL 1 linha, rodada 6) | nova FUNDA / MENTAL;
  ORN103: referência do meio | nova (idêntica). 1× e 4× (claro e escuro) + fumaça com caixas medidas a 4×
  build/venv/bin/python folhas_rodada8.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import aluna_en as M
from folhas_aluna_en import rgba, sobre, amp, rot, lin, col
from folhas_marca_103 import palavras

OUT = Path(__file__).resolve().parent.parent
N = OUT / "candidatas/d2/records/aluna_en"; R6 = N / "_rodada6_102_marca1px"; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def painel(k, mw, vaz, v, nomes):
    d = M.decompor(k); Fen = np.load(N / f"spray_EN{k}.npy"); f = v[str(k)]["marca_EN"]["alfa_constante_letras"] / 255
    letra = np.minimum(f, 0.5 * np.clip(Fen, 0, 1)) if vaz else f
    Ab = np.clip(Fen * (1 - mw) + letra * mw, 0, 1)
    img = sobre(np.dstack([np.broadcast_to(d["C"], (128, 128, 3)), Ab[..., None] * 255]), (255, 255, 255))
    s = 4; pad = 24
    can = Image.new("RGB", (128 * s + 2 * pad, 128 * s + 2 * pad + 40), (235, 235, 235))
    can.paste(Image.fromarray(amp(img, s)), (pad, pad)); dr = ImageDraw.Draw(can)
    dr.rectangle([pad - 1, pad - 1, pad + 128 * s, pad + 128 * s], outline=(0, 0, 0), width=1)
    for i, w in enumerate(palavras(mw)):
        dr.rectangle([pad + w["x0"] * s, pad + w["y0"] * s, pad + w["x1"] * s, pad + w["y1"] * s], outline=(220, 0, 160), width=2)
        dr.text((4, pad + 128 * s + 4 + 16 * i), f"{nomes[i] if i < len(nomes) else ''}: y {w['y0']}–{w['y1']} ({w['y1'] - w['y0']} px) · "
                f"x {w['x0']}–{w['x1']} ({w['x1'] - w['x0']} px) · haste {w['haste']} px", fill=(0, 0, 0), font=FT)
    return np.array(can)


def main():
    v = json.load(open(N / "validacao_EN.json"))
    grupos = [("ORN102", 102, [("referência aprovada — FUNDAMENTAL (1 linha)", R6 / "ORN102_ornament.png", R6 / "camada_marca_102.npy", False, ["FUNDAMENTAL"]),
                               ("NOVA — FUNDA / MENTAL", N / "ORN102_ornament.png", N / "camada_marca_102.npy", True, ["FUNDA", "MENTAL"])]),
              ("ORN103", 103, [("referência — marca do meio", R6 / "ORN103_ornament.png", R6 / "camada_marca_103.npy", True, ["ENSINO", "MÉDIO"]),
                               ("NOVA corrigida", N / "ORN103_ornament.png", N / "camada_marca_103.npy", True, ["ENSINO", "MÉDIO"])])]
    rows = []
    for g, k, its in grupos:
        rows.append(lin([rot(sobre(rgba(p), bg), f"{g} {'ref.' if 'refer' in n else 'nova'}") for n, p, _, _, _ in its for bg in ((255, 255, 255), (24, 24, 24))]))
        for bg in ((255, 255, 255), (24, 24, 24)):
            rows.append(lin([rot(amp(sobre(rgba(p), bg), 4), f"{g} — {n} — 4×") for n, p, _, _, _ in its]))
        rows.append(lin([rot(painel(k, np.load(cm), vaz, v, nm), f"{g} — {n} — fumaça + marca, 4×") for n, _, cm, vaz, nm in its]))
    a, b = np.array(Image.open(R6 / "ORN103_ornament.png")), np.array(Image.open(N / "ORN103_ornament.png"))
    im = Image.new("RGB", (900, 26), (255, 255, 255))
    ImageDraw.Draw(im).text((4, 5), f"ORN103: pixels diferentes entre referência do meio e nova = {int((a != b).any(-1).sum())}", fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "ORN102_103_marcas_rodada8.png")


if __name__ == "__main__":
    main()
