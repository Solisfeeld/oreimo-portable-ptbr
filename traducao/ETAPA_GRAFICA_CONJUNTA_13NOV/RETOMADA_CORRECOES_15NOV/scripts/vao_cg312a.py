#!/usr/bin/env python3
"""Retomada 17/11 — CG312A: VÃO entre o pé do cabeçalho e o topo de "SALA DE CONSELHOS", coluna a coluna (só leitura).
Ref do Figma (alta resolução) da versão: pé = linha mais baixa de tinta do cabeçalho na coluna; topo do SALA = início da 1ª
corrida de tinta ≥ 12 px da ref (respingos e pingos não contam); cada perfil suavizado por mediana móvel (61 px da ref ≈ 1
letra) e o vão amostrado ao longo da largura. Valores em px do jogo (× 0,2585). Também as retas (+ = sobe p/ direita) do pé
de "Kousaka Daisuke," (x ref 72–724), de "NA PORRADA" (747–1407) e do topo do SALA sob o cabeçalho.
  vao_cg312a.py cg312a_v8 [cg312a_v9]"""
import importlib, sys
from pathlib import Path
import numpy as np
from scipy.ndimage import median_filter
sys.path.insert(0, str(Path(__file__).resolve().parent))
S = 0.2585


def perfis(mod):
    m = importlib.import_module(mod)
    a, G = (m.tinta_v9 if hasattr(m, "tinta_v9") else m.tinta_v8)()
    k = a > 0.5
    cab, sala = k & (G == 0), k & (G == 1)
    W = k.shape[1]
    pe = np.full(W, np.nan); topo = np.full(W, np.nan)
    for x in range(W):
        c = np.nonzero(cab[:, x])[0]
        if len(c): pe[x] = c.max()
        s = sala[:, x].astype(np.int32)
        if s.any():
            run = 0
            for y in np.nonzero(s)[0][0] + np.arange(s.size - np.nonzero(s)[0][0]):
                run = run + 1 if s[y] else 0
                if run >= 12: topo[x] = y - 11; break
    return pe, topo


def suav(v, w=61):
    ok = ~np.isnan(v); out = np.full_like(v, np.nan)
    idx = np.nonzero(ok)[0]
    if len(idx): out[idx] = median_filter(v[idx], size=w, mode="nearest")
    return out


def reta(xs, ys):
    ok = ~np.isnan(ys); p = np.polyfit(xs[ok], ys[ok], 1); return p, float(-np.degrees(np.arctan(p[0])))


if __name__ == "__main__":
    for mod in sys.argv[1:]:
        pe, topo = perfis(mod)
        pe_s, topo_s = suav(pe), suav(topo)
        xs = np.arange(pe.size)
        print(f"{mod}:")
        for nome, (x0, x1) in (("Kousaka Daisuke,", (72, 724)), ("NA PORRADA", (747, 1407))):
            sl = slice(x0, x1 + 1)
            _, apé = reta(xs[sl], pe_s[sl]); _, atopo = reta(xs[sl], topo_s[sl])
            amostras = [int(v) for v in np.linspace(x0 + 20, x1 - 20, 6)]
            vaos = [(topo_s[x] - pe_s[x]) * S for x in amostras]
            print(f"   {nome:17s} pé {apé:+.2f}° · topo do SALA embaixo {atopo:+.2f}° · vão (esq→dir) " + " ".join(f"{v:5.1f}" for v in vaos) +
                  f"  px · variação {vaos[-1] - vaos[0]:+.1f}")
        sl = slice(72, 1408)
        g = (topo_s - pe_s)[sl] * S; ok = ~np.isnan(g); p = np.polyfit(xs[sl][ok], g[ok], 1)
        print(f"   cabeçalho inteiro: vão {np.nanmedian(g[:200]):.1f} px (esq.) → {np.nanmedian(g[-200:]):.1f} px (dir.); tendência {p[0] * 1336:+.2f} px")
