#!/usr/bin/env python3
"""CG301A — jogo de glifos de "História alternativa" (e "Alternativa") MONTADO COM PARTES AUTÊNTICAS DO ORIGINAL (21/11). Só estudo.
Cobertura exata extraída do próprio CG301A (fundo verde liso). Caixa local: y_local = y − 115 (26 linhas), largura própria por glifo.
Origem de cada glifo (x = colunas da textura):
  n  = "n" de "Another" (x 111–128), exato
  i  = "i" de "if" (x 328–334), exato
  t  = "t" de "Another" (x 146–158; o exemplar mais limpo; "Story" tem resíduo do S), exato. x 146 (0,22–0,44 nas linhas 123–128) é a ponta
       esquerda da BARRA do próprio t e fica (correção 21/11: antes era zerada por engano; o antisserrilhado do "o" fica só em x 145)
  r  = "r" de "Another" (x 193–206), exato — o único com os dois vizinhos limpos (x 192 e x 207 vazios). O de "route" (x 352–364) foi
       descartado: a coluna x 364 soma o antisserrilhado do "o" colado (0,55 na linha 128 → núcleo de 12 px em vez de 11)
  e  = "e" de "Another" (x 175–192), exato ("route" tem resíduo do "t")
  A  = "A" de "Another" (x 88–110), exato (só para o teste "Alternativa", que aparece na imagem de referência)
  l  = haste do "h" (x 158–164, y 117–138); col. de antisserrilhado x 164 nas linhas do ombro (124–129) = 0,44, o valor da própria haste abaixo
  H  = duas hastes do "h" (x 158–164) + barra com o perfil vertical EXATO da barra do "t" (0,44 / 4 linhas cheias / 0,44), y 125–130
  v  = parte em "v" do "y" (x 269–287, y 123–136), exata (x 269 = antisserrilhado do "r" vizinho → zerado) + 2 linhas do vértice desenhadas à
       mão (y 137–138), continuando a convergência dos braços até a linha de base (no "y" o vértice fica 2 linhas acima, onde nasce a cauda)
  ó  = "o" de "Another" (x 129–145), exato + agudo feito com as LINHAS DO PINGO DO "i" (perfis "699982"/"999994"/"799993"), deslocadas 1 px por
       linha (inclinação 45°), y 117–121, com a mesma folga do pingo do "i" até o corpo
  s  = "S" de "Story" (x 209–227) por cirurgia (variante s3 de 4 testadas): linhas retiradas 120 (topo, uma das 3 iguais), 123 (terminal de cima,
       repetida), 126/129 (espinha diagonal), 131 (fim da espinha), 133 (terminal de baixo, repetida); colunas retiradas x 216 e x 219 (meio dos
       arcos) → largura 15 (a do "o") e espessuras [4, 4, 4] no eixo central (o "e" tem [5, 4, 4]). Sem redimensionar.
  a  = variante A do "a" reconstruído (cg301a_a_variantes.py) — escolha ainda do Mike
Edições manuais: EDICOES_MANUAIS (glifo, y, coluna local, valor 0–9, motivo).
  build/venv/bin/python cg301a_glifos_autenticos.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402

EDICOES_MANUAIS = [
    ("v", 125, 9, 0, "pixel isolado de 0,11 herdado do y (no vão entre os braços)"),
    ("v", 129, 1, 0, "pixel isolado de 0,11: resíduo do r vizinho no original"),
    ("s", 124, 2, 0, "pixel isolado de 0,11 herdado do S (resíduo do rasterizador no ombro do arco)"),
    ("v", 137, 7, 4, "vértice: continuação da convergência dos braços (borda esq. avança ~0,6 px/linha como nas linhas 133–136)"),
    ("v", 137, 8, 9, "vértice"), ("v", 137, 9, 9, "vértice"), ("v", 137, 10, 9, "vértice"), ("v", 137, 11, 9, "vértice"), ("v", 137, 12, 9, "vértice"),
    ("v", 137, 13, 3, "vértice: borda dir. recua ~0,7 px/linha"),
    ("v", 138, 8, 2, "vértice na linha de base"), ("v", 138, 9, 9, "vértice"), ("v", 138, 10, 9, "vértice"), ("v", 138, 11, 9, "vértice"),
    ("v", 138, 12, 7, "vértice: base com ~4 px, como o pé estreito do v nas grotescas"),
]


def corte(W, x0, x1, y0=115, y1=141):
    return W[y0:y1, x0:x1 + 1].copy()


def construir():
    W = G.original_w(); g = {}; fonte = {}
    g["n"] = corte(W, 111, 128); g["i"] = corte(W, 328, 334); g["r"] = corte(W, 193, 206); g["e"] = corte(W, 175, 192)
    g["t"] = corte(W, 146, 158)                                                         # x 146 = ponta da barra do t (o "o" acaba em x 145)
    g["A"] = corte(W, 88, 110)
    l = corte(W, 158, 164); l[124 - 115:130 - 115, 6] = W[133, 164]; l[:, 0] = 0; g["l"] = l
    H = np.zeros((26, 19)); hs = l.copy()
    H[:, 0:7] = hs; H[:, 12:19] = np.maximum(H[:, 12:19], hs)
    barra = {125: W[128, 155], 126: 1.0, 127: 1.0, 128: 1.0, 129: 1.0, 130: W[128, 155]}  # perfil da barra do "t" (x 155: 0,44 / 1 / … / 0,44)
    for y, v in barra.items():
        H[y - 115, 6:13] = np.maximum(H[y - 115, 6:13], v)
    g["H"] = H
    v = corte(W, 269, 287); v[:, 0] = 0; v[137 - 115:, :] = 0                           # x 269 = resíduo do "r"; abaixo de 136 = cauda do y
    o = corte(W, 129, 145); oa = o.copy()
    pingo = {117: W[118, 329:335], 118: W[119, 329:335], 119: W[120, 329:335], 120: W[121, 329:335], 121: W[122, 329:335]}
    for k, (y, prof) in enumerate(sorted(pingo.items())):
        x0 = 10 - k                                                                    # 1 px por linha: topo à direita, base à esquerda
        for j, val in enumerate(prof):
            if 0 <= x0 + j < oa.shape[1]:
                oa[y - 115, x0 + j] = max(oa[y - 115, x0 + j], val)
    g["ó"] = oa
    S = corte(W, 209, 227); RET = (120, 123, 126, 129, 131, 133)
    manter = [y - 115 for y in range(115, 141) if y not in RET]
    s = np.vstack([np.zeros((len(RET), S.shape[1])), S[manter]])                       # realinha: S 117 → s 123 (linha de base 138 → 138)
    s = np.delete(s, [219 - 209, 216 - 209], axis=1); g["s"] = s                        # colunas x 216 e x 219 (meio dos arcos)
    g["a"] = np.load(G.DEST / "a_variantes.npz")["A"]
    g["v"] = v
    for nome, y, x, val, _ in EDICOES_MANUAIS:
        g[nome][y - 115, x] = val / 9
    return g


def mostra(nome, m):
    print(nome, "   col:", "".join(str(i % 10) for i in range(m.shape[1])))
    for y in range(m.shape[0]):
        lin = "".join(str(min(9, int(round(v * 9)))) if v > 0.02 else "." for v in m[y])
        if lin.strip("."):
            print(f"  {115 + y}", lin)


def main():
    g = construir()
    np.savez(G.DEST / "glifos_autenticos.npz", **{f"c{ord(c)}": m for c, m in g.items()})
    json.dump(dict(edicoes_manuais=[dict(glifo=a, y=b, x=c, valor=d, motivo=e) for a, b, c, d, e in EDICOES_MANUAIS]),
              open(G.DEST / "glifos_autenticos.json", "w"), indent=1, ensure_ascii=False)
    for c in ("H", "l", "v", "ó", "s"):
        mostra(c, g[c])


if __name__ == "__main__":
    main()
