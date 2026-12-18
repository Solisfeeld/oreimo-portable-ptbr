#!/usr/bin/env python3
"""Folha do ICON0 do Disco 1: JP | EN | candidata anterior (INSTALL DATA) | nova (DADOS DE INSTALAÇÃO) — 1× e 6×, e a nova a 6×
com guias (margens esquerda/direita, centro do traço, linhas livres até o traço).  build/venv/bin/python folhas_icon0.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def main():
    itens = [("JP original", ROOT / "build/extraido/disco1_jp/ICON0.PNG"), ("EN original", ROOT / "build/extraido/disco1_en/ICON0.PNG"),
             ("candidata anterior (INSTALL DATA)", OUT / "candidatas/_HISTORICO_ICON0/ICON0_INSTALL_DATA.png"),
             ("NOVA — DADOS DE INSTALAÇÃO", OUT / "candidatas/d1/ICON0.PNG")]
    im = {n: np.array(Image.open(p).convert("RGB")) for n, p in itens}
    rows = [lin([rot(im[n], n.split(" (")[0].split(" —")[0]) for n, _ in itens]),
            lin([rot(amp(im[n], 4), f"{n} — 4×") for n, _ in itens[:2]]), lin([rot(amp(im[n], 4), f"{n} — 4×") for n, _ in itens[2:]])]
    m = json.load(open(OUT / "candidatas/d1/medidas_ICON0.json"))
    s = 8; g = Image.fromarray(amp(im[itens[3][0]], s)); dr = ImageDraw.Draw(g)
    x0, x1 = m["tinta_x"]; y0, y1 = m["tinta_y"]
    dr.rectangle([x0 * s, y0 * s, (x1 + 1) * s - 1, (y1 + 1) * s - 1], outline=(220, 0, 160), width=2)
    dr.line([(72 * s, 56 * s), (72 * s, 80 * s)], fill=(0, 90, 255), width=2)
    dr.line([(0, 78 * s), (144 * s, 78 * s)], fill=(255, 140, 0), width=1)
    rows.append(rot(np.array(g), "NOVA — 8× · magenta = caixa da tinta · azul = centro do traço (x 72) · laranja = topo do traço (y 78)"))
    t = [f"Fonte: {m['fonte']} · versal {m['versal_px']} px · espaço entre letras {m['espaco_entre_letras_px']} px · cor do EN (0, 113, 48)",
         f"Tinta: x {x0}–{x1}, y {y0}–{y1} · margem esquerda {m['margem_esquerda_px']} px · margem direita {m['margem_direita_px']} px · "
         f"centro do texto x {m['centro_texto_x']} (traço: x {m['centro_traco_x']})",
         f"Distância até o traço: {m['linhas_livres_ate_o_traco']} linha livre (y 77) · traço y 78–79 igual ao JP: {m['traco_igual_JP']} · "
         f"pixels alterados fora da faixa da legenda: {m['px_alterados_fora_da_faixa_da_legenda']}",
         "Candidata anterior (INSTALL DATA): tinta x 16–126 (margens 16/17 px) — o I inicial é o traço estreito do EN (2–3 px), sem corte em pixel; descartada por estar em inglês."]
    tx = Image.new("RGB", (1300, 22 * len(t) + 6), (255, 255, 255)); d2 = ImageDraw.Draw(tx)
    for i, x in enumerate(t):
        d2.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(tx))
    Image.fromarray(col(rows)).save(F / "D1_ICON0_dados_de_instalacao.png")


if __name__ == "__main__":
    main()
