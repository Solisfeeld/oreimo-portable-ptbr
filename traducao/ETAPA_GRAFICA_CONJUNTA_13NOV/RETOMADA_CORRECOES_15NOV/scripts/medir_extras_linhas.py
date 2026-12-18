#!/usr/bin/env python3
"""Retomada 16/11 — complemento do medir_extras.py: por LINHA de texto (os rótulos de 2 linhas separados pela linha de
menor tinta entre as duas), altura da linha (topo–base, cobertura ≥ 0,5, sem acento: o acento é um componente separado
acima), espessura efetiva das hastes (soma da cobertura de cada corrida horizontal curta — < 2,6 px — nas linhas do meio
da faixa das maiúsculas; mediana), largura e posição vertical (topo/base na textura)."""
import sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import medir_extras as me  # noqa: E402

for disco, ver, arq, y0, centros, rotulos in me.CASOS:
    a = np.array(Image.open(arq).convert("RGBA")).astype(float)
    al = a[..., 3] / 255; rgb = a[..., :3]
    t_all = np.where(rgb[..., 0] - rgb[..., 2] > 40, al, 0); t_all[:y0] = 0
    for c, rot in zip(centros, rotulos):
        x0, x1 = int(max(0, c - 28)), int(min(a.shape[1], c + 28))
        t = t_all[:, x0:x1]
        soma = t.sum(1)
        ys = np.where(soma > 0.05)[0]
        if len(ys) == 0: continue
        nl = 2 if "/" in rot else 1
        if nl == 2:
            meio = ys.min() + int(np.argmin(soma[ys.min() + 4: ys.max() - 3])) + 4
            faixas = [(ys.min(), meio), (meio, ys.max() + 1)]
        else:
            faixas = [(ys.min(), ys.max() + 1)]
        nomes = rot.replace(" / ", "/").split("/")
        for (f0, f1), nome in zip(faixas, nomes):
            b = t[f0:f1]
            m = (b >= 0.35).astype(np.uint8)
            n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
            # acentos/pontos: componentes pequenos cujo pé fica acima da metade da faixa
            corpo = np.zeros_like(m, bool)
            hmax = max(st[i, 3] for i in range(1, n)) if n > 1 else 0
            for i in range(1, n):
                if st[i, 3] >= 0.6 * hmax: corpo |= lab == i
            rr = np.where(corpo.any(1))[0]; cc = np.where((b >= 0.25).any(0))[0]
            topo, base = f0 + rr.min(), f0 + rr.max() + 1
            alt = rr.max() + 1 - rr.min()
            esp = []
            for y in range(rr.min() + alt // 4, rr.max() + 1 - alt // 4):
                lin = b[y]; on = lin >= 0.2; x = 0
                while x < len(lin):
                    if on[x]:
                        s = x
                        while x < len(lin) and on[x]: x += 1
                        w = lin[s:x].sum()
                        if w < 2.6: esp.append(w)
                    x += 1
            print(f"{disco} {ver:<6} {nome:<16} linha y {topo}–{base} (altura {alt})  largura {cc.max() + 1 - cc.min():>2}  "
                  f"haste efetiva {np.median(esp) if esp else float('nan'):.2f} px (n={len(esp)})")
