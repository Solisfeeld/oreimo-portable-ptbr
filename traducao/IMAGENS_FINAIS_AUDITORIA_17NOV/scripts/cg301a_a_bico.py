#!/usr/bin/env python3
"""CG301A — "a" minúsculo (×4 em "História Alternativa"): CORREÇÃO MANUAL LOCALIZADA DO BICO SUPERIOR / FENDA (21/11). Só estudo.
Base: "a" extraído da referência PT (glifos_referencia_contorno.npz, ocorrência 1 = a da prévia). Corpo, bojo, miolo, haste, entalhe
da base, altura, largura e posição NÃO mudam.

DIAGNÓSTICO (mapa da referência em alta resolução):
  * o bico superior do "a" é um corte HORIZONTAL em y ≈ 128,25 da textura; abaixo dele há uma FENDA real de ~1,3 px até o topo do
    bojo (y ≈ 129,6), que vai do lado de fora (esquerda) até a haste;
  * em 1× a fenda cai entre duas linhas e vira DUAS LINHAS CINZA: 128 col. 1–7 = 1 3 4 4 4 4 3 (borda do bico) e 129 col. 5–9 =
    1 3 3 3 3 (névoa do topo do bojo) → nenhuma linha fica aberta e a abertura do "a" parece borrada/entupida;
  * mesmo mecanismo dos bicos do "s" (corte fracionário + fenda que não cabe inteira na grade); não é recorte nem WebP;
  * miolo (2–3 px) e o entalhe em "V" onde o bojo encontra a haste na base: FIÉIS à referência (conferidos no mapa) — não mexer.

DUAS SOLUÇÕES (nenhuma escolhida):
  A1 "bico nítido": a borda cinza do bico sai (linha 128 col. 1–7 → 0) → bico termina na borda do pixel (128,0) e a fenda fica
     ABERTA na linha 128 inteira (col. 0–9); o topo do bojo (linha 129) fica como está. Bico ~0,25 px mais fino que na referência.
  A2 "bico suave regular" (o acabamento da S2 aprovada no "s"): borda do bico uniforme 4/9 com pontas 3/9 (linha 128 col. 1–7) e a
     névoa do topo do bojo sai (linha 129 col. 5–9 → 0) → a fenda fica ABERTA na linha 129; topo do bojo começa nítido em 130,0
     (~0,4 px mais baixo que na referência).
Saídas: candidatas/_testes_CG30x/cg301a_glifos/a_bico.npz (atual, A1, A2) + a_bico.json
  build/venv/bin/python cg301a_a_bico.py
"""
import json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_s_bicos as SB  # noqa: E402

A1 = [*[(128, c, 0, "bico superior: borda cinza sob o corte (128,25) → corte nítido em 128,0; fenda aberta na linha 128") for c in range(1, 8)]]
A2 = [(128, 1, 3, "bico superior: ponta (AA 3/9, acabamento da S2)"),
      *[(128, c, 4, "bico superior: AA uniforme 4/9 (acabamento da S2)") for c in range(2, 7)],
      (128, 7, 3, "bico superior: ponta junto à fenda (AA 3/9)"),
      *[(129, c, 0, "névoa do topo do bojo na fenda (1–3/9) → fenda aberta na linha 129; topo do bojo nítido em 130,0") for c in range(5, 10)]]


def main():
    a = np.load(G.DEST / "glifos_referencia_contorno.npz")["c97_1"]
    a1, l1 = SB.aplicar(a, A1); a2, l2 = SB.aplicar(a, A2)
    nuc = lambda m: [int(x) for x in np.where((m > 0.5).any(0))[0][[0, -1]]]
    assert nuc(a) == nuc(a1) == nuc(a2)
    np.savez(G.DEST / "a_bico.npz", atual=a, A1=a1, A2=a2)
    json.dump(dict(A1=l1, A2=l2, nucleo_x=nuc(a), px_alterados=dict(A1=int((a1 != a).sum()), A2=int((a2 != a).sum()))),
              open(G.DEST / "a_bico.json", "w"), indent=1, ensure_ascii=False)
    for t, m in (("ATUAL", a), ("A1 bico nítido", a1), ("A2 bico suave regular", a2)):
        SB.mapa(m, t)
    print("px alterados: A1", int((a1 != a).sum()), "· A2", int((a2 != a).sum()), "· núcleo x", nuc(a))


if __name__ == "__main__":
    main()
