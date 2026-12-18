#!/usr/bin/env python3
"""Etapa gráfica (13/11): prévia da uniformização do tamanho de fonte dos 7 carimbos dourados (2×, fundo xadrez).

  python3 previa_fonte_carimbos.py SAIDA.png
Colunas: JP original | PT anterior | opção A (todas em 31) | opção B (todas em 38; "Nem pensar!!" em 31).
As duas opções usam o balão limpo v9 e o nome na opção P2 nas explosões.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
F = "/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"
FN, FT = ImageFont.truetype(F, 20), ImageFont.truetype(F, 26)
for f in (FN, FT):
    f.set_variation_by_axes([600])
ANT = {1: 31, 2: 48, 3: 42, 4: 47, 5: 48, 6: 47, 7: 38}
FR = {1: "Nem pensar!!", 2: "Hã!?", 3: "Joga fora", 4: "O quê?", 5: "Eu!?", 6: "Idiota!!", 7: "É verdade!"}


def xad(im, t=4):
    a = np.array(im.convert("RGBA")).astype(float)
    yy, xx = np.indices(a.shape[:2])
    c = np.where((((yy // t) + (xx // t)) % 2)[..., None] == 0, 205, 170)
    al = a[..., 3:] / 255
    return Image.fromarray((a[..., :3] * al + c * (1 - al)).astype(np.uint8))


def main(saida):
    R = E / "RECURSOS_CORRIGIDOS/imagens"
    cols = [("JP original", lambda k: E / f"_trabalho/png/d2/jp/image_main__s2_t00{k}.gim.png", lambda k: ""),
            ("PT anterior", lambda k: E / f"_trabalho/png/d2/pt/image_main__s2_t00{k}.gim.png", lambda k: f"tamanho {ANT[k]}"),
            ("Opção A — todas em 31", lambda k: R / f"d1d2_s2_t00{k}_v9A_r4.png", lambda k: "tamanho 31"),
            ("Opção B — 38 (1 exceção)", lambda k: R / f"d1d2_s2_t00{k}_v9B_r4.png", lambda k: "tamanho 31 (não cabe em 38)" if k == 1 else "tamanho 38")]
    S = 2
    W, H = 256 * S + 16, 128 * S + 34
    im = Image.new("RGB", (W * 4 + 30, 110 + H * 7), "white")
    d = ImageDraw.Draw(im)
    d.text((20, 10), "Carimbos dourados s2_t001–007 — tamanho de fonte uniforme (nome 'Kyousuke' = 26 em todos, antes e depois)", fill="black", font=FT)
    for c, (rot, _, _) in enumerate(cols):
        d.text((20 + c * W, 56), rot, fill=(20, 20, 20), font=FT)
    for r, k in enumerate(range(1, 8)):
        for c, (_, arq, leg) in enumerate(cols):
            x, y = 20 + c * W, 100 + r * H
            im.paste(xad(Image.open(arq(k))).resize((256 * S, 128 * S), Image.NEAREST), (x, y))
            d.text((x + 2, y + 128 * S + 2), (f"s2_t00{k} “{FR[k]}” " if c == 1 else "") + leg(k), fill=(60, 60, 60), font=FN)
    im.save(saida); print(saida, im.size)


if __name__ == "__main__":
    main(sys.argv[1])
