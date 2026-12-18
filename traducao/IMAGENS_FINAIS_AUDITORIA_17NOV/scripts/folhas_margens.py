#!/usr/bin/env python3
"""Folha das marcas d'água com margens controladas: ORN102 e ORN103, versão A (3 px), B (2 px) e C (1 px) — 1×, 4× e fumaça com
caixas e medidas (tamanho comum por versão).  build/venv/bin/python folhas_margens.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import rgba, sobre, amp, rot, lin, col
from folhas_rodada8 import painel

OUT = Path(__file__).resolve().parent.parent
N = OUT / "candidatas/d2/records/aluna_en"; S = N / "margens"; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def main():
    v = json.load(open(N / "validacao_EN.json")); med = json.load(open(S / "medidas_margens.json"))
    itens = [(f"ORN{k} — versão {ver} ({int(med[ver]['margem_pedida_px'])} px)", k, ver) for k in (102, 103) for ver in ("A", "B", "C")]
    arq = lambda k, ver: S / f"ORN{k}_{ver}_margem{int(med[ver]['margem_pedida_px'])}px_ornament.png"
    rows = [lin([rot(sobre(rgba(arq(k, ver)), bg), f"{k} {ver}") for _, k, ver in itens for bg in ((255, 255, 255),)] +
                [rot(sobre(rgba(arq(k, ver)), (24, 24, 24)), f"{k} {ver}") for _, k, ver in itens])]
    for bg in ((255, 255, 255), (24, 24, 24)):
        rows.append(lin([rot(amp(sobre(rgba(arq(k, ver)), bg), 4), f"{n} — 4×") for n, k, ver in itens]))
    pal = {102: ["FUNDA", "MENTAL"], 103: ["ENSINO", "MÉDIO"]}
    rows.append(lin([rot(painel(k, np.load(S / f"camada_marca_{k}_{ver}.npy"), True, v, pal[k]), f"{n} — fumaça + marca, 4×") for n, k, ver in itens]))
    t = []
    for ver in ("A", "B", "C"):
        r = med[ver]
        t.append(f"versão {ver}: margem {r['margem_pedida_px']:.0f} px · tamanho comum: versal {r['versal_px']} px · espaço entre letras {r['espaco_entre_letras']} · "
                 f"topos {r['topos'][0]} / {r['topos'][1]} · entrelinha (base da 1ª → topo da 2ª) {r['entrelinha_base1_topo2_px']} px")
        for k in ("102", "103"):
            q = r[k]
            t.append(f"    ORN{k}: " + " · ".join(f"{p['palavra']} {p['largura']} px (x {p['x'][0]}–{p['x'][1]})" for p in q["palavras"]) +
                     f" · margens efetivas {q['margem_efetiva_px']['esquerda']} / {q['margem_efetiva_px']['direita']} px · haste {q['haste_px']} px")
    im = Image.new("RGB", (1500, 20 * len(t) + 8), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 20 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "ORN102_103_marcas_margens_A3_B2_C1.png")


if __name__ == "__main__":
    main()
