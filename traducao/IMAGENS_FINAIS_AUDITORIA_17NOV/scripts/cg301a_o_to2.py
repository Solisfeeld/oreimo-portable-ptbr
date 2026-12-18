#!/usr/bin/env python3
"""CG301A — CORREÇÃO PONTUAL DO PAR t-ó: 0 px → 2 px entre núcleos (pedido do Mike, 21/11). Só estudo; nada aprovado.
Aplicada às duas variantes do "ó" (V1 acento −2 px, V2 acento −1 px; corpo = "o" inglês exato): o "ó" e TODOS os caracteres
seguintes deslizam +2 px; ó-r e todos os demais vãos ficam iguais; nenhum glifo muda; kerning NÃO recalculado.
Conferências (critério anterior: núcleo = cobertura > 0,5):
  * vão entre núcleos do t e do ó = 2 px (global e linha a linha);
  * contato de antisserrilhado: nenhum pixel com tinta (> 0,02) dos DOIS glifos, e nenhum pixel de um encostado (8 vizinhos) em pixel
    do outro;
  * barra do t (linhas 123–128): colunas livres entre a ponta da barra e o ó.
Saída: o_to2.json (posições antes/depois + medidas)
  build/venv/bin/python cg301a_o_acento.py && build/venv/bin/python cg301a_o_to2.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_composicao_teste as K  # noqa: E402

VAO = 2


def camada(m, xn, L=560):
    W = np.zeros((26, L)); n0 = int(np.where((m > 0.5).any(0))[0].min()); x0 = xn - n0; W[:, x0:x0 + m.shape[1]] = m; return W


def medir(t, o, xt, xo):
    A, B = camada(t, xt), camada(o, xo)
    na = np.where((A > 0.5).any(0))[0].max(); nb = np.where((B > 0.5).any(0))[0].min()
    linhas = []
    for y in range(26):
        ra, rb = np.where(A[y] > 0.5)[0], np.where(B[y] > 0.5)[0]
        if len(ra) and len(rb):
            linhas.append(int(rb.min() - ra.max() - 1))
    ta, tb = A > 0.02, B > 0.02
    sobre = int((ta & tb).sum())
    viz = np.zeros_like(ta)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            viz |= np.roll(np.roll(ta, dy, 0), dx, 1)
    encostados = int((viz & tb).sum())
    barra = []
    for y in range(123 - 115, 129 - 115):
        ra, rb = np.where(A[y] > 0.02)[0], np.where(B[y] > 0.02)[0]
        if len(ra) and len(rb):
            barra.append(int(rb.min() - ra.max() - 1))
    ef, _ = K.efetivo(t, o, int(nb - na - 1))
    return dict(vao_nucleo=int(nb - na - 1), vao_nucleo_min_por_linha=min(linhas) if linhas else None, pixels_com_tinta_dos_dois=sobre,
                pixels_encostados_8viz=encostados, colunas_livres_barra_t_ate_o=min(barra) if barra else None, vao_efetivo=ef)


def main():
    info = json.load(open(G.DEST / "o_acento.json")); Z = np.load(G.DEST / "o_acento.npz"); t = K.glifos()["t"]; out = {}
    for nome in ("V1", "V2"):
        antes = info["variantes"][nome]["posicoes"]; i_o = [i for i, p in enumerate(antes) if p[0] == "ó"][0]
        xt = antes[i_o - 1][1]; t_fim = antes[i_o - 1][2]; atual = antes[i_o][1] - t_fim - 1
        d = VAO - atual; depois = [list(p) for p in antes]
        for k in range(i_o, len(depois)):
            depois[k][1] += d; depois[k][2] += d
        m_antes = medir(t, Z[nome], xt, antes[i_o][1]); m_depois = medir(t, Z[nome], xt, depois[i_o][1])
        vaos = lambda P: {k: P[k][1] - P[k - 1][2] - 1 for k in range(1, len(P))}
        va, vd = vaos(antes), vaos(depois); mud = [antes[k - 1][0] + ("␣" if k == 8 else "") + antes[k][0] for k in va if va[k] != vd[k]]
        out[nome] = dict(deslocamento=d, posicoes_antes=antes, posicoes_depois=depois, t_o_antes=m_antes, t_o_depois=m_depois,
                         largura_antes=antes[-1][2] - antes[0][1] + 1, largura_depois=depois[-1][2] - depois[0][1] + 1,
                         pares_alterados=mud,
                         o_r_antes=antes[i_o + 1][1] - antes[i_o][2] - 1, o_r_depois=depois[i_o + 1][1] - depois[i_o][2] - 1)
        print(nome, "desloc", d, "| t-ó antes", m_antes, "| depois", m_depois, "| ó-r", out[nome]["o_r_antes"], "→", out[nome]["o_r_depois"],
              "| largura", out[nome]["largura_antes"], "→", out[nome]["largura_depois"], "| pares alterados", mud)
    json.dump(out, open(G.DEST / "o_to2.json", "w"), indent=1, ensure_ascii=False, default=float)


if __name__ == "__main__":
    main()
