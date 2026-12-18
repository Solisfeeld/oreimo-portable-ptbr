#!/usr/bin/env python3
"""Folha da marca d'água FUNDAMENTAL do ORN102 (rodada 6): EN (MIDDLE) × PT atual (rodada 4) × nova (1 px dentro de cada borda).
  folhas/ORN102_marca_fundamental.png — card em 1× e 4× (claro e escuro) + só a fumaça com a marca a 4×, com a caixa da palavra
  de fundo (altura × largura) e as bordas da textura marcadas (para conferir o corte do F e do L)
  build/venv/bin/python folhas_marca_102.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import aluna_en as M
from folhas_aluna_en import rgba, sobre, amp, rot, lin, col

OUT = Path(__file__).resolve().parent.parent
N = OUT / "candidatas/d2/records/aluna_en"; R4 = N / "_rodada4_meio_termo"; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def main():
    d = M.decompor(102)
    v = json.load(open(N / "validacao_EN.json"))["102"]["marca_EN"]
    f = v["alfa_constante_letras"] / 255
    Fen = np.load(N / "spray_EN102.npy")
    itens = [("EN — MIDDLE", M.EN / "image_ornament__ORN102.gim.png", None),
             ("PT atual (rodada 4)", R4 / "ORN102_ornament.png", R4 / "camada_marca_102.npy"),
             ("NOVA", N / "ORN102_ornament.png", N / "camada_marca_102.npy")]
    # caixas da palavra de fundo: EN = medida nos pixels (letras com alfa ≈ 64; parte de baixo escondida — altura pelo ajuste);
    # PT = camada da marca
    caixas = []
    mEN = (np.abs(d["Ab"] * 255 - f * 255) < 8) & d["valido"]
    xs = np.where(mEN[45:75].sum(0) > 0)[0]
    caixas.append(dict(x0=float(xs.min()), x1=float(xs.max() + 1), y0=v["topo"], y1=v["topo"] + v["versal_px"],
                       txt=f"MIDDLE: ≈{v['versal_px']:.0f} px de altura × {xs.max() - xs.min() + 1}+ px (vai até as bordas)"))
    for nome, _, cm in itens[1:]:
        mw = np.load(cm); ys, xs_ = np.where(mw > 0.5)
        info = json.load(open((R4 if "rodada 4" in nome else N) / "medidas.json"))["102"]["marca_dagua"]["linhas"][0]
        x0, x1 = info["x"] if "x" in info else (float(xs_.min()), float(xs_.max() + 1))
        caixas.append(dict(x0=x0, x1=x1, y0=float(ys.min()), y1=float(ys.max() + 1),
                           txt=f"FUNDAMENTAL: {ys.max() - ys.min() + 1} px de altura × {x1 - x0:.1f} px (x {x0:.1f} a {x1:.1f})"))
    rows = [lin([rot(sobre(rgba(p), (255, 255, 255)), n) for n, p, _ in itens] + [rot(sobre(rgba(p), (24, 24, 24)), n) for n, p, _ in itens])]
    for bg in ((255, 255, 255), (24, 24, 24)):
        rows.append(lin([rot(amp(sobre(rgba(p), bg), 4), f"{n} — 4×") for n, p, _ in itens]))
    # só a fumaça + marca, com a caixa e as bordas
    r = []
    for (n, p, cm), c in zip(itens, caixas):
        if cm is None:
            lay = np.dstack([np.broadcast_to(d["C"], (128, 128, 3)), np.clip(d["Ab"], 0, 1)[..., None] * 255])
            img = sobre(lay, (255, 255, 255)); img[~d["valido"]] = (150, 150, 150)
        else:
            mw = np.load(cm); Ab = np.clip(Fen * (1 - mw) + f * mw, 0, 1)
            img = sobre(np.dstack([np.broadcast_to(d["C"], (128, 128, 3)), Ab[..., None] * 255]), (255, 255, 255))
        s = 4; pad = 24
        can = Image.new("RGB", (128 * s + 2 * pad, 128 * s + 2 * pad), (235, 235, 235))
        can.paste(Image.fromarray(amp(img, s)), (pad, pad)); dr = ImageDraw.Draw(can)
        dr.rectangle([pad - 1, pad - 1, pad + 128 * s, pad + 128 * s], outline=(0, 0, 0), width=1)        # borda da textura
        dr.rectangle([pad + c["x0"] * s, pad + c["y0"] * s, pad + c["x1"] * s, pad + c["y1"] * s], outline=(220, 0, 160), width=2)
        dr.text((4, 4), c["txt"], fill=(0, 0, 0), font=FT)
        r.append(rot(np.array(can), f"{n} — fumaça + marca, 4× (cinza no EN = texto/brilho; preto = borda da textura; magenta = palavra de fundo)"))
    rows += [r[0], lin(r[1:])]
    Image.fromarray(col(rows)).save(F / "ORN102_marca_fundamental.png")
    print("ok", [c["txt"] for c in caixas])


if __name__ == "__main__":
    main()
