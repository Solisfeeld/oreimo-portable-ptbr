#!/usr/bin/env python3
"""CG301A — RECONSTRUÇÃO DO "a" A PARTIR DE PARTES AUTÊNTICAS DO ORIGINAL (21/11, após a rejeição dos estudos de pena). Só estudo.
Cada pixel vem de uma letra inglesa original do próprio CG301A (cobertura exata — fundo liso), exceto as edições manuais listadas.
Caixa: 17 colunas (alinhada à caixa do "o", x 129–145), linhas y 121–140.
  * arco superior (y 122–127):  lado esquerdo e terminal = quarto superior esquerdo do "e" (x 175–183, deslocado 1 col.);
                                 lado direito até virar haste = ombro do "n" (x 118–127, deslocado 1 col.); onde os dois se cobrem, o maior valor;
  * abertura superior (y 128):  esquerda vazia (o terminal termina na borda do pixel, como o terminal do "S"); à direita, a haste;
  * barra do bojo (y 129–130):  traço superior do "o" (linhas 125–126, col. 0–12), que entra na haste;
  * topo do miolo (y 131):       linha 128 do "o" (topo ARREDONDADO do miolo do o: "9999992.3"); col. 10–12 da linha 127 (barra → haste).
                                 (variante A, preservada: y 131 = linha 127 do "o" → miolo de topo reto, retangular — descartada)
  * miolo e lados do bojo (y 132–133): lados do "o" (linhas 129 e 131, col. 0–9) — trecho vertical, as linhas 130/132 do "o" (idênticas
                                 às vizinhas) ficam de fora para o bojo caber em 16 linhas sem achatar curva nenhuma;
  * fechamento do miolo, base e ultrapassagem (y 134–139): "o" linhas 134–139 (col. 0–12), exatas;
  * haste direita (y 128–138):  haste direita do "n" (x 122–127, deslocada 1 col.), 5 px, pé reto na linha 138.
Edições manuais: ver EDICOES (cada uma com o motivo).
  build/venv/bin/python cg301a_a_reconstrucao.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402

Y0 = 121; H = 20; L = 17
EDICOES = [            # (y, x, valor 0–9, motivo) — depois da inspeção pixel a pixel
    (125, 0, 0, "pixel fantasma de antisserrilhado herdado do 'e' (no 'e' a curva continua para baixo e ele se dilui; no 'a' o terminal termina "
                "ali e o pixel ficaria solto à esquerda)"),
    (123, 6, 6, "topo do arco: os picos do 'e' e do 'n' se somavam fora de fase (1477676763); alisado para uma só curva, no padrão do topo do 'o' (3677763)"),
    (123, 8, 7, "idem"),
]


def montar():
    W = G.original_w(); a = np.zeros((H, L)); fonte = np.full((H, L), ".", dtype="<U1")
    def put(y, x, v, f):
        if 0 <= x < L and v > a[y - Y0, x]:
            a[y - Y0, x] = v; fonte[y - Y0, x] = f
    for y in range(122, 128):
        for xs in range(175, 184):                       # e, quarto superior esquerdo → col. xs − 176
            put(y, xs - 176, W[y, xs], "e")
        for xs in range(118, 128):                       # n, ombro → col. xs − 112
            put(y, xs - 112, W[y, xs], "n")
    for y in range(128, 139):                            # haste do n → col. xs − 112 (x 122–127 → col. 10–15); na linha 128 também o
        for xs in range(121 if y == 128 else 122, 128):  # canto interno arco/haste do n (x 121 = 0,22)
            put(y, xs - 112, W[y, xs], "n")
    for yd, ys in ((129, 125), (130, 126)):              # barra do bojo = topo do o
        for c in range(0, 13):
            put(yd, c, W[ys, 129 + c], "o")
    for c in range(0, 13):                               # y 131: topo ARREDONDADO do miolo = linha 128 do o (col. 0–9: "9999992.3");
        put(131, c, W[128 if c < 10 else 127, 129 + c], "o")   # col. 10–12 = linha 127 do o (barra entrando na haste)
    for yd, ys in ((132, 129), (133, 131)):              # lados do o + miolo
        for c in range(0, 10):
            put(yd, c, W[ys, 129 + c], "o")
    for yd in range(134, 140):                           # fechamento + base + ultrapassagem
        for c in range(0, 13):
            put(yd, c, W[yd, 129 + c], "o")
    for y, x, v, _ in EDICOES:
        a[y - Y0, x] = v / 9; fonte[y - Y0, x] = "M"
    return a, fonte


def main():
    a, fonte = montar()
    print("     col: " + "".join(str(i % 10) for i in range(L)) + "      origem (e/n/o = original · M = manual)")
    for y in range(H):
        print(f"  {Y0 + y}    " + "".join(str(min(9, int(round(v * 9)))) if v > 0.02 else "." for v in a[y]) + "      " + "".join(fonte[y]))
    m = np.zeros((26, L)); m[Y0 - 115:Y0 - 115 + H] = a
    np.save(G.DEST / "a_reconstruido.npy", m)
    json.dump(dict(edicoes=[dict(y=y, x=x, valor=v, motivo=t) for y, x, v, t in EDICOES]), open(G.DEST / "a_reconstruido.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
