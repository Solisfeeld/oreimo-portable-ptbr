#!/usr/bin/env python3
"""Retomada 16/11 — CG312A v7: a v6 com o CABEÇALHO INTEIRO um pouco maior (pedido do Mike: os dois crescem um pouco,
"NA PORRADA:" continua o destaque). Tudo o mais é a v6/v5.

O cabeçalho da v6 ("Kousaka Daisuke," intacto + "NA PORRADA:" × 1,25 na base comum) é ampliado por igual × FATOR na alta
resolução do Figma, ancorado no início de "Kousaka" (x 72 da ref) e na base comum (y 197,5): cresce para cima e para a
direita, a base e o espaço até "SALA DE CONSELHOS" não mudam, a relação entre as partes (1,58×) se mantém.

  cg312a_v7.py SAIDA.png [--fator 1.10]  (+ os parâmetros da v5)
"""
import sys
from pathlib import Path
import cv2
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cg312a_v5 as c, cg312a_v6 as v6  # noqa: E402

FATOR = 1.10
ANCORA = (72.0, 197.5)      # ref: início do K de "Kousaka" e base comum do cabeçalho


def tinta_v7():
    a, G = v6.tinta_v6()
    cab = np.where(G == 0, a, 0).astype(np.float32)
    ax, ay = ANCORA
    M = np.float32([[FATOR, 0, ax - FATOR * ax], [0, FATOR, ay - FATOR * ay]])
    novo = np.clip(cv2.warpAffine(cab, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC), 0, 1)
    a2 = np.maximum(np.where(G == 0, 0, a), novo).astype(np.float32)
    G2 = G.copy()
    G2[(novo > 0.02) & (G != 1) & (G != 2)] = 0
    print(f"  cabeçalho inteiro × {FATOR} (âncora x {ax}, base {ay} da ref)")
    return a2, G2


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--fator" in args:
        i = args.index("--fator"); FATOR = float(args[i + 1]); del args[i:i + 2]
    sys.argv = [sys.argv[0]] + args
    c.tinta_ref = tinta_v7
    c.main()
