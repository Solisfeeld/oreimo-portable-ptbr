#!/usr/bin/env python3
"""Folha do ajuste de peso do ICON0 D1: kanas JP × Figma (peso original) × candidata ajustada — 1×, 8× e só a legenda a 12×,
com as espessuras medidas (haste / barra efetivas, cobertura somada nas corridas ≥ 0,5 + bordas), altura das versais,
posição e centro.  build/venv/bin/python folhas_icon0_peso.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
H = OUT / "candidatas/_HISTORICO_ICON0"


def corridas(c, eixo):
    A = c if eixo == 1 else c.T; out = []
    for r in A:
        m = r >= 0.5; i = 0; n = len(r)
        while i < n:
            if m[i]:
                j = i
                while j < n and m[j]:
                    j += 1
                if j - i <= 5:
                    out.append(r[i:j].sum() + (r[i - 1] if i > 0 else 0) + (r[j] if j < n else 0))
                i = j
            else:
                i += 1
    return float(np.median(out))


def mede(c, y0=62, y1=78):
    s = c[y0:y1]; lin_ = (c >= 0.5).sum(1); corpo = np.where(lin_ >= 0.15 * lin_.max())[0]; xs = np.where((c >= 0.5).any(0))[0]
    return dict(haste=round(corridas(s, 1), 2), barra=round(corridas(s, 0), 2), versais_y=[int(corpo.min()), int(corpo.max())],
                altura=int(corpo.max() - corpo.min() + 1), solida_x=[int(xs.min()), int(xs.max())], centro=round((xs.min() + xs.max() + 1) / 2, 2))


def main():
    jp = np.array(Image.open(ROOT / "build/extraido/disco1_jp/ICON0.PNG").convert("RGB"))
    orig = np.array(Image.open(H / "ICON0_figma_peso_original.png").convert("RGB"))
    nova = np.array(Image.open(OUT / "candidatas/d1/ICON0.PNG").convert("RGB"))
    b = jp.astype(float)[63:78]; lum = b.mean(-1); cj = np.zeros(jp.shape[:2]); cj[63:78] = np.clip((255 - lum) / (255 - lum.min()), 0, 1)
    co = np.load(H / "cobertura_ICON0_figma_peso_original.npy"); cn = np.load(OUT / "candidatas/d1/cobertura_ICON0_figma.npy")
    mj, mo, mn = mede(cj, 63, 78), mede(co), mede(cn)
    itens = [("1. kanas JP originais", jp, mj), ("2. Figma (peso original)", orig, mo), ("3. candidata ajustada", nova, mn)]
    rows = [lin([rot(a, n) for n, a, _ in itens]),
            lin([rot(amp(a, 4), f"{n} — 4×") for n, a, _ in itens[:2]]), lin([rot(amp(itens[2][1], 4), f"{itens[2][0]} — 4×")])]
    rows.append(col([rot(amp(a[58:80], 10), f"{n} — legenda, 10×") for n, a, _ in itens]))
    t = ["Espessura efetiva do traço (cobertura somada nas corridas ≥ 0,5, com as bordas antisserrilhadas; px da textura):"]
    for n, _, m in itens:
        t.append(f"{n}: haste {m['haste']} · barra {m['barra']} · versais y {m['versais_y'][0]}–{m['versais_y'][1]} ({m['altura']} linhas) · "
                 f"tinta sólida x {m['solida_x'][0]}–{m['solida_x'][1]} · centro {m['centro']}")
    t.append("Ajuste: hastes recuam 0,145 px por lado (horizontal) e barras 0,125 px (vertical), por dentro; topo das versais e linha de base intactos.")
    t.append("Logotipo, fundo, cores e traço verde = JP (0 px alterados fora da faixa da legenda).")
    im = Image.new("RGB", (1500, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D1_ICON0_peso_kanas.png")
    print(json.dumps(dict(kanas=mj, figma_original=mo, ajustada=mn), ensure_ascii=False))


if __name__ == "__main__":
    main()
