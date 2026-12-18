#!/usr/bin/env python3
"""Folha do teste de espaçamento das marcas d'água (vão real 2 px × 1 px) — EN | PT atual (aprovada B) | 2 px | 1 px, nos
ORN102 e ORN103: 1×, 4× (claro e escuro) e só a fumaça com a marca a 4×, com caixas e medidas.
  build/venv/bin/python folhas_espacamento.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import aluna_en as M
from folhas_aluna_en import rgba, sobre, amp, rot, lin, col
from folhas_rodada8 import painel

OUT = Path(__file__).resolve().parent.parent
N = OUT / "candidatas/d2/records/aluna_en"; E = N / "espacamento"; S = N / "margens"; F = OUT / "folhas"; R = OUT / "candidatas/d2/records"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
PAL = {102: ["FUNDA", "MENTAL"], 103: ["ENSINO", "MÉDIO"]}


def main():
    v = json.load(open(N / "validacao_EN.json")); med = json.load(open(E / "medidas_espacamento.json"))
    rows = []
    for k in (102, 103):
        itens = [("EN", M.EN / f"image_ornament__ORN{k}.gim.png", None),
                 ("PT atual (aprovada, 2 px de margem)", R / f"ORN{k}_ornament.png", S / f"camada_marca_{k}_B.npy"),
                 ("teste — vão 2 px", E / f"ORN{k}_marca_vao2px_ornament.png", E / f"camada_marca_{k}_vao2px.npy"),
                 ("teste — vão 1 px", E / f"ORN{k}_marca_vao1px_ornament.png", E / f"camada_marca_{k}_vao1px.npy")]
        rows.append(lin([rot(sobre(rgba(p), bg), f"{k} {n.split(' (')[0].replace('teste — ', '')}") for n, p, _ in itens for bg in ((255, 255, 255),)] +
                        [rot(sobre(rgba(p), (24, 24, 24)), "") for _, p, _ in itens]))
        for bg in ((255, 255, 255), (24, 24, 24)):
            rows.append(lin([rot(amp(sobre(rgba(p), bg), 4), f"ORN{k} — {n} — 4×") for n, p, _ in itens]))
        rows.append(lin([rot(painel(k, np.load(cm), True, v, PAL[k]), f"ORN{k} — {n} — fumaça + marca, 4×") for n, _, cm in itens[1:]]))
    t = [f"PT atual (aprovada B): versal 27,73 px · vãos reais entre letras 2,5–6 px (mediana ≈ 5,3) · entre linhas 13,0 px"]
    for g in ("vao_2px", "vao_1px"):
        r = med[g]
        t.append(f"{g.replace('vao_', 'vão ')}: versal {r['versal_px']} px ({r['aumento_pct']:+.1f} %) · haste {r['haste_px']} px · topos {r['topos'][0]} / {r['topos'][1]} · "
                 f"entre linhas (base da 1ª → topo da 2ª) {r['entre_linhas_px']} px")
        for k in ("102", "103"):
            q = r[k]
            t.append(f"    ORN{k}: " + " · ".join(f"{p} {d['largura']} px (vãos {sorted(set(d['vaos_reais']))})" for p, d in q["palavras"].items()) +
                     f" · margens {q['margens'][0]} / {q['margens'][1]} px")
    im = Image.new("RGB", (1500, 20 * len(t) + 8), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 20 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "ORN102_103_marcas_espacamento_2px_1px.png")


if __name__ == "__main__":
    main()
