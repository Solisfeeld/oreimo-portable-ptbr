#!/usr/bin/env python3
"""CG301A — folha das três variantes do "a" (A atual · B barra 3 px · C óptica) ao lado de o, e, n, h originais em 1×, 6×, 12× e 24×;
medidas; sequências "na", "ra", "ta", "ana" (letras originais) e "assa" (o "s" é o REJEITADO, só referência provisória). Só estudo.
  build/venv/bin/python folha_cg301a_a_variantes.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import cg301a_metricas as M  # noqa: E402
import folha_cg301a_a as FA  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def main():
    g = FG.glifos(); pal = FG.paleta(); V = np.load(G.DEST / "a_variantes.npz"); W0 = G.original_w(); h = W0[115:141, 158:176]
    s_prov = np.load(C.OUT / "candidatas/_HISTORICO_CG30x/CG301A_glifos_REJEITADOS_21nov/glifos_v2.npz")["s_manual"]
    var = [("A (atual)", V["A"]), ("B (barra 3 px)", V["B"]), ("C (óptica)", V["C"])]
    refs = [("EN o", g["o"]), ("EN e", g["e"]), ("EN n", g["n"]), ("EN h", h)]
    P = [rot("CG301A — TRÊS VARIANTES DO “a” (só a barra do bojo e o miolo mudam, y 129–134) × o, e, n, h originais — estudo, nada aprovado", 2700, FL.FB, 30),
         rot("A: barra = topo do “o” (2 linhas) + topo arredondado do miolo (linha 128 do “o”) · B: barra = as 3 linhas do topo do “o”, miolo menor ainda arredondado (só linhas autênticas) · "
             "C: manual — barra ≈2 / 2,4 / 3,5 px (cresce em direção à haste), miolo em gota que desce junto à haste", 2700)]
    for nome, m in var + refs:
        d = M.medir(m, nome); tinta = float(m[8:25].sum())
        P.append(rot(f"{nome}: núcleo {d['largura_nucleo']} / tinta {d['largura_tinta']} · y {d['topo']}–{d['base']} · espessuras na col. central {d['espessura_coluna_central']} · "
                     f"col. 7/8/9 (barra sobre o miolo): {[M.corridas(m[:, c] > 0.5) for c in (7, 8, 9)] if nome[0] in 'ABC' else '—'} · "
                     f"miolo fechado {d['contraforma']['area']} px ({d['contraforma']['largura']}×{d['contraforma']['altura']}) · tinta total {tinta:.1f} · "
                     f"antisserrilhado {d['px_intermediarios']} px", 2700))
    for esc in (1, 6, 12):
        P.append(rot(f"{esc}×", 2700, FL.FB, 22))
        P.append(lado([pilha([rot(t, max(120, m.shape[1] * esc)), FA.com_guias(m, pal, esc)], 0) for t, m in var + refs], 30 if esc == 1 else 12))
    P.append(rot("24×", 2700, FL.FB, 22))
    P.append(lado([pilha([rot(t, m.shape[1] * 24), FA.com_guias(m, pal, 24)], 0) for t, m in var + [refs[0]]], 12))
    P.append(lado([pilha([rot(f"mapa {t}", 17 * 22 + 40), M_mapa(m)], 0) for t, m in var], 20))
    seqs = ["na", "ra", "ta", "ana", "assa"]
    FA.VAOS_PROV.update({"as": 1, "ss": 2, "sa": 1})
    P.append(rot("SEQUÊNCIAS (letras originais n, r, t; em “assa” o “s” é o REJEITADO, só referência provisória) — vãos provisórios pelo par original parecido", 2700, FL.FB, 22))
    for t, m in var:
        g2 = dict(g); g2["a"] = m; g2["s"] = s_prov
        for esc in (1, 6):
            P.append(lado([rot(f"{t} {esc}×", 160)] + [FG.img(FA.compor(s_, g2), pal, esc) for s_ in seqs], 30 if esc == 1 else 14))
    out = FL.F / "CG301A_a_tres_variantes.png"; pilha(P, 12).save(out); print(out, Image.open(out).size)


def M_mapa(m):
    import folha_cg301a_etapaA as E
    return E.mapa(m)


if __name__ == "__main__":
    main()
