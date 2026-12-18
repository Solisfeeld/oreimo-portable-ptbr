#!/usr/bin/env python3
"""CG301A — AUDITORIA DA LINHA DE BASE + par v-a (pedido do Mike, 21/11). Só estudo; nada aprovado.
  * linha de base: para cada letra da composição vigente (H1, S2, A2, ó V1, t-ó 2, ó-r 3; posições congeladas) mede a borda inferior
    subpixel em cada coluna de núcleo (última linha > 0,5 + cobertura dela + cobertura da linha de baixo) e compara com o ORIGINAL
    INGLÊS: hastes/pés retos terminam em 139,00 (A, n, h, i, f, r); curvas ultrapassam até 139,50 (o, e, S, u); o gancho do t até 139,75;
  * "i" e "v": testes de verificação "1 px para baixo" (NÃO recomendados; só para ver o efeito);
  * v-a: o "a" final desliza −2 px (pedido) e −1 px (comparação); o "v" e todo o resto ficam parados. Mede vão de núcleo (global e por
    linha), pontes de antisserrilhado (composto > 0,5 entre núcleos), pixels com tinta dos dois glifos, pixels encostados e vão efetivo.
Saídas: base_va.json
  build/venv/bin/python cg301a_composicao_ref.py && build/venv/bin/python cg301a_base_va.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_composicao_ref as CR  # noqa: E402
import cg301a_composicao_teste as K  # noqa: E402
import cg301a_metricas as M  # noqa: E402

ORIGEM = {"H": "referência PT (H1 aprovado)", "s": "referência PT (S2 aprovado)", "a": "referência PT (A2 aprovado)", "ó": "o inglês + acento da referência (V1 aprovado)",
          "l": "referência PT", "v": "referência PT", "A": "inglês original", "i": "inglês original", "t": "inglês original", "r": "inglês original",
          "e": "inglês original", "n": "inglês original"}
CLASSE = {"H": "reto", "i": "reto", "r": "reto", "A": "reto", "l": "reto", "n": "reto", "v": "pé plano (vértice truncado)",
          "s": "curva", "ó": "curva", "a": "curva", "e": "curva", "t": "gancho do t"}
ESPERADO = {"reto": 139.00, "pé plano (vértice truncado)": 139.00, "curva": 139.50, "gancho do t": 139.75}


def glifos():
    en = CR.K.glifos(); occ, _ = CR.carregar("contorno"); e = CR.escolher(occ)
    g = {c: en[c] for c in CR.DO_INGLES}; g.update({c: e[c]["g"] for c in CR.DA_REFERENCIA}); g.update({c: m for c, (m, _) in CR.aprovados().items()}); return g


def borda_inf(m):
    out = []
    for x in range(m.shape[1]):
        c = m[:, x]; nuc = np.where(c > 0.5)[0]
        if len(nuc):
            yb = nuc.max(); out.append(115 + yb + min(1.0, c[yb]) + (c[yb + 1] if yb + 1 < len(c) else 0))
    return out


def topo(m):
    yt = np.where((m > 0.02).any(1))[0]; return 115 + int(yt.min()), 115 + int(yt.max())


def par(g, pos, i):
    """medidas entre pos[i-1] e pos[i]"""
    (ca, xa, _), (cb, xb, _) = pos[i - 1], pos[i]
    def cam(m, xn):
        W = np.zeros((26, 560)); n0 = int(np.where((m > 0.5).any(0))[0].min()); W[:, xn - n0:xn - n0 + m.shape[1]] = m; return W
    A, B = cam(g[ca], xa), cam(g[cb], xb)
    na, nb = np.where((A > 0.5).any(0))[0].max(), np.where((B > 0.5).any(0))[0].min()
    por_linha = []; pontes = 0
    comp = 1 - (1 - A) * (1 - B)
    for y in range(26):
        ra, rb = np.where(A[y] > 0.5)[0], np.where(B[y] > 0.5)[0]
        if len(ra) and len(rb):
            por_linha.append((115 + y, int(rb.min() - ra.max() - 1)))
            pontes += int((comp[y, ra.max() + 1:rb.min()] > 0.5).sum())
    ta, tb = A > 0.02, B > 0.02; viz = np.zeros_like(ta)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            viz |= np.roll(np.roll(ta, dy, 0), dx, 1)
    mn = min(v for _, v in por_linha)
    return dict(par=ca + cb, vao_nucleo=int(nb - na - 1), vao_min_por_linha=mn, linhas_no_minimo=[y for y, v in por_linha if v == mn],
                pontes_aa=pontes, px_tinta_dos_dois=int((ta & tb).sum()), px_encostados=int((viz & tb).sum()),
                vao_efetivo=K.efetivo(g[ca], g[cb], int(nb - na - 1))[0])


def main():
    g = glifos(); comp = json.load(open(G.DEST / "composicao_ref.json")); pos = [tuple(p) for p in comp["posicoes"]]
    assert set(comp["glifos_aprovados_no_desenho"]) == {"H", "s", "a", "ó"} and comp["posicoes_congeladas_de"]
    W0 = G.original_w()
    orig = []
    for c, x0, x1 in M.ORIG:
        b = borda_inf(W0[115:141, x0 - 1:x1 + 2]); orig.append(dict(letra=c, x=[x0, x1], base_mediana=round(float(np.median(b)), 2), base_max=round(float(max(b)), 2)))
    tab = []
    for k, (c, xn, xf) in enumerate(pos):
        m = g[c]; b = borda_inf(m); t0, t1 = topo(m); cl = CLASSE[c]
        if cl == "pé plano (vértice truncado)":
            achada = round(float(max(b)), 2)
        elif cl in ("curva", "gancho do t"):
            achada = round(float(max(b)), 2)
        else:                                                   # reto: só as colunas que descem até a base (o braço do r termina alto)
            achada = round(float(np.median([x for x in b if x > 137])), 2)
        tab.append(dict(n=k + 1, letra=c, x=[xn, xf], y_tinta=[t0, t1], classe=cl, base_esperada=ESPERADO[cl], base_encontrada=achada,
                        diferenca=round(achada - ESPERADO[cl], 2), origem=ORIGEM[c]))
    # v-a
    iv = [k for k, p in enumerate(pos) if p[0] == "a"][-1]; assert pos[iv - 1][0] == "v"
    va = {"anterior": par(g, pos, iv)}
    variantes = {}
    for nome, d in (("VA-2", -2), ("VA-1", -1)):
        p2 = [list(p) for p in pos]; p2[iv][1] += d; p2[iv][2] += d; variantes[nome] = p2; va[nome] = par(g, [tuple(p) for p in p2], iv)
    out = dict(original=orig, tabela=tab, va=va, posicoes_anterior=pos, posicoes_variantes=variantes,
               testes_verificacao={"i_1px_abaixo": "as 3 ocorrências do i descem 1 px (terminariam em 140,00: 1 px ABAIXO de n, r, A, h e do i original)",
                                   "v_1px_abaixo": "o v desce 1 px (pé em 140,10 e topo dos braços em 124,25, abaixo da altura-x 123)"})
    json.dump(out, open(G.DEST / "base_va.json", "w"), indent=1, ensure_ascii=False, default=float)
    for r in tab:
        print(f"{r['n']:2d} {r['letra']} x{r['x']} y {r['y_tinta']} {r['classe']:28s} esperada {r['base_esperada']:.2f} achada {r['base_encontrada']:.2f} dif {r['diferenca']:+.2f} · {r['origem']}")
    for k, v in va.items():
        print(k, v)
    # pixels encostados na VA-2: onde
    p2 = [tuple(p) for p in variantes["VA-2"]]
    def cam(m, xn):
        Wc = np.zeros((26, 560)); n0 = int(np.where((m > 0.5).any(0))[0].min()); Wc[:, xn - n0:xn - n0 + m.shape[1]] = m; return Wc
    A, B = cam(g["v"], p2[iv - 1][1]), cam(g["a"], p2[iv][1]); ta, tb = A > 0.02, B > 0.02
    for y, x in zip(*np.where(tb)):
        viz = ta[max(0, y - 1):y + 2, x - 1:x + 2]
        if viz.any():
            ys_, xs_ = np.where(viz)
            print("  VA-2 encostado: a", (115 + y, int(x), round(float(B[y, x]), 2)), "← v", [(115 + max(0, y - 1) + a_, int(x - 1 + b_), round(float(A[max(0, y - 1) + a_, x - 1 + b_]), 2)) for a_, b_ in zip(ys_, xs_)])


if __name__ == "__main__":
    main()
