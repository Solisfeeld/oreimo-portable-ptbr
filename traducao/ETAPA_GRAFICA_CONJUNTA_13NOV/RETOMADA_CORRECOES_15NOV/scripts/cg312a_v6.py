#!/usr/bin/env python3
"""Retomada 16/11 — CG312A v6: a v5 com SÓ o cabeçalho ajustado (pedido do Mike: "NA PORRADA:" maior e dominante,
"Kousaka Daisuke," menor, como no JP e no EN). Tudo o mais é a v5 (mesmo script, mesmos parâmetros).

Medido nos originais (px do recurso): JP 高坂大介 ≈ 22–23 × ぼっこぼこ ≈ 31–33 (1,42×); EN "Kousaka/Daisuke's" maiúsculas 14,
em duas linhas cujo bloco tem a altura de "BASHING" (≈ 30–32; 2,3× por linha). Nos dois, as partes se apoiam na MESMA
base (embaixo) e a parte grande cresce para cima. Na v5 (Figma): K 12 × N 16 (1,33×) e "NA PORRADA:" 1,4 px abaixo da
base de "Kousaka".
v6: "NA PORRADA:" (inteiro, com os dois-pontos) ampliado por igual × F na alta resolução do Figma (nada esticado),
apoiado na base de "Kousaka Daisuke," e com o vão entre as partes também × F; "Kousaka Daisuke," intacto.

  cg312a_v6.py SAIDA.png [--fator 1.25]  (+ os parâmetros da v5)
"""
import sys
from pathlib import Path
import cv2
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cg312a_v5 as c  # noqa: E402

FATOR = 1.25
CORTE_X = 514            # ref: "Kousaka Daisuke," termina em x 507 (vírgula); "NA PORRADA:" começa em 521
X_FIM_VIRG, X_INI_NA = 507, 521
BASE_KOUSAKA, BASE_NA = 197.5, 203.0    # ref: pé do K / pé das maiúsculas de "NA PORRADA:"
_tinta_v5 = c.tinta_ref


def tinta_v6():
    a, G = _tinta_v5()
    xs = np.arange(a.shape[1])[None, :]
    na = (G == 0) & (xs >= CORTE_X)
    fonte = np.where(na, a, 0).astype(np.float32)
    x0n = X_FIM_VIRG + (X_INI_NA - X_FIM_VIRG) * FATOR
    M = np.float32([[FATOR, 0, x0n - FATOR * X_INI_NA], [0, FATOR, BASE_KOUSAKA - FATOR * BASE_NA]])
    novo = np.clip(cv2.warpAffine(fonte, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC), 0, 1)
    a2 = np.where(na, 0, a)
    a2 = np.maximum(a2, novo)
    G2 = G.copy()
    G2[(novo > 0.02)] = 0
    print(f"  cabeçalho: 'NA PORRADA:' × {FATOR} (início x {X_INI_NA} → {x0n:.1f} na ref; base {BASE_NA} → {BASE_KOUSAKA})")
    return a2.astype(np.float32), G2


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--fator" in args:
        i = args.index("--fator"); FATOR = float(args[i + 1]); del args[i:i + 2]
    sys.argv = [sys.argv[0]] + args
    c.tinta_ref = tinta_v6
    c.main()
