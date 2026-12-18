#!/usr/bin/env python3
"""Folha: ICON0 D1 — cedilha original e corpo das letras mais alto. 1. versão anterior (cedilha correta, a 1 px) | 2. versão
errada (cedilha esticada) | 3. nova (cedilha original, corpo mais alto): INSTALAÇÃO a 16×, ícone 144×80 e medidas.
  build/venv/bin/python folhas_icon0_corpo.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col
from folhas_icon0_peso import mede

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
H = OUT / "candidatas/_HISTORICO_ICON0"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def main():
    itens = [("1. anterior — cedilha correta (1 px do traço)", H / "ICON0_figma_cedilha_1px.png", H / "cobertura_ICON0_figma_cedilha_1px.npy"),
             ("2. ERRADA — cedilha esticada", H / "ICON0_figma_cedilha_esticada_ERRADA.png", H / "cobertura_ICON0_figma_cedilha_esticada_ERRADA.npy"),
             ("3. NOVA — cedilha original, corpo das letras mais alto", OUT / "candidatas/d1/ICON0.PNG", OUT / "candidatas/d1/cobertura_ICON0_figma.npy")]
    rows = []
    for n, p, c in itens:
        a = np.array(Image.open(p).convert("RGB"))
        z = Image.fromarray(amp(a[60:80, 66:136], 16)); d = ImageDraw.Draw(z)
        d.line([(0, 18 * 16), (70 * 16, 18 * 16)], fill=(255, 140, 0), width=2)              # topo do traço (y 78)
        rows.append(rot(np.array(z), f"{n} — INSTALAÇÃO, 16× (laranja = topo do traço verde, y 78)"))
    nova = np.array(Image.open(itens[2][1]).convert("RGB"))
    rows.append(lin([rot(nova, "3. NOVA — 144×80 (1×)"), rot(amp(nova, 4), "3. NOVA — 4×")]))
    m = json.load(open(OUT / "candidatas/d1/medidas_ICON0.json")); ac = m["altura_do_corpo"]
    ms = [mede(np.load(c)) for _, _, c in itens]
    t = [f"Altura do corpo das letras (topo das versais → linha de base, medida em alta resolução): antes {ac['corpo_antes_px']} px → agora {ac['corpo_depois_px']} px "
         f"(topo das versais fixo; a cedilha original desceu {ac['deslocamento_cedilha_px']} px com a base do C, sem mudar de tamanho)",
         f"Na grade de 144×80: versais nas linhas {ms[0]['versais_y'][0]}–{ms[0]['versais_y'][1]} ({ms[0]['altura']} linhas) → {ms[2]['versais_y'][0]}–{ms[2]['versais_y'][1]} ({ms[2]['altura']} linhas)",
         f"Espessura (kanas JP 2,10 / 1,99): anterior haste {ms[0]['haste']} / barra {ms[0]['barra']} · nova haste {ms[2]['haste']} / barra {ms[2]['barra']}",
         f"Cedilha da nova: termina na linha 77 → 0 px até o traço (y 78); linha 78 sem tinta do texto · traço = JP: {m['traco_igual_JP']}",
         f"Horizontal: x {ms[2]['solida_x'][0]}–{ms[2]['solida_x'][1]} (igual) · centro {ms[2]['centro']} · espaçamento igual · acentos iguais · fora da faixa da legenda: {m['px_alterados_fora_da_faixa']} px alterados"]
    im = Image.new("RGB", (1500, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D1_ICON0_corpo_mais_alto.png")
    print("\n".join(t))


if __name__ == "__main__":
    main()
