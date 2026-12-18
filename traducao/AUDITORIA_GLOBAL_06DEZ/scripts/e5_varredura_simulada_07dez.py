#!/usr/bin/env python3
"""E5 (07/12/2026) — varredura SIMULADA (não é captura) de TODAS as texturas PT que diferem do JP (RES.DAT + first.dat, D1 e D2),
com a mesma métrica do e5_transparencias_07dez.py (bilinear 2×, ΔL não pré-multiplicado × pré-multiplicado, fundos branco/bege/cinza).
Complementa a heurística da etapa D (auditar_bordas_res.py), que marcou 90 ESCURECEU por vizinhança. Só leitura.

Uso: e5_varredura_simulada_07dez.py SAIDA.tsv rotulo=jp,pt [rotulo=jp,pt ...]
"""
import hashlib
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_transparencias_07dez import mapa, rgba, metricas  # noqa: E402


def main():
    saida = Path(sys.argv[1])
    vistos = {}
    linhas = []
    for a in sys.argv[2:]:
        rot, arqs = a.split("=", 1)
        fj, fp = arqs.split(",")
        J, P = mapa(fj), mapa(fp)
        for k in sorted(P):
            for n, gp in enumerate(P[k]):
                lj = J.get(k, [])
                if n >= len(lj) or lj[n] == gp:
                    continue
                sha = hashlib.sha256(gp).hexdigest()
                chave = (rot[:2], sha)
                if chave in vistos:
                    vistos[chave][3] += 1
                    continue
                try:
                    A, B = rgba(lj[n]), rgba(gp)
                except Exception as e:  # noqa: BLE001
                    linhas.append([rot, k, n, 1, "ERRO", repr(e)[:60]]); vistos[chave] = linhas[-1]; continue
                if A.shape != B.shape or A.shape[0] * A.shape[1] > 512 * 512:
                    linhas.append([rot, k, n, 1, "NAO_MEDIDA", f"{A.shape}->{B.shape}"]); vistos[chave] = linhas[-1]; continue
                _, mj = metricas(A); _, mp = metricas(B)
                (jesc, jcla, minj, maxj), (pesc, pcla, minp, maxp) = mj, mp
                exc = pesc - jesc
                if exc <= max(2, 0.1 * jesc) and minp >= minj - 8:
                    cl = "CARACTERISTICA_ORIGINAL" if jesc > 8 else "SEM_IMPACTO_VISUAL"
                elif exc <= 30:
                    cl = "RISCO_POTENCIAL"
                else:
                    cl = "ARTEFATO_CONFIRMADO_EM_SIMULACAO"
                tr = B[..., 3] == 0
                preto = int((tr & (B[..., :3].max(-1) < 64)).sum())
                linhas.append([rot, k, n, 1, cl, f"{A.shape[1]}x{A.shape[0]}", jesc, pesc, jcla, pcla, minj, minp, preto, sha[:16]])
                vistos[chave] = linhas[-1]
        print(rot, "ok", len(linhas), flush=True)
    with open(saida, "w", encoding="utf-8") as s:
        s.write("disco\tcaminho\tocorrencia\tcopias_identicas\tclasse\ttamanho\tjp_esc\tpt_esc\tjp_cla\tpt_cla\tjp_minDL\tpt_minDL\tpt_transp_escuros\tsha256_pt_16\n")
        for l in linhas:
            s.write("\t".join(map(str, l)) + "\n")
    from collections import Counter
    print(Counter((l[0][:2], l[4]) for l in linhas))


if __name__ == "__main__":
    main()
