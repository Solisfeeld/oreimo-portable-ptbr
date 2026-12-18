#!/usr/bin/env python3
"""Retomada 16/11: posição do "Get!" JP × v10 (atual) × v11, pela máscara exata da letra (estilo do "Get!" e camada da
candidata): caixa, margens, meio da caixa, centroide e centro visual (x = média de meio e centroide; y = centroide).
  posicao_v10_v11.py DISCO K"""
import sys
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import numpy as np
disco, k = sys.argv[1], int(sys.argv[2])
if disco == "2":
    import disco2_imagens  # noqa: F401  (define COR_GET laranja e os caminhos do D2)
import ornamentos as orn
import refazer_pegou as rp, pegou_v9 as v9, pegou_v10 as v10, pegou_v11 as v11
est = orn.estilo_get(k, orn.novo(so_base=True) if (disco == "1" and k == 29) else None)
desce = 1.0 if disco == "2" else 2.0
def lin(nome, m):
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    vx, vy = v11.centro_visual(m)
    print(f"{k:>3} {nome:<9} x {x0:3d}–{x1:3d} (margens {x0:2d}/{128 - x1:2d})  y {y0}–{y1}  meio x {(x0 + x1) / 2:6.2f}  "
          f"centroide x {xs.mean() + .5:6.2f}  CENTRO VISUAL x {vx:6.2f} y {vy:6.2f}")
    return vx, vy
g = lin("JP Get!", est["miolo"])
v9.GLIFOS.update(v9._extrai()); al, ox, oy, _ = v10.o_novo()
v10.O_V9, v10.O_NOVO = v9.GLIFOS["o"], (al, ox, oy)
rp.FONTE_SEL, rp.ALARGA, rp.ALTURA = "nunito", (7, 7), 0.95
rp.palavra = lambda e, c, gg: v10.palavra_v10(0, c, gg)
cl, _, _ = rp.camada(est, 1.0, 24, 0.85, desce)
a = lin("v10", cl > 0.5)
print(f"{k:>3} v10 − Get!: dx {a[0] - g[0]:+.2f}  dy {a[1] - g[1]:+.2f}")
v11.O_NOVO = (al, ox, oy)
for c in (1.0,):
    v11.COND = c
    rp.palavra = v11.palavra_v11
    cl, _, _ = v11.camada_v11(est, 1.0, 24, 0.85, desce)
    b = lin(f"v11", cl > 0.5)
    print(f"{k:>3} v11 − Get!: dx {b[0] - g[0]:+.2f}  dy {b[1] - g[1]:+.2f}")
