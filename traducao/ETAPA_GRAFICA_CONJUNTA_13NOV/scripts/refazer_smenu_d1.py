#!/usr/bin/env python3
"""Etapa gráfica (lote 6): bd_smenu.gim do DISCO 1 (nomes da seleção de personagem) — cópia isolada.

  build/venv/bin/python refazer_smenu_d1.py SAIDA.png --fonte ARQ [--indice N] --cap PX [--espaco PX] [--negrito PX]
  build/venv/bin/python refazer_smenu_d1.py SAIDA.png --so-interrogacao     (PT atual + "???" do JP + os 4 pixels)

Referência = o JP do PRÓPRIO Disco 1 (128×192 = 8 faixas de 24 px, sem arabescos): nome em cor chapada, Mincho de alto
contraste, ~22 px de altura, centrado em x ≈ 64.
  * "???" (8ª faixa): os pixels do JP, idênticos (o conteúdo é o mesmo em JP e PT; a faixa não divide pixel com a de cima);
  * nomes: Kirino, Kuroneko, Saori, Manami, Ayase, Kanako, Index — cor de cada faixa amostrada do JP; mesma fonte e
    mesmo corpo nos sete; corpo definido pela ALTURA DAS MAIÚSCULAS em px (--cap); maiúsculas centradas no meio da
    faixa (y = 11,5) e tudo recortado dentro da própria faixa (nenhum pixel invade a faixa vizinha — origem do defeito
    dos 4 pixels de "Ayase"); superamostragem 4× e redução por média;
  * paleta: os pixels são levados à cor mais próxima da paleta JP (256 cores, P8, sem reconversão).
"""
import argparse
import glob
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
NOMES = ["Kirino", "Kuroneko", "Saori", "Manami", "Ayase", "Kanako", "Index"]
AH, W, SS = 24, 128, 4


def cor_faixa(j, i):
    r = j[i * AH:(i + 1) * AH].astype(float)
    m = r[..., 3] > 250
    return np.median(r[m][:, :3], 0)


def jp_pt():
    j = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d1/jp/*__bd_smenu.gim.png"))[0]).convert("RGBA"))
    p = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d1/pt/*__bd_smenu.gim.png"))[0]).convert("RGBA"))
    return j, p


def paleta(o, j):
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    flat = o.reshape(-1, 4).astype(float)
    un, inv = np.unique(flat, axis=0, return_inverse=True)
    idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    return pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8)


def nome(texto, fonte, indice, cap, espaco, negrito):
    """cobertura (24×128, 0–1) do nome, maiúsculas de altura `cap` px centradas em y = 11,5, centro x = 64"""
    f0 = ImageFont.truetype(fonte, 100, index=indice)
    b = f0.getbbox("H", anchor="ls")
    tam = cap * SS * 100 / (b[3] - b[1])
    f = ImageFont.truetype(fonte, max(1, int(round(tam))), index=indice)
    larg = [f.getlength(c) for c in texto]
    total = sum(larg) + espaco * SS * (len(texto) - 1)
    m = Image.new("L", (W * SS, AH * SS), 0)
    d = ImageDraw.Draw(m)
    bh = f.getbbox("H", anchor="ls")
    base = 11.5 * SS + SS / 2 - (bh[1] + bh[3]) / 2
    x = 64 * SS - total / 2
    for c, lw in zip(texto, larg):
        d.text((x, base), c, font=f, fill=255, anchor="ls")
        x += lw + espaco * SS
    if negrito:
        m = m.filter(ImageFilter.MaxFilter(2 * int(round(negrito * SS)) + 1))
    return np.array(m.resize((W, AH), Image.BOX)).astype(float) / 255


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--fonte"); ap.add_argument("--indice", type=int, default=0)
    ap.add_argument("--cap", type=float, default=16.0); ap.add_argument("--espaco", type=float, default=0.0)
    ap.add_argument("--negrito", type=float, default=0.0); ap.add_argument("--so-interrogacao", action="store_true")
    a = ap.parse_args()
    j, p = jp_pt()
    if a.so_interrogacao:
        o = p.copy()
        o[7 * AH:] = j[7 * AH:]                                              # "???" do JP, pixel a pixel
        k = 5 * AH                                                           # 4 px do "y" de Ayase na faixa de Kanako
        inv = (o[k, :, 3] > 0) & (np.abs(o[k, :, 1].astype(int) - 51) < 40)
        o[k, inv] = 0
    else:
        o = np.zeros_like(j)
        for i, n in enumerate(NOMES):
            cob = nome(n, a.fonte, a.indice, a.cap, a.espaco, a.negrito)
            c = cor_faixa(j, i)
            cel = np.zeros((AH, W, 4))
            cel[..., :3] = c
            cel[..., 3] = cob * 255
            o[i * AH:(i + 1) * AH] = cel.round().astype(np.uint8)
        o[7 * AH:] = j[7 * AH:]
        o = paleta(o, j)
        o[7 * AH:] = j[7 * AH:]
    if not a.so_interrogacao:
        o[:7 * AH][o[:7 * AH][..., 3] == 0] = 0
    o[7 * AH:] = j[7 * AH:]                                                  # "???": inclusive o RGB dos transparentes
    Image.fromarray(o, "RGBA").save(a.saida)
    print(Path(a.saida).name, "| cores:", len(np.unique(o.reshape(-1, 4), axis=0)), "| '???' idêntico ao JP:", bool((o[7 * AH:] == j[7 * AH:]).all()),
          "| pixels na 1ª linha de cada faixa vindos da faixa de cima:", int(((o[[k * AH for k in range(1, 7)], :, 3] > 0)).sum()) if not a.so_interrogacao else "(PT atual)")


if __name__ == "__main__":
    main()
