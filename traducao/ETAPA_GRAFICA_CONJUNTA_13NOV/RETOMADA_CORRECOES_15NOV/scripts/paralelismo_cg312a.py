#!/usr/bin/env python3
"""Retomada 17/11 — CG312A: paralelismo cabeçalho × "SALA DE CONSELHOS" (só leitura).
Na alta resolução do lettering (ref do Figma, já com as transformações da versão), por grupo:
  base de "Kousaka Daisuke," e de "NA PORRADA" = reta robusta pelos pés das colunas (rejeita o que fica abaixo: vírgula,
  respingos); topo de "SALA DE CONSELHOS" = reta robusta pelo alto das colunas com tinta contínua ≥ 8 px da ref (respingos
  soltos e pingos não entram; rejeita o que fica acima). Ângulos em graus (+ = sobe para a direita); vão medido nas
  colunas de "NA PORRADA" (ref e px do jogo, × 0,2585).
  paralelismo_cg312a.py MODULO (cg312a_v8 | cg312a_v9)"""
import importlib, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
S = 0.2585


def reta(xs, ys, rejeita):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float); m = np.ones(len(xs), bool)
    for _ in range(10):
        p = np.polyfit(xs[m], ys[m], 1); r = ys - np.polyval(p, xs)
        s = max(1.0, 1.4826 * np.median(np.abs(r[m])))
        m = ((r < 1.5 * s) if rejeita == "abaixo" else (r > -1.5 * s)) & (np.abs(r) < 3 * s)
    return p, m


def ang(p): return float(-np.degrees(np.arctan(p[0])))


def medir(mod):
    m = importlib.import_module(mod)
    a, G = m.tinta_v8() if hasattr(m, "tinta_v8") and not hasattr(m, "tinta_v9") else m.tinta_v9()
    k = a > 0.5
    cab, sala = k & (G == 0), k & (G == 1)
    xs_c = np.nonzero(cab.any(0))[0]
    # corte Kousaka|NA: o vão mais largo do cabeçalho na metade direita do nome
    cols = cab.any(0); vaos = []; x = xs_c.min()
    while x < xs_c.max():
        if not cols[x]:
            s0 = x
            while not cols[x]: x += 1
            vaos.append((x - s0, s0, x))
        x += 1
    vaos_ord = sorted(v for v in vaos if v[1] > xs_c.min() + 0.3 * (xs_c.max() - xs_c.min()))
    corte = max(vaos_ord)[1] if vaos_ord else xs_c.mean()
    res = {}
    for nome, sel in (("Kousaka Daisuke,", cab & (np.arange(k.shape[1])[None] < corte)), ("NA PORRADA", cab & (np.arange(k.shape[1])[None] >= corte))):
        xs, ys = [], []
        for x in np.nonzero(sel.any(0))[0]:
            c = np.nonzero(sel[:, x])[0]; xs.append(x); ys.append(c.max())
        p, mm = reta(xs, ys, "abaixo"); res[nome] = (p, min(xs), max(xs))
    xs, ys = [], []
    for x in np.nonzero(sala.any(0))[0]:
        c = sala[:, x].astype(int)
        # alto da primeira corrida contínua ≥ 8 px
        run = 0
        for y in range(c.size):
            run = run + 1 if c[y] else 0
            if run >= 8: xs.append(x); ys.append(y - 7); break
    p, mm = reta(xs, ys, "acima"); res["SALA (topo)"] = (p, min(xs), max(xs))
    pn = res["NA PORRADA"][0]; ps = res["SALA (topo)"][0]
    x0, x1 = res["NA PORRADA"][1], res["NA PORRADA"][2]
    vao = lambda x: (np.polyval(ps, x) - np.polyval(pn, x))
    print(f"{mod}:")
    for nome, (p, a0, a1) in res.items():
        print(f"   {nome:18s} ângulo {ang(p):+.2f}°  (x ref {a0}–{a1})")
    print(f"   vão NA PORRADA → SALA: início {vao(x0):.1f} ref ({vao(x0) * S:.2f} px do jogo) · fim {vao(x1):.1f} ref ({vao(x1) * S:.2f} px) · "
          f"diferença {abs(vao(x1) - vao(x0)) * S:.2f} px do jogo")
    print(f"   base Kousaka × base NA: {ang(res['Kousaka Daisuke,'][0]) - ang(pn):+.2f}°; NA × SALA: {ang(pn) - ang(ps):+.2f}°")
    return res


if __name__ == "__main__":
    for mod in sys.argv[1:]:
        medir(mod)
