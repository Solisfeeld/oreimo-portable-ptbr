#!/usr/bin/env python3
"""Folha da marca d'água ENSINO / MÉDIO do ORN103 (rodada 7) padronizada com a FUNDAMENTAL aprovada do ORN102.
  folhas/ORN103_marca_padronizada.png — 102 (referência) | 103 atual | 103 nova: card 1× e 4× (claro e escuro) + só a fumaça
  com a marca a 4×, com a caixa de cada palavra de fundo e as medidas (altura, espessura medida na máscara, peso, espaço)
  build/venv/bin/python folhas_marca_103.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import aluna_en as M
from folhas_aluna_en import rgba, sobre, amp, rot, lin, col

OUT = Path(__file__).resolve().parent.parent
N = OUT / "candidatas/d2/records/aluna_en"; R6 = N / "_rodada6_102_marca1px"; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def haste_mascara(mw, y0, y1):
    """espessura das hastes verticais da máscara (mediana da soma da cobertura em cada traço horizontal), px"""
    out = []
    for row in mw[int(y0) + 3:int(y1) - 3]:
        m = row > 0.5; i = 0
        while i < 128:
            if m[i]:
                j = i
                while j < 128 and m[j]:
                    j += 1
                s = float(row[max(0, i - 1):min(128, j + 1)].sum())
                if 1.5 < s < 6:
                    out.append(s)
                i = j
            else:
                i += 1
    return round(float(np.median(out)), 2)


def palavras(mw):
    """faixas verticais (topo, base) e caixa x de cada palavra da máscara"""
    rows = np.where((mw > 0.5).any(1))[0]; f = []; a = b = rows[0]
    for y in rows[1:]:
        if y > b + 2:
            f.append((a, b)); a = y
        b = y
    f.append((a, b))
    out = []
    for a, b in f:
        if b - a < 8:
            continue
        xs = np.where((mw[a:b + 1] > 0.5).any(0))[0]
        out.append(dict(y0=int(a), y1=int(b) + 1, x0=int(xs.min()), x1=int(xs.max()) + 1, haste=haste_mascara(mw, a, b + 1)))
    return out


def main():
    med = json.load(open(N / "medidas.json")); med6 = json.load(open(R6 / "medidas.json"))
    v = json.load(open(N / "validacao_EN.json"))
    itens = [("ORN102 — FUNDAMENTAL (referência aprovada)", 102, N / "ORN102_ornament.png", N / "camada_marca_102.npy", med["102"]["marca_dagua"], False),
             ("ORN103 — marca atual", 103, R6 / "ORN103_ornament.png", R6 / "camada_marca_103.npy", med6["103"]["marca_dagua"], True),
             ("ORN103 — NOVA (padrão FUNDAMENTAL)", 103, N / "ORN103_ornament.png", N / "camada_marca_103.npy", med["103"]["marca_dagua"], True)]
    rows = [lin([rot(sobre(rgba(p), bg), n.split(" — ")[0] + (" atual" if "atual" in n else " nova" if "NOVA" in n else " ref.")) for n, _, p, _, _, _ in itens
                 for bg in ((255, 255, 255),)] + [rot(sobre(rgba(p), (24, 24, 24)), "") for _, _, p, _, _, _ in itens])]
    for bg in ((255, 255, 255), (24, 24, 24)):
        rows.append(lin([rot(amp(sobre(rgba(p), bg), 4), f"{n} — 4×") for n, _, p, _, _, _ in itens]))
    r = []; resumo = []
    for n, k, p, cm, info, vaz in itens:
        d = M.decompor(k); Fen = np.load(N / f"spray_EN{k}.npy"); f = v[str(k)]["marca_EN"]["alfa_constante_letras"] / 255
        mw = np.load(cm)
        letra = np.minimum(f, 0.5 * np.clip(Fen, 0, 1)) if vaz else f
        Ab = np.clip(Fen * (1 - mw) + letra * mw, 0, 1)
        img = sobre(np.dstack([np.broadcast_to(d["C"], (128, 128, 3)), Ab[..., None] * 255]), (255, 255, 255))
        s = 4; pad = 24
        can = Image.new("RGB", (128 * s + 2 * pad, 128 * s + 2 * pad + 22 * 3), (235, 235, 235))
        can.paste(Image.fromarray(amp(img, s)), (pad, pad)); dr = ImageDraw.Draw(can)
        dr.rectangle([pad - 1, pad - 1, pad + 128 * s, pad + 128 * s], outline=(0, 0, 0), width=1)
        txt = []
        for w in palavras(mw):
            dr.rectangle([pad + w["x0"] * s, pad + w["y0"] * s, pad + w["x1"] * s, pad + w["y1"] * s], outline=(220, 0, 160), width=2)
            txt.append(f"{w['y1'] - w['y0']} px alt. × {w['x1'] - w['x0']} px (x {w['x0']}–{w['x1']}) · haste {w['haste']} px")
        txt.append(f"versal {info.get('versal_px')} px · peso {info.get('peso')} · wdth {info.get('largura_wdth')} · espaço {info.get('espaco_entre_letras', '—')}")
        for i, t in enumerate(txt):
            dr.text((4, pad + 128 * s + 4 + 16 * i), t, fill=(0, 0, 0), font=FT)
        r.append(rot(np.array(can), f"{n} — fumaça + marca, 4× (magenta = palavra de fundo; preto = borda da textura)"))
        resumo.append((n, txt))
    rows.append(lin(r))
    Image.fromarray(col(rows)).save(F / "ORN103_marca_padronizada.png")
    for n, t in resumo:
        print(n, "|", " ; ".join(t))


if __name__ == "__main__":
    main()
