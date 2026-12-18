#!/usr/bin/env python3
"""Etapa gráfica (13/11): mede espessura de traço e de contorno das letras dos carimbos dourados (JP × PT).

  build/venv/bin/python medir_tracos_carimbo.py ROTULO=arquivo.png [...]

Por zona (nome: y < 41 e x < 130; frase: y ≥ 41), em corridas de pixels ao longo das linhas e das colunas:
  traço     = corridas de PREENCHIMENTO (amarelo/laranja da letra) entre dois contornos marrons — a moda das corridas
              curtas é a espessura das hastes (horizontais → hastes verticais; verticais → barras horizontais);
  contorno  = corridas de MARROM entre o fundo e o preenchimento: esquerda/cima (só contorno) e direita/baixo
              (contorno + sombra);
  altura    = altura da tinta (marrom incluso) da zona.
Marrom = R < 200, R−B > 30, alfa > 128. Preenchimento = pixel não marrom imediatamente cercado por marrom na corrida.
"""
import sys
from collections import Counter

import numpy as np
from PIL import Image


def corridas(m_marrom, opaco):
    """-> (traços, contorno_antes, contorno_depois) ao longo das linhas de m_marrom"""
    tr, ca, cd = [], [], []
    for linha, op in zip(m_marrom, opaco):
        x, n = 0, len(linha)
        segs = []
        while x < n:
            x2 = x
            while x2 < n and linha[x2] == linha[x]:
                x2 += 1
            segs.append((bool(linha[x]), x, x2 - x)); x = x2
        for i in range(1, len(segs) - 1):
            b, x0, L = segs[i]
            if not b and segs[i - 1][0] and segs[i + 1][0] and L <= 14 and op[x0:x0 + L].all():
                tr.append(L)                                   # preenchimento entre dois marrons
                if i >= 2 and segs[i - 1][2] <= 8: ca.append(segs[i - 1][2])
                if i + 2 < len(segs) and segs[i + 1][2] <= 8: cd.append(segs[i + 1][2])
    return tr, ca, cd


def moda(v):
    return Counter(v).most_common(1)[0][0] if v else None


def resumo(v):
    if not v:
        return "—"
    return f"moda {moda(v)} (mediana {np.median(v):.0f}; n {len(v)})"


def main():
    for arg in sys.argv[1:]:
        rot, f = arg.split("=", 1)
        a = np.array(Image.open(f).convert("RGBA")).astype(int)
        marrom = (a[..., 0] < 200) & (a[..., 0] - a[..., 2] > 30) & (a[..., 3] > 128)
        opaco = a[..., 3] > 128
        for zona, (y0, y1, x0, x1) in (("nome", (0, 41, 0, 130)), ("frase", (41, 128, 0, 256))):
            m = marrom[y0:y1, x0:x1]; o = opaco[y0:y1, x0:x1]
            # só as letras: componentes marrons grandes (a borda escura do balão fica de fora)
            import cv2
            n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
            m = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 40])
            ys = np.where(m.any(1))[0]
            th, eh, dh = corridas(m, o)                        # ao longo das linhas: hastes verticais; contorno esq./dir.
            tv, cv_, bv = corridas(m.T, o.T)                   # ao longo das colunas: barras horizontais; contorno cima/baixo
            print(f"{rot:14s} {zona:5s} altura da tinta {ys.max() - ys.min() + 1:2d} px | haste vertical: {resumo(th)} | barra horizontal: {resumo(tv)} | "
                  f"contorno esq. {moda(eh)} dir. {moda(dh)} cima {moda(cv_)} baixo {moda(bv)}")


if __name__ == "__main__":
    main()
