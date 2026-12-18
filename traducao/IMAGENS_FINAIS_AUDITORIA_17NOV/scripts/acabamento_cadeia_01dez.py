#!/usr/bin/env python3
"""Etapa 8 da cadeia final dos balões do D2 (01/12): acabamento do contorno.
 (a) contorno ORIGINAL intacto (croma ≥ 12 no JP, saída sem P8 = JP, fora do lettering) → RGBA exato do JP; paleta P8 sem acúmulo de erro
     (acabamento_contorno_01dez.reduzir, protege o contorno restaurado; desvio ≤ 3 no D2);
 (b) ilhas → branco vizinho; furos (α ≤ 0x80 no branco) → branco vizinho; fios de 1 px entre anéis (≥ 7 px de altura) → cor dos anéis vizinhos
     (acabamento_ilhas_frestas_01dez.aplicar). Vãos de 2 px (espaçamento natural) e entalhes em V preservados;
 (c) degraus pontuais no miolo translúcido (fronteira texto/miolo e bordas da arte) → degradê da saída sem P8 / RGBA do JP na borda
     (degraus_pontuais_01dez.aplicar)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import acabamento_contorno_01dez as AC  # noqa: E402
import acabamento_ilhas_frestas_01dez as AI  # noqa: E402


def aplicar(nome, q, inter, jp):
    q = q.astype(int); inter = inter.astype(int); jp = jp.astype(int)
    b = AC.banda(nome, jp, inter); o = q.copy(); m = b & (q != jp).any(-1); o[m] = jp[m]
    if len(np.unique(o.reshape(-1, 4), axis=0)) > 256:
        o = AC.reduzir(o, b)[0]
    o = AI.aplicar(nome, o, jp.astype(np.uint8))
    import degraus_pontuais_01dez as DP                                          # (c) degraus pontuais no miolo translúcido (01/12, KIFK_0030TA)
    o = DP.aplicar(nome, o)[0]
    return o.astype(np.uint8)
