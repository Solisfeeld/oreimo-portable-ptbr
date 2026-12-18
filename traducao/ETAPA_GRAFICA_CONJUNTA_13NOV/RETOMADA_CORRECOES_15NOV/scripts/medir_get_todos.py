#!/usr/bin/env python3
"""Retomada 16/11 — v12: mede (só leitura) o "Get!" JP de TODOS os cut-ins de um disco: caixa da letra (miolo), altura,
largura, centro visual (x = média do meio da caixa com o centroide; y = centroide), espessura do contorno e sombra (dx, dy, σ).
Sem o CUT_ORN47 (correção manual do Mike).  medir_get_todos.py DISCO SAIDA.json"""
import json, sys
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import numpy as np

disco, saida = sys.argv[1], sys.argv[2]
if disco == "2":
    import disco2_imagens as d2
    import ornamentos as o
    ks, artes = list(d2.CUTS), {}
else:
    import ornamentos as o
    ks = [k for k in range(1, 65) if k != 47]
    artes = {29: o.novo(so_base=True)}
res = {}
for k in ks:
    est = o.estilo_get(k, artes.get(k))
    m = est["miolo"]
    ys, xs = np.where(m)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max() + 1), int(ys.min()), int(ys.max() + 1)
    res[k] = dict(x0=x0, x1=x1, y0=y0, y1=y1, larg=x1 - x0, alt=y1 - y0,
                  cvx=round(((x0 + x1) / 2 + xs.mean() + 0.5) / 2, 3), cvy=round(float(ys.mean() + 0.5), 3),
                  esp=float(est["espessura"]), sombra=[float(v) for v in est["sombra"]])
    print(k, res[k], flush=True)
json.dump(res, open(saida, "w"), indent=1)
