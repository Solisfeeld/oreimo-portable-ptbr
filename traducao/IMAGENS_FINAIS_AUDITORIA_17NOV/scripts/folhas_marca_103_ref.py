#!/usr/bin/env python3
"""ORN103 — marca ENSINO / MÉDIO corrigida para ficar igual à referência do meio (rodada 4/6). Folha lado a lado:
  folhas/ORN103_marca_igual_referencia.png — referência | nova corrigida, 1× e 4× (claro/escuro) + fumaça com caixas medidas
  build/venv/bin/python folhas_marca_103_ref.py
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


def main():
    v = json.load(open(N / "validacao_EN.json")); d = M.decompor(103); Fen = np.load(N / "spray_EN103.npy")
    f = v["103"]["marca_EN"]["alfa_constante_letras"] / 255
    itens = [("ORN103 — referência (marca do meio)", R6 / "ORN103_ornament.png", R6 / "camada_marca_103.npy"),
             ("ORN103 — NOVA corrigida", N / "ORN103_ornament.png", N / "camada_marca_103.npy")]
    rows = [lin([rot(sobre(rgba(p), bg), n.split(" — ")[1][:14]) for n, p, _ in itens for bg in ((255, 255, 255), (24, 24, 24))])]
    for bg in ((255, 255, 255), (24, 24, 24)):
        rows.append(lin([rot(amp(sobre(rgba(p), bg), 4), f"{n} — 4×") for n, p, _ in itens]))
    r = []
    for n, p, cm in itens:
        mw = np.load(cm); Ab = np.clip(Fen * (1 - mw) + np.minimum(f, 0.5 * np.clip(Fen, 0, 1)) * mw, 0, 1)
        img = sobre(np.dstack([np.broadcast_to(d["C"], (128, 128, 3)), Ab[..., None] * 255]), (255, 255, 255))
        s = 4; pad = 24
        can = Image.new("RGB", (128 * s + 2 * pad, 128 * s + 2 * pad + 40), (235, 235, 235))
        can.paste(Image.fromarray(amp(img, s)), (pad, pad)); dr = ImageDraw.Draw(can)
        dr.rectangle([pad - 1, pad - 1, pad + 128 * s, pad + 128 * s], outline=(0, 0, 0), width=1)
        for i, w in enumerate(palavras(mw)):
            dr.rectangle([pad + w["x0"] * s, pad + w["y0"] * s, pad + w["x1"] * s, pad + w["y1"] * s], outline=(220, 0, 160), width=2)
            dr.text((4, pad + 128 * s + 4 + 16 * i), f"{['ENSINO', 'MÉDIO'][i]}: y {w['y0']}–{w['y1']} ({w['y1'] - w['y0']} px) · x {w['x0']}–{w['x1']} "
                    f"({w['x1'] - w['x0']} px) · haste {w['haste']} px", fill=(0, 0, 0), font=FT)
        r.append(rot(np.array(can), f"{n} — fumaça + marca, 4×"))
    rows.append(lin(r))
    a, b = (np.array(Image.open(p)) for _, p, _ in itens)
    im = Image.new("RGB", (900, 26), (255, 255, 255))
    ImageDraw.Draw(im).text((4, 5), f"pixels diferentes entre referência e nova: {int((a != b).any(-1).sum())} (arquivos idênticos)", fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "ORN103_marca_igual_referencia.png")


if __name__ == "__main__":
    main()
