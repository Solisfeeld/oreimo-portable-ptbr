#!/usr/bin/env python3
"""Folha (20/11): tt_cesa APROVADA ("feita pelo projeto Solisfeeld.") × NOVA ("realizada pela equipe Solisfeeld.") — tela inteira 2×
e zoom 4× das três primeiras linhas do texto, com a linha alterada destacada. Saída: folhas/tt_cesa_equipe_aprovada_x_nova.png
  build/venv/bin/python folhas_tt_cesa_equipe.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT = Path(__file__).resolve().parent.parent
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
A = OUT / "candidatas/_HISTORICO_TTCESA/tt_cesa_PT_APROVADA_endereco_1_linha_feita_pelo_projeto.png"; N = OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png"


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (40, 40, 40, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def main():
    a = np.array(Image.open(A).convert("RGBA")); n = np.array(Image.open(N).convert("RGBA")); dif = (a != n).any(-1); ys, xs = np.where(dif)
    cx = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))
    cols = []
    for nome, p in (("APROVADA — \"feita pelo projeto Solisfeeld.\"", A), ("NOVA — \"realizada pela equipe Solisfeeld.\"", N)):
        im = sobre(p); cheia = im.resize((1024, 544), Image.NEAREST); d = ImageDraw.Draw(cheia)
        d.rectangle([cx[0] * 2 - 4, cx[1] * 2 - 4, cx[2] * 2 + 5, cx[3] * 2 + 5], outline=(0, 120, 255), width=2)
        z = im.crop((62, 50, 418, 118)).resize((356 * 4, 68 * 4), Image.NEAREST); dz = ImageDraw.Draw(z)
        dz.rectangle([(cx[0] - 62) * 4 - 6, (cx[1] - 50) * 4 - 6, (cx[2] - 62) * 4 + 9, (cx[3] - 50) * 4 + 9], outline=(0, 120, 255), width=3)
        col = Image.new("RGB", (1424, 24 + 544 + 30 + z.size[1]), "white")
        col.paste(rot(nome + " — tela inteira 2×", 1424, FB), (0, 0)); col.paste(cheia, (0, 24))
        col.paste(rot("zoom 4× das 3 primeiras linhas (azul = linha alterada)", 1424), (0, 572)); col.paste(z, (0, 598)); cols.append(col)
    W = sum(c.size[0] for c in cols) + 24; H = cols[0].size[1]
    folha = Image.new("RGB", (W, H + 110), "white"); folha.paste(cols[0], (0, 0)); folha.paste(cols[1], (cols[0].size[0] + 24, 0))
    d = ImageDraw.Draw(folha)
    for k, t in enumerate(["Frase completa: \"Esta é uma tradução de fã, gratuita e sem / fins lucrativos, para o português brasileiro, / realizada pela equipe Solisfeeld.\"",
                           f"Pixels diferentes da aprovada: {int(dif.sum())}, só na 3ª linha do texto (x {cx[0]}–{cx[2]}, y {cx[1]}–{cx[3]}); quebras de linha, fonte, corpo (16,75 px), "
                           "peso, cor, espaçamento e posições idênticos; nada fora dessa linha mudou. D1 = D2 (mesmo arquivo)."]):
        d.text((4, H + 10 + k * 28), t, fill="black", font=FT)
    folha.save(OUT / "folhas/tt_cesa_equipe_aprovada_x_nova.png"); print(folha.size, cx)


if __name__ == "__main__":
    main()
