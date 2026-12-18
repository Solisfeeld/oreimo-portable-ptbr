#!/usr/bin/env python3
"""CG301A — CORREÇÃO MANUAL LOCALIZADA DOS DOIS BICOS DO "s" (21/11). Só estudo; nada promovido.
Base: "s" extraído da referência PT (glifos_referencia_contorno.npz, ocorrência 1 = a da prévia). Só os pixels dos bicos mudam;
corpo, curvas, altura, largura, posição, espaçamento e os demais glifos ficam como estão.

DIAGNÓSTICO (cg301a_s_bicos.py imprime os mapas):
  * na referência os bicos são CORTES HORIZONTAIS e cada abertura é um "olho" redondo com uma FENDA finíssima (~1–2 px da referência
    ≈ 0,3 px da textura): a de cima corre para a direita POR BAIXO do bico superior; a de baixo corre para a esquerda POR CIMA do
    bico inferior;
  * o corte do bico superior cai em y ≈ 128,7 da textura e o do inferior em y ≈ 133,4 (frações de pixel): integrados por área, viram
    uma linha CINZA IRREGULAR — linha 128 col. 10–15 = 5 7 7 7 7 5 (nonos) e linha 133 col. 1–7 = 3 4 4 4 7 7 3 — que funde bico e
    fenda (a fenda de 0,3 px não cabe na grade) e "entope" a abertura;
  * não é perda de pixels no recorte nem efeito do WebP (o limiar 0,5 tira a rampa de desfoque e põe a borda no lugar certo): é a
    posição fracionária do corte + a fenda mais fina que 1 px. O "S" inglês original tem os cortes EXATAMENTE na borda do pixel
    (linhas 123 e 132: bicos nítidos); o "e" original tem um corte fracionário renderizado como linha UNIFORME de 0,44 (4/9);
  * pixel solto (127, col. 17) = 0,11: antisserrilhado do "t" vizinho que entrou pela dilatação de 6 px da máscara (recorte).

DUAS SOLUÇÕES (nenhuma escolhida):
  S1 "corte nítido" (como os bicos do "S" original): a linha cinza sai → bico termina na borda do pixel (superior em 128,0; inferior
     começa em 134,0) e a fenda fica aberta com 1 px, ligando o olho ao lado de fora como na referência. Bicos ~0,6–0,7 px mais
     finos que na referência (a fenda de 0,3 px precisa de 1 px para existir em 1×).
  S2 "corte suave regular" (como o bico do "e" original): a linha cinza irregular vira antisserrilhado UNIFORME (4/9, pontas 3/9) e a
     fenda fica visível como verde parcial; espessura do bico mais perto da referência; borda menos nítida.
Saídas: candidatas/_testes_CG30x/cg301a_glifos/s_bicos.npz (atual, S1, S2) + s_bicos.json (cada pixel editado: antes → depois, motivo)
  build/venv/bin/python cg301a_s_bicos.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402

# (linha y, coluna local, valor em nonos) — coluna local = coluna do glifo s extraído (caixa 19 col.)
COMUNS = [(127, 17, 0, "pixel solto: antisserrilhado do 't' vizinho (dilatação da máscara)")]
S1 = COMUNS + [
    *[(128, c, 0, "bico superior: linha cinza sob o corte (128,7) → corte nítido em 128,0; fenda de 1 px aberta sob o bico") for c in range(10, 16)],
    *[(133, c, 0, "bico inferior: linha cinza sobre o corte (133,4) → corte nítido em 134,0; fenda de 1 px aberta sobre o bico") for c in range(1, 8)],
]
S2 = COMUNS + [
    (128, 10, 3, "bico superior: AA uniforme do corte (ponta junto ao olho)"),
    *[(128, c, 4, "bico superior: AA uniforme 4/9 (como o corte do 'e' original)") for c in range(11, 15)],
    (128, 15, 3, "bico superior: AA da ponta (canto do corte)"),
    (133, 1, 3, "bico inferior: AA da ponta (canto do corte)"),
    *[(133, c, 4, "bico inferior: AA uniforme 4/9 (como o corte do 'e' original)") for c in range(2, 7)],
    (133, 7, 0, "bico inferior: fenda aberta entre o bico e o olho (era 3/9, entupia a ligação)"),
]


def base():
    return np.load(G.DEST / "glifos_referencia_contorno.npz")["c115_1"]


def aplicar(s, ed):
    m = s.copy(); log = []
    for y, c, v, motivo in ed:
        antes = m[y - 115, c]; m[y - 115, c] = v / 9
        log.append(dict(y=y, coluna=c, antes=round(float(antes), 3), antes_nonos=int(round(antes * 9)), depois=round(v / 9, 3), depois_nonos=v, motivo=motivo))
    return m, log


def mapa(m, titulo):
    print(titulo, "  col:", "".join(str(i % 10) for i in range(m.shape[1])))
    for y in range(m.shape[0]):
        l = "".join(str(min(9, int(round(v * 9)))) if v > 0.02 else "." for v in m[y])
        if l.strip("."):
            print(f"  {115 + y}", l)


def main():
    s = base(); s1, l1 = aplicar(s, S1); s2, l2 = aplicar(s, S2)
    nuc = lambda m: [int(x) for x in np.where((m > 0.5).any(0))[0][[0, -1]]]
    assert nuc(s) == nuc(s1) == nuc(s2), "a largura/posição do núcleo não pode mudar"
    np.savez(G.DEST / "s_bicos.npz", atual=s, S1=s1, S2=s2)
    json.dump(dict(S1=l1, S2=l2, nucleo_x=nuc(s), px_alterados=dict(S1=int((s1 != s).sum()), S2=int((s2 != s).sum()))),
              open(G.DEST / "s_bicos.json", "w"), indent=1, ensure_ascii=False)
    for t, m in (("ATUAL", s), ("S1 corte nítido", s1), ("S2 corte suave regular", s2)):
        mapa(m, t)
    print("px alterados: S1", int((s1 != s).sum()), "· S2", int((s2 != s).sum()), "· núcleo x", nuc(s))


if __name__ == "__main__":
    main()
