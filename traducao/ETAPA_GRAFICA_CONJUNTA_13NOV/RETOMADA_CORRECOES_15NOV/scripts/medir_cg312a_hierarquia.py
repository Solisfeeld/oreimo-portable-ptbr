#!/usr/bin/env python3
"""Retomada 17/11 — CG312A: hierarquia dos 3 níveis (altura útil por linha, % da linha do título; traço; largura; tinta/letra)
e folga entre o cabeçalho e o título. Usa a cobertura .npy do gerador quando existe (separa os grupos sem ambiguidade).
  medir_cg312a_hierarquia.py CANDIDATA.png [rótulo]"""
import sys, glob
import numpy as np, cv2
from PIL import Image
E = "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"


def tinta(p):
    return np.array(Image.open(p).convert("RGB")).astype(float).mean(-1)[:, :480] < 110


def med(k, x0, x1, y0, y1, nletras, nlinhas=1):
    s = k[y0:y1, x0:x1]
    n, lab, st, _ = cv2.connectedComponentsWithStats(s.astype(np.uint8), 8)
    keep = np.zeros_like(s)
    for i in range(1, n):
        if st[i, 4] >= 12: keep |= lab == i
    prof = keep.sum(1); rows = np.nonzero(prof >= 0.08 * prof.max())[0]
    alt = (rows.max() - rows.min() + 1) / nlinhas
    cols = np.nonzero(keep.any(0))[0]
    dt = cv2.distanceTransform(keep.astype(np.uint8), cv2.DIST_L2, 5)
    cr = (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8)) - 1e-3) & (dt > 0.9)
    return alt, cols.max() - cols.min() + 1, float(np.median(2 * dt[cr])), keep.sum() / nletras, (x0 + cols.min(), x0 + cols.max())


def pt(p, corte):
    k = tinta(p)
    r = [med(k, 40, corte, 25, 66, 15), med(k, corte, 440, 25, 66, 10), med(k, 30, 450, 68, 228, 21, 2)]
    return r


if __name__ == "__main__":
    p = sys.argv[1]; rot = sys.argv[2] if len(sys.argv) > 2 else p
    k = tinta(p)
    # corte entre a vírgula e o N = o 2º vão do cabeçalho ([Kousaka] [Daisuke,] [NA] [PORRADA]), vãos ≥ 3 px
    cols = k[25:62, :].any(0)
    xs = np.nonzero(cols[:470])[0]
    vaos = []; x = xs.min()
    while x < xs.max():
        if not cols[x]:
            s0 = x
            while x < xs.max() and not cols[x]: x += 1
            if x - s0 >= 3: vaos.append((s0, x - 1))
        x += 1
    corte = (vaos[1][0] + vaos[1][1]) // 2
    r = pt(p, corte)
    main = r[2][0]
    for nome, (alt, larg, tr, ink, xr) in zip(("Kousaka Daisuke,", "NA PORRADA", "SALA DE CONSELHOS/DE VIDA"), r):
        print(f"{rot}: {nome:26s} altura/linha {alt:5.1f} px ({alt / main * 100:5.1f}% do título)  largura {larg:3d} (x {xr[0]}–{xr[1]})  traço {tr:4.1f}  tinta/letra {ink:6.1f}")
    print(f"{rot}: destaque ÷ nome {r[1][0] / r[0][0]:.2f}× · largura do cabeçalho {(r[1][4][1] - r[0][4][0] + 1)} px = "
          f"{(r[1][4][1] - r[0][4][0] + 1) / r[2][1] * 100:.0f}% da largura do título")
