#!/usr/bin/env python3
"""CG301A — glifos "a" e "s" EDITADOS À MÃO, pixel a pixel (21/11) — ESTUDO, nenhuma arte final.
Partida: rascunho da pena calibrada (cg301a_glifos*.py) com os cortes dos terminais na borda do pixel. Depois, cada linha abaixo foi
escrita à mão (valores 0–9 = cobertura de branco em nonos; "." = verde) olhando as letras originais o, e, u, n, S do próprio CG301A.
Linhas: y 122–140 (linha de base = 138; topo das minúsculas = 123); colunas 0–16.

"a" — edições em relação ao rascunho (motivo):
  * haste direita (col. 10–16, y 127–134 e 136–138): perfil da haste direita do "u" original (borda esq. 0,2–0,3 · 5 cheias · borda dir. 0,1);
    o rascunho tinha 6 colunas cheias (a pena de 6 px vale para as curvas — as laterais do "o" têm 6 —, mas as hastes retas têm 5);
  * terminal superior curto (col. 2–6, y 124–126), corte na borda do pixel (y 127 livre);
  * abertura superior (y 127–129, col. 2–9) e miolo do bojo limpo: 3 col. × 3 lin. (y 132–134, col. 7–9) com bordas parciais como as do
    miolo do "o";
  * base: a última linha parcial (y 139) igual à do "o" ("1344431"); o pé da haste termina reto na linha 138, como no "u".
"s" — edições em relação ao rascunho v1 com cortes na borda do pixel:
  * espinha (y 129–132) com núcleo cheio (9) e pontas no padrão do "S" original ("12899999999972" / "1699999999982"): no rascunho a espinha
    tinha 0,6–0,8 em vez de 9 e por isso parecia mais fina, embora a espessura no eixo central já fosse a do "e" ([5, 4, 4]);
  * canto inferior esquerdo da espinha (y 131, col. 1–6) LIMPO → o miolo de baixo fica aberto à esquerda, como no "S";
  * terminal inferior esquerdo (y 133–134) separado do lado direito por 2 px (col. 7–8), como no "S" (y 133: "7999994....5999992");
  * base: linha 138 cheia como no "o"/"S" ("1699999999…") e linha 139 parcial "1344431"; topo como o do "o";
  * largura do núcleo 14 px (col. 1–14), como a 1ª versão: o "s" fica mais estreito que o "o"/"e" (15–16) e que o "S" (17).
  * "a": barra de cima do bojo com 3 px (o "e" tem 4): o "a" precisa de DOIS miolos (abertura superior + bojo) nas mesmas 16 linhas em
    que o "e" tem um miolo e uma abertura; com 4 px a abertura superior fecharia.
  build/venv/bin/python cg301a_glifos_manual.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402

Y0 = 122
A = [  # col:  0123456789ABCDEFG
    ".................",   # 122
    "....14677765553..",   # 123  topo do arco (como o topo do "o")
    "...5999999999995.",   # 124
    "..49999999999999.",   # 125
    "..79999999999999.",   # 126  terminal termina aqui (corte na borda do pixel)
    ".......6779999991",   # 127  abertura superior; haste à direita
    ".......3..3999991",   # 128
    ".......5783999991",   # 129  começo da barra de cima do bojo
    ".179999999999999.",   # 130
    ".699999998999999.",   # 131
    "19999996..3999991",   # 132  miolo do bojo (col. 8–9)
    "4999996...3999991",   # 133  miolo (col. 7–9)
    "4999996..23999991",   # 134  miolo (col. 7–8)
    "3999999689999999.",   # 135
    "1999999999999999.",   # 136
    ".399999999999999.",   # 137
    "..16999999999999.",   # 138  linha de base; pé da haste reto
    "....1344431......",   # 139  ultrapassagem da curva (como o "o")
    ".................",   # 140
]
S = [  # col:  0123456789ABCDEFG
    ".................",   # 122
    "....257887640....",   # 123
    "..059999999982...",   # 124
    ".07999999999982..",   # 125
    ".69999999999997..",   # 126
    ".999999869999992.",   # 127  terminal superior direito (corte na borda do pixel)
    ".69999994........",   # 128
    ".19999999731.....",   # 129  começo da espinha
    "..2899999999972..",   # 130  espinha (padrão do "S": 12899999999972)
    "....169999999992.",   # 131  espinha; canto esquerdo limpo (miolo de baixo aberto); termina na col. 14 (largura 14, como a 1ª versão)
    ".......899999992.",   # 132
    ".899999..3999994.",   # 133  terminal inferior esquerdo (col. 1–6), 2 px de vão até o lado direito (como no "S"); começa na col. 1
    "3999999636999994.",   # 134
    ".699999999999992.",   # 135
    ".18999999999996..",   # 136
    "..2899999999960..",   # 137
    "...1699999999984.",   # 138  linha de base cheia (como "o"/"S")
    ".....1344431.....",   # 139
    ".................",   # 140
]


def matriz(linhas):
    for i, l in enumerate(linhas):
        assert len(l) == 17, (i + Y0, len(l), l)
    m = np.zeros((26, 17))
    for i, l in enumerate(linhas):
        m[Y0 - 115 + i] = [0.0 if ch == "." else int(ch) / 9 for ch in l]
    return m


def main():
    a, s = matriz(A), matriz(S)
    Z = dict(np.load(G.DEST / "glifos_v2.npz")); Z["a_manual"] = a; Z["s_manual"] = s
    np.savez(G.DEST / "glifos_v2.npz", **Z)
    print("ok — a_manual e s_manual gravados em glifos_v2.npz")


if __name__ == "__main__":
    main()
