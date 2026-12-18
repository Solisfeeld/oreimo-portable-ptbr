#!/usr/bin/env python3
"""Retomada 17/11 — CG312A v8: a v7 (ESCOLHA do Mike) com SÓ o cabeçalho reproporcionado e sem os dois-pontos.
Pedido do Mike (17/11): "Kousaka Daisuke," e "NA PORRADA" maiores, hierarquia dos 3 níveis mais próxima da do EN/JP,
"NA PORRADA:" → "NA PORRADA". SALA DE CONSELHOS / DE VIDA, papel, falhas, posição das linhas grandes: = v7.

Medido (altura útil por linha, % da altura de uma linha do título principal):
  JP  高坂大介 29 % · ぼっこぼこ 39 % (uma linha, mesma base; destaque ÷ nome 1,35×; largura do cabeçalho 62 % do título)
  EN  Kousaka/Daisuke's 28 % por linha (2 linhas) · BASHING 58 % (largura 69 %)
  v7  Kousaka Daisuke, 18 % · NA PORRADA: 30 % (1,62×; largura 70 %)
Estrutura do PT = a do JP (uma linha, as duas partes na mesma base) → relação entre as partes do JP (~1,4×), tamanhos entre
a v7 e o JP (o texto PT é muito mais longo que o JP: nas proporções exatas do JP o cabeçalho ficaria tão largo quanto
"SALA DE CONSELHOS" e competiria com ele).

Na alta resolução do Figma (nada esticado, escala por igual): dois-pontos removidos (x ≥ 929 da ref: o ponto de cima é
solto, o de baixo encosta no pé do "A" — a fronteira é a coluna de tinta mínima, 928); "Kousaka Daisuke," × FK em torno do
início do K e da base comum (y 197,5); "NA PORRADA" × FN apoiado na mesma base, começando depois da vírgula com o vão × FN.
FK/FN são relativos ao Figma (v7: 1,10 / 1,375).
  cg312a_v8.py SAIDA.png [--fk 1.50] [--fn 1.62]  (+ os parâmetros da v5)"""
import sys
from pathlib import Path
import cv2
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cg312a_v5 as c  # noqa: E402

FK, FN = 1.50, 1.62
X_K, BASE = 72.0, 197.5                 # ref: início do K de "Kousaka"; base comum (pé do K)
CORTE_X, X_FIM_VIRG, X_INI_NA, BASE_NA = 514, 507, 521, 203.0
X_DOIS_PONTOS = 929
_tinta_v5 = c.tinta_ref


def tinta_v8():
    a, G = _tinta_v5()
    xs = np.arange(a.shape[1])[None, :]
    cab = (G == 0)
    a = np.where(cab & (xs >= X_DOIS_PONTOS), 0, a)                 # sem os dois-pontos
    kous = np.where(cab & (xs < CORTE_X), a, 0).astype(np.float32)
    na = np.where(cab & (xs >= CORTE_X), a, 0).astype(np.float32)
    Mk = np.float32([[FK, 0, X_K - FK * X_K], [0, FK, BASE - FK * BASE]])
    fim_virg = X_K + FK * (X_FIM_VIRG - X_K)
    x0n = fim_virg + (X_INI_NA - X_FIM_VIRG) * FN
    Mn = np.float32([[FN, 0, x0n - FN * X_INI_NA], [0, FN, BASE - FN * BASE_NA]])
    W, H = a.shape[1], a.shape[0]
    nk = np.clip(cv2.warpAffine(kous, Mk, (W, H), flags=cv2.INTER_CUBIC), 0, 1)
    nn = np.clip(cv2.warpAffine(na, Mn, (W, H), flags=cv2.INTER_CUBIC), 0, 1)
    a2 = np.maximum(np.where(cab, 0, a), np.maximum(nk, nn)).astype(np.float32)
    G2 = G.copy(); G2[cab] = -1; G2[(np.maximum(nk, nn) > 0.02)] = 0
    print(f"  cabeçalho: sem ':'; 'Kousaka Daisuke,' × {FK}; 'NA PORRADA' × {FN} (início x {x0n:.1f} da ref), base {BASE}")
    return a2, G2


if __name__ == "__main__":
    args = sys.argv[1:]
    for nome in ("--fk", "--fn"):
        if nome in args:
            i = args.index(nome); globals()[nome[2:].upper()] = float(args[i + 1]); del args[i:i + 2]
    sys.argv = [sys.argv[0]] + args
    c.tinta_ref = tinta_v8
    c.main()
