#!/usr/bin/env python3
"""Folha do teste de distância entre as linhas das marcas (vão de 1 px entre letras): EN | PT atual (teste 1 px) | −2 px | −3 px,
ORN102 e ORN103: 1×, 4× (claro e escuro), fumaça + marca com caixas, e recorte 8× do acento de MÉDIO junto de ENSINO.
  build/venv/bin/python folhas_entrelinha.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import aluna_en as M
from folhas_aluna_en import rgba, sobre, amp, rot, lin, col, cinza
from folhas_rodada8 import painel

OUT = Path(__file__).resolve().parent.parent
N = OUT / "candidatas/d2/records/aluna_en"; E = N / "espacamento"; L = N / "entrelinha"; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
PAL = {102: ["FUNDA", "MENTAL"], 103: ["ENSINO", "MÉDIO"]}


def main():
    v = json.load(open(N / "validacao_EN.json")); med = json.load(open(L / "medidas_entrelinha.json"))
    rows = []
    for k in (102, 103):
        itens = [("EN", M.EN / f"image_ornament__ORN{k}.gim.png", None),
                 ("PT atual (vão 1 px, linhas 14,5 px)", E / f"ORN{k}_marca_vao1px_ornament.png", E / f"camada_marca_{k}_vao1px.npy"),
                 ("variante −2 px (linhas 12,5 px)", L / f"ORN{k}_entrelinha_A_menos2px_ornament.png", L / f"camada_marca_{k}_A.npy"),
                 ("variante −3 px (linhas 11,5 px)", L / f"ORN{k}_entrelinha_B_menos3px_ornament.png", L / f"camada_marca_{k}_B.npy")]
        curto = ["EN", "atual", "−2 px", "−3 px"]
        rows.append(lin([rot(sobre(rgba(p), (255, 255, 255)), f"{k} {c}") for (_, p, _), c in zip(itens, curto)] +
                        [rot(sobre(rgba(p), (24, 24, 24)), "") for _, p, _ in itens]))
        for bg in ((255, 255, 255), (24, 24, 24)):
            rows.append(lin([rot(amp(sobre(rgba(p), bg), 4), f"ORN{k} — {n} — 4×") for n, p, _ in itens]))
        rows.append(lin([rot(painel(k, np.load(cm), True, v, PAL[k]), f"ORN{k} — {n} — fumaça + marca, 4×") for n, _, cm in itens[1:]]))
        if k == 103:   # o acento de MÉDIO perto de ENSINO (máscara da marca, 8×)
            rows.append(lin([rot(amp(cinza(np.load(cm))[50:80, 20:70], 8), f"{n} — máscara, acento de MÉDIO (8×)") for n, _, cm in itens[1:]]))
    t = [f"Vão entre letras = 1 px em todas · versal {med['A']['versal_px']} px nas três (limite = largura: MENTAL {med['teste_1px']['largura_max_px']} px "
         f"de {med['teste_1px']['limite_largura_px']} px úteis) → aproximar as linhas não libera tamanho sem esticar"]
    t.append(f"PT atual: entre linhas {med['teste_1px']['entre_linhas_px']} px · ENSINO → acento de MÉDIO {med['teste_1px']['vao_ate_acento_px']} px")
    for nm in ("A", "B"):
        r = med[nm]
        t.append(f"variante −{r['reducao_px']:.0f} px: entre linhas {r['entre_linhas_px']} px · ENSINO → acento {r['vao_ensino_ate_acento_px']} px · topos {r['topos'][0]} / {r['topos'][1]}"
                 f" · ORN102 FUNDA {r['102']['palavras']['FUNDA']} / MENTAL {r['102']['palavras']['MENTAL']} px (margens {r['102']['margens'][0]}/{r['102']['margens'][1]})"
                 f" · ORN103 ENSINO {r['103']['palavras']['ENSINO']} / MÉDIO {r['103']['palavras']['MÉDIO']} px (margens {r['103']['margens'][0]}/{r['103']['margens'][1]})")
    im = Image.new("RGB", (1700, 20 * len(t) + 8), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 20 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "ORN102_103_marcas_entrelinha_2px_3px.png")


if __name__ == "__main__":
    main()
