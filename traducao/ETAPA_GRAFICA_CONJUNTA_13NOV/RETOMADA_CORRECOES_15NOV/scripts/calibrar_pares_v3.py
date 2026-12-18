#!/usr/bin/env python3
"""Retomada 17/11 — calibra o ajuste de cada par (px inteiros) da v3 na palavra GIRADA final: da esquerda para a direita,
o k ∈ [−3, +1] cujo vão óptico (medir_legendas.vaos_opticos, mesma régua das legendas inglesas) fica mais perto de ALVO_V,
sem baixar de MIN_V nem fundir letras. Régua EN: mediana 0,53–0,60 px (×1,13 na escala do PT ≈ 0,60–0,68), letras sem
encostar."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import titulo_v3 as t  # noqa: E402
import medir_legendas as ml  # noqa: E402
ALVO_V, MIN_V = float(sys.argv[1]) if len(sys.argv) > 1 else 0.8, float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
f = t._fonte()
res = {}
for li, txt in t.AMOSTRA.items():
    ks = []
    for i in range(1, len(txt)):
        melhor = None
        for k in range(-3, 2):
            t.PARES[txt] = ks + [k] + [0] * (len(txt) - 2 - len(ks))
            m = t.girar(t.linha_nova(txt, f)[0], t.ANG[li])
            vo = ml.vaos_opticos(np.pad(m, 4), -t.ANG[li])
            vo = vo[1:] if len(vo) >= len(txt) else vo        # o 1º vale é a borda (como na medição do EN)
            if len(vo) < len(txt) - 1: continue               # letras fundidas
            v = vo[i - 1]
            if v < MIN_V: continue
            sc = (abs(v - ALVO_V), -k)
            if melhor is None or sc < melhor[0]: melhor = (sc, k, v)
        ks.append(melhor[1] if melhor else 0)
    t.PARES[txt] = ks
    m = t.girar(t.linha_nova(txt, f)[0], t.ANG[li]); vo = ml.vaos_opticos(np.pad(m, 4), -t.ANG[li])[1:]
    res[txt] = ks
    print(f"{txt}: pares {[txt[i:i + 2] for i in range(len(txt) - 1)]} ajustes {ks}  vãos {np.round(vo, 2).tolist()} mediana {np.median(vo):.2f}")
print("PARES =", res)
