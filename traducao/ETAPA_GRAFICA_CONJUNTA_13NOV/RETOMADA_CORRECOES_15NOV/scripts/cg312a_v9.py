#!/usr/bin/env python3
"""Retomada 17/11 — CG312A v9: a v8 com SÓ o paralelismo do cabeçalho corrigido (pedido do Mike, 17/11).
Medido na v8 (scripts/vao_cg312a.py e paralelismo_cg312a.py, na alta resolução do lettering):
  "SALA DE CONSELHOS" praticamente reto (topo sob o cabeçalho −0,26°, base +0,20°); "Kousaka Daisuke," −0,27° (paralelo);
  "NA PORRADA" +0,69° (sobe para a direita — a leve quebra já existia no lettering do Figma e foi ampliada) → o vão até o
  título abre para a direita.
Medido também em 1× (o que se vê): pé de "Kousaka" +0,02°, pé de "NA PORRADA" +0,58° e 1,6–3,4 px MAIS ALTO que o prolongamento
da base de "Kousaka" (degrau de 1,8 px já no início) — o título "SALA DE CONSELHOS" é horizontal (envelope do topo −0,6…+0,4°
conforme a janela, média ≈ 0).
v9: "NA PORRADA" girado ROT graus em torno do ponto esquerdo da sua base (x 747, y 197,5 da ref) e descido DY até o pé
coincidir com a base de "Kousaka Daisuke," (mesma base, como no JP e no EN) — o cabeçalho vira uma linha reta, paralela ao
título. Nada mais muda (tamanho, desenho, proporção,
sem os dois-pontos, linhas grandes, papel, falhas: = v8).
  cg312a_v9.py SAIDA.png [--rot -0.50]"""
import sys
from pathlib import Path
import cv2
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cg312a_v5 as c, cg312a_v8 as v8  # noqa: E402

ROT = -0.50                       # graus (− = a ponta direita desce); calibrado em 1×: pé do NA = pé do Kousaka (≈ 0°)
DY = 6.9                          # ref px (+ = desce): assenta o pé do NA na base do Kousaka (degrau de 1,8 px no jogo na v8)
PIVO = (747.0, 197.5)             # ref: início de "NA PORRADA" na v8, base comum
X_NA = 740                        # ref: tudo do cabeçalho a partir daqui é "NA PORRADA" (vírgula termina antes de 730)


def tinta_v9():
    a, G = v8.tinta_v8()
    xs = np.arange(a.shape[1])[None, :]
    na = (G == 0) & (xs >= X_NA)
    fonte = np.where(na, a, 0).astype(np.float32)
    M = cv2.getRotationMatrix2D(PIVO, ROT, 1.0)       # ângulo + = anti-horário na tela; − = horário (direita desce)
    M[1, 2] += DY
    novo = np.clip(cv2.warpAffine(fonte, M, (a.shape[1], a.shape[0]), flags=cv2.INTER_CUBIC), 0, 1)
    a2 = np.maximum(np.where(na, 0, a), novo).astype(np.float32)
    G2 = G.copy(); G2[na] = -1; G2[novo > 0.02] = 0
    print(f"  'NA PORRADA' girado {ROT:+.2f}° em torno de {PIVO} (ref) e descido {DY} px da ref")
    return a2, G2


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--rot" in args:
        i = args.index("--rot"); ROT = float(args[i + 1]); del args[i:i + 2]
    sys.argv = [sys.argv[0]] + args
    c.tinta_ref = tinta_v9
    c.main()
