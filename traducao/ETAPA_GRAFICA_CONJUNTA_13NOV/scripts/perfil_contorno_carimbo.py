#!/usr/bin/env python3
"""Etapa gráfica (13/11): perfil de cor ATRAVÉS do contorno das letras dos carimbos dourados (JP × PT).

  build/venv/bin/python perfil_contorno_carimbo.py ROTULO=arquivo.png [...]

Na zona da frase (y ≥ 44), percorre cada linha e acha as hastes verticais: corrida de preenchimento (não marrom) de 3–9 px
entre dois contornos marrons, com fundo claro (balão) dos dois lados. Alinha todas as hastes pela borda ESQUERDA do
preenchimento e pela borda DIREITA, e tira a cor mediana em cada posição (−6…+2 a partir da borda, para fora = negativo).
Mostra: fundo → contorno → preenchimento. É o "corte transversal" do contorno, com a cor de cada pixel.
"""
import sys

import numpy as np
from PIL import Image


def perfis(f, y0=44, y1=110):
    a = np.array(Image.open(f).convert("RGBA")).astype(int)
    rgb = a[..., :3]
    marrom = (rgb[..., 0] < 200) & (rgb[..., 0] - rgb[..., 2] > 30) & (a[..., 3] > 128)
    esq, dir_ = [], []
    for y in range(y0, y1):
        linha = marrom[y]
        x, n = 0, a.shape[1]
        segs = []
        while x < n:
            x2 = x
            while x2 < n and linha[x2] == linha[x]:
                x2 += 1
            segs.append((bool(linha[x]), x, x2 - x)); x = x2
        for i in range(2, len(segs) - 2):
            b, x0, L = segs[i]
            if b or not (3 <= L <= 9) or not segs[i - 1][0] or not segs[i + 1][0]:
                continue
            if segs[i - 1][2] > 6 or segs[i + 1][2] > 6:
                continue
            xa, xb = x0 - 7, x0 + L + 7
            if xa < 0 or xb > n or (a[y, xa:xb, 3] < 250).any():
                continue
            # fundo claro (balão) dos dois lados, sem outra letra encostada
            if rgb[y, xa:xa + 2].min() < 150 or rgb[y, xb - 2:xb].min() < 150:
                continue
            esq.append(rgb[y, x0 - 7:x0 + 3]); dir_.append(rgb[y, x0 + L - 3:x0 + L + 7])
    return np.array(esq), np.array(dir_)


def main():
    for arg in sys.argv[1:]:
        rot, f = arg.split("=", 1)
        e, d = perfis(f)
        if not len(e):
            print(rot, "sem hastes medidas"); continue
        me, md = np.median(e, 0).astype(int), np.median(d, 0).astype(int)
        print(f"{rot} ({len(e)} cortes)")
        print("  borda ESQUERDA  (pos −7…+2; ≥0 = preenchimento): " + "  ".join(f"{p:+d}:{tuple(int(v) for v in c)}" for p, c in zip(range(-7, 3), me)))
        print("  borda DIREITA   (pos −3…+6; <0 = preenchimento): " + "  ".join(f"{p:+d}:{tuple(int(v) for v in c)}" for p, c in zip(range(-3, 7), md)))


if __name__ == "__main__":
    main()
