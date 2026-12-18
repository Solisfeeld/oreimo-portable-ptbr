#!/usr/bin/env python3
"""CG301A — "H": QUINAS INTERNAS DA BARRA (21/11). Só estudo; nada aprovado.
Base: "H" extraído da referência PT (contorno 0,5). Hastes, altura, largura, linha de base, barra e proporções NÃO mudam.
DIAGNÓSTICO:
  * a fonte original tem quinas internas VIVAS: na junção barra/haste do "t" e na barra do "A" o valor da quina é só a mistura
    (haste + barra), sem preenchimento extra;
  * no "H" a borda de CIMA da barra (linha 125, col. 7–12) está 6 3 2 2 2 5 (nonos): as duas quinas saíram arredondadas pelo desfoque
    da referência (na imagem em alta resolução a borda da barra encosta nas hastes com uma rampa de ~3 px — o limiar 0,5 transforma
    isso num pequeno filete). Quina viva = haste da coluna + (1 − haste) × borda da barra (2/9, medida no centro da barra):
      col. 7 = 3/9 + 6/9 × 2/9 ≈ 4/9 · col. 8 = 2/9 · col. 12 = 1/9 + 8/9 × 2/9 ≈ 3/9  →  4 2 2 2 2 3;
  * a borda de BAIXO (linha 130: 7 6 6 6 6 7) já bate com quina viva (col. 7: 3/9 + 6/9 × 6/9 ≈ 7/9; col. 12 ≈ 6,3/9 → 7 está a
    menos de 1/9): não mexer;
  * base: haste esq. 7–8/9 na linha 138 × haste dir. 9/9 + 1/9 na 139 (~0,15 px) e topo 3/9 nas duas — imperceptível; não mexer.
H1 = só as 3 quinas de cima (col. 7, 8, 12 da linha 125). Saída: H_quinas.npz / H_quinas.json
  build/venv/bin/python cg301a_H_quinas.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_s_bicos as SB  # noqa: E402

H1 = [(125, 7, 4, "quina interna sup. esq. da barra: viva = 3/9 (haste) + 6/9 × 2/9 (borda da barra) ≈ 4/9 (era 6/9: filete do desfoque)"),
      (125, 8, 2, "vizinha da quina sup. esq.: = borda da barra 2/9 (era 3/9)"),
      (125, 12, 3, "quina interna sup. dir.: viva = 1/9 (haste) + 8/9 × 2/9 ≈ 3/9 (era 5/9)")]


def main():
    h = np.load(G.DEST / "glifos_referencia_contorno.npz")["c72_1"]; h1, log = SB.aplicar(h, H1)
    nuc = lambda m: [int(x) for x in np.where((m > 0.5).any(0))[0][[0, -1]]]
    assert nuc(h) == nuc(h1)
    np.savez(G.DEST / "H_quinas.npz", atual=h, H1=h1)
    json.dump(dict(H1=log, nucleo_x=nuc(h), px_alterados=int((h1 != h).sum()),
                   variacao_max_cobertura=round(float(np.abs(h1 - h).max()), 3)), open(G.DEST / "H_quinas.json", "w"), indent=1, ensure_ascii=False)
    SB.mapa(h, "ATUAL"); SB.mapa(h1, "H1 quinas vivas")
    print("px alterados", int((h1 != h).sum()), "· maior variação", round(float(np.abs(h1 - h).max()), 3))


if __name__ == "__main__":
    main()
