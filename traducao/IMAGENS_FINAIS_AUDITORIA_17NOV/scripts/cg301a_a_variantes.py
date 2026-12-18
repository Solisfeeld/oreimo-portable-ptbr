#!/usr/bin/env python3
"""CG301A — três variantes do "a" reconstruído (21/11), com edições LOCALIZADAS só na barra do bojo e no miolo (y 129–134, col. 0–10).
O resto do glifo é o "a" reconstruído com partes autênticas (cg301a_a_reconstrucao.py), idêntico nas três.
  A — atual: barra = topo do "o" (linhas 125–126), topo arredondado do miolo = linha 128 do "o" → barra 2 px no centro.
  B — barra 3 px: barra = topo do "o" (linhas 125–127, as 3 linhas do traço), topo arredondado = linha 128 do "o" uma linha abaixo, lados
      = linha 131 do "o", fechamento = linha 134 do "o" → miolo menor, ainda arredondado (só linhas autênticas).
  C — refinamento óptico manual: barra de espessura variável (≈2 px à esquerda, onde vira o lado do bojo; ≈3 px junto à haste) e miolo
      em gota (mais largo embaixo/à esquerda, afinando para a junção com a haste); pixels escritos à mão (lista abaixo), sem geração.
Saída: candidatas/_testes_CG30x/cg301a_glifos/a_variantes.npz
  build/venv/bin/python cg301a_a_variantes.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402
import cg301a_a_reconstrucao as R  # noqa: E402

# linhas 129–134, col. 0–10 (0–9 = cobertura em nonos; "." = verde). Col. 11+ = haste do "n" (igual nas três).
B_LINHAS = {129: "..39999999999", 130: ".189999999999", 131: ".699999989999", 132: ".9999992.3799", 133: "4999995...799", 134: ".899999426999"}
C_LINHAS = {   # manual — motivo por linha
    129: "..39999999999",   # topo da barra = topo do "o" (inalterado)
    130: ".189999999999",   # 2ª linha da barra (inalterada)
    131: ".999999149999",   # 3ª linha da barra crescendo para a DIREITA: col. 7 = 1, col. 8 = 4, col. 9 = 9 → barra ≈2 / 2,4 / 3,5 px
                            # sobre o miolo (fina à esquerda, onde vira o lado do bojo; mais grossa junto à haste, como nas grotescas)
    132: "2999997..5799",   # miolo: col. 7–8 abertas, col. 9 = 5 (o topo do miolo desce junto à haste: "aperto" da junção)
    133: "4999995...799",   # miolo com 3 col. = lados do "o" (linha 131 do "o"), inalterado
    134: ".899999426999",   # fechamento = linha 134 do "o", inalterado
}


def aplicar(base, linhas):
    m = base.copy()
    for y, s in linhas.items():
        for x, ch in enumerate(s):
            if x <= 10:
                m[y - 115, x] = 0.0 if ch == "." else int(ch) / 9
    return m


def main():
    R.main()                                   # garante o "a" reconstruído atual (= A)
    A = np.load(G.DEST / "a_reconstruido.npy"); B = aplicar(A, B_LINHAS); Cv = aplicar(A, C_LINHAS)
    np.savez(G.DEST / "a_variantes.npz", A=A, B=B, C=Cv)
    for nome, m in (("A", A), ("B", B), ("C", Cv)):
        print(nome)
        for y in range(127, 140):
            print(f"  {y}", "".join(str(min(9, int(round(v * 9)))) if v > 0.02 else "." for v in m[y - 115]))


if __name__ == "__main__":
    main()
