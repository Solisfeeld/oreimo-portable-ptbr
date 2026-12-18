#!/usr/bin/env python3
"""Folha da candidata experimental ORN102 "FUNDA / MENTAL" (marca d'água em duas linhas, padrão ENSINO / MÉDIO).
  folhas/ORN102_FUNDA_MENTAL_experimental.png — ORN102 rodada 4 (uma linha, antes das mudanças de tamanho/margens) |
  ORN102 rodada 6 (uma linha, atual) | ORN103 ENSINO / MÉDIO (referência) | NOVA FUNDA / MENTAL: 1× e 4× (claro e escuro)
  + só a fumaça com a marca a 4×, com caixas e medidas
  build/venv/bin/python folhas_funda_mental.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import aluna_en as M
from folhas_aluna_en import rgba, sobre, amp, rot, lin, col
from folhas_marca_103 import palavras

OUT = Path(__file__).resolve().parent.parent
N = OUT / "candidatas/d2/records/aluna_en"; X = N / "experimental"; R4 = N / "_rodada4_meio_termo"; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def main():
    v = json.load(open(N / "validacao_EN.json")); med = json.load(open(N / "medidas.json"))
    itens = [("ORN102 rodada 4 — FUNDAMENTAL (antes de tamanho/margens)", 102, R4 / "ORN102_ornament.png", R4 / "camada_marca_102.npy", False),
             ("ORN102 rodada 6 — FUNDAMENTAL (atual)", 102, N / "ORN102_ornament.png", N / "camada_marca_102.npy", False),
             ("ORN103 — ENSINO / MÉDIO (referência)", 103, N / "ORN103_ornament.png", N / "camada_marca_103.npy", True),
             ("ORN102 NOVA — FUNDA / MENTAL (experimental)", 102, X / "ORN102_FUNDA_MENTAL_ornament.png", X / "camada_marca_102_FUNDA_MENTAL.npy", True)]
    curto = ["102 r4", "102 r6", "103 ref.", "102 FUNDA/MENTAL"]
    rows = [lin([rot(sobre(rgba(p), (255, 255, 255)), c) for (_, _, p, _, _), c in zip(itens, curto)] +
                [rot(sobre(rgba(p), (24, 24, 24)), c) for (_, _, p, _, _), c in zip(itens, curto)])]
    for bg in ((255, 255, 255), (24, 24, 24)):
        rows.append(lin([rot(amp(sobre(rgba(p), bg), 4), f"{n} — 4×") for n, _, p, _, _ in itens]))
    r = []; resumo = []
    for n, k, p, cm, vaz in itens:
        d = M.decompor(k); Fen = np.load(N / f"spray_EN{k}.npy"); f = v[str(k)]["marca_EN"]["alfa_constante_letras"] / 255
        mw = np.load(cm); letra = np.minimum(f, 0.5 * np.clip(Fen, 0, 1)) if vaz else f
        Ab = np.clip(Fen * (1 - mw) + letra * mw, 0, 1)
        img = sobre(np.dstack([np.broadcast_to(d["C"], (128, 128, 3)), Ab[..., None] * 255]), (255, 255, 255))
        s = 3; pad = 18
        can = Image.new("RGB", (128 * s + 2 * pad, 128 * s + 2 * pad + 18 * 3), (235, 235, 235))
        can.paste(Image.fromarray(amp(img, s)), (pad, pad)); dr = ImageDraw.Draw(can)
        dr.rectangle([pad - 1, pad - 1, pad + 128 * s, pad + 128 * s], outline=(0, 0, 0), width=1)
        txt = []
        for w in palavras(mw):
            dr.rectangle([pad + w["x0"] * s, pad + w["y0"] * s, pad + w["x1"] * s, pad + w["y1"] * s], outline=(220, 0, 160), width=2)
            txt.append(f"y {w['y0']}–{w['y1']} ({w['y1'] - w['y0']} px) · x {w['x0']}–{w['x1']} ({w['x1'] - w['x0']} px) · haste {w['haste']} px")
        for i, t in enumerate(txt):
            dr.text((4, pad + 128 * s + 4 + 16 * i), t, fill=(0, 0, 0), font=FT)
        r.append(rot(np.array(can), f"{n} — fumaça + marca, 3×"))
        resumo.append((n, txt))
    rows.append(lin(r))
    Image.fromarray(col(rows)).save(F / "ORN102_FUNDA_MENTAL_experimental.png")
    for n, t in resumo:
        print(n, "|", " ; ".join(t))
    # a experimental só difere da candidata atual nas áreas das marcas (texto principal, spray e brilho iguais)
    a6, ax = rgba(N / "ORN102_ornament.png"), rgba(X / "ORN102_FUNDA_MENTAL_ornament.png")
    marcas = (np.load(N / "camada_marca_102.npy") > 0.002) | (np.load(X / "camada_marca_102_FUNDA_MENTAL.npy") > 0.002)
    fora = ~cv2.dilate(marcas.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    print("fora das áreas das marcas: px com diferença > 2 (só quantização) =", int((np.abs(a6 - ax).max(-1) > 2)[fora].sum()), "de", int(fora.sum()))


if __name__ == "__main__":
    main()
