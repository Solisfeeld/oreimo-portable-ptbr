#!/usr/bin/env python3
"""Retomada 17/11 — CG312A v10: o cabeçalho da v9 nivelado PELAS LINHAS VERMELHAS do Mike
(`_intermediarias/cg312a_v10/linhas_mike_17nov.png` = a v9 em escala 1:1, deslocada 1 px para cima; linhas no recurso:
superior y 62,5 (x 0) → 59,7 (x 480); inferior y 70,4 → 78,1).
A linha inferior acompanha o ponto mais alto de cada palavra de "SALA DE CONSELHOS" (SALA 71 · DE 74 · CONSE 77 · LHOS 76 ×
linha 71,6 / 72,7 / 74,4 / 76,5): o topo do título desce ~0,92° para a direita — o cabeçalho reto da v9 (pés em y 56–57)
deixava o vão abrir. O título NÃO muda.
v10: o CABEÇALHO INTEIRO ("Kousaka Daisuke," e "NA PORRADA" juntos, na mesma base da v9) é girado para ficar paralelo à linha
inferior e deslocado para a base passar pela linha superior no meio do cabeçalho (x 215 do jogo → y 61,2): o intervalo até o
topo do título fica constante, igual ao intervalo entre as duas linhas do Mike (~12,6 px). Tamanhos, desenho, proporção,
espessura, sem os dois-pontos: = v8/v9. Título, papel, falhas: = v9 (pixel a pixel).
  cg312a_v10.py SAIDA.png [--ang -0.92] [--desce 4.7]"""
import sys
from pathlib import Path
import cv2
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cg312a_v5 as c, cg312a_v9 as v9  # noqa: E402

ANG = -0.919                      # graus (− = a ponta direita desce): a inclinação da linha inferior do Mike
DESCE = 4.7                       # px do JOGO: a base no meio do cabeçalho vai de ~56,5 para a linha superior (61,2)
S, X0_CAB, Y0_CAB = 0.2585, 23.75, 6.25        # jogo = S·ref + (X0, Y0) para o grupo do cabeçalho (registro + ajuste da v5)
PIVO_JOGO = (215.0, 57.3)                       # meio do cabeçalho, na base comum (ref 197,5)


def tinta_v10():
    a, G = v9.tinta_v9()
    # respingos de "SALA" que o agrupamento da v5 (pela altura) pôs no grupo do cabeçalho: componentes que começam abaixo da
    # base (ref y > 205) — ficam onde estão (na v9 também não se moviam)
    n, lab, st, _ = cv2.connectedComponentsWithStats(((G == 0) & (a > 0.02)).astype(np.uint8), 8)
    fixos = np.isin(lab, [i for i in range(1, n) if st[i, 1] > 205])
    cab = (G == 0) & ~fixos
    fonte = np.where(cab, a, 0).astype(np.float32)
    px = (PIVO_JOGO[0] - X0_CAB) / S; py = (PIVO_JOGO[1] - Y0_CAB) / S
    M = cv2.getRotationMatrix2D((px, py), ANG, 1.0)
    M[1, 2] += DESCE / S
    novo = np.clip(cv2.warpAffine(fonte, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC), 0, 1)
    a2 = np.maximum(np.where(cab, 0, a), novo).astype(np.float32)
    G2 = G.copy(); G2[cab] = -1; G2[novo > 0.02] = 0
    print(f"  cabeçalho inteiro girado {ANG:+.3f}° em torno de ({px:.0f}, {py:.0f}) da ref e descido {DESCE} px do jogo")
    return a2, G2


if __name__ == "__main__":
    args = sys.argv[1:]
    for nome in ("--ang", "--desce"):
        if nome in args:
            i = args.index(nome); globals()[nome[2:].upper()] = float(args[i + 1]); del args[i:i + 2]
    sys.argv = [sys.argv[0]] + args
    c.tinta_ref = tinta_v10
    c.main()
