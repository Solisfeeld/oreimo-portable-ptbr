#!/usr/bin/env python3
"""CG301A — MÉTRICAS da tipografia inglesa original e dos glifos portugueses em estudo (21/11). Só leitura / medição.
Por glifo (cobertura w = fração de branco sobre o verde, exata porque o fundo é liso):
  núcleo (w > 0,5) e tinta (w > 0,1): colunas e linhas ocupadas → largura, altura, topo, base, ascendente/descendente;
  hastes retas: comprimentos das sequências horizontais de núcleo numa linha do meio da altura-x (y 131) e, nas maiúsculas, também y 127;
  curvas: espessura vertical (linhas de núcleo) na coluna central → topo / meio / base;
  contraformas: regiões de w < 0,3 FECHADAS (não ligadas à borda da caixa) → área e caixa; aberturas = regiões w < 0,3 ligadas à borda
               entre traços (não medidas como contraforma);
  antisserrilhado: nº de pixels intermediários (0,1 < w < 0,9) e a razão intermediários / núcleo (perfil de borda).
Pares: vão entre núcleos (por linha, mínimo) e vão efetivo (fundo real entre núcleos, média das linhas), espaço entre palavras.
Saída: candidatas/_testes_CG30x/cg301a_glifos/metricas.tsv + metricas.json
  build/venv/bin/python cg301a_metricas.py
"""
import json, sys
from collections import deque
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402

# letras originais (x0, x1 = núcleo) — todas as ocorrências, para checar consistência entre repetições
ORIG = [("A", 89, 109), ("n", 112, 127), ("o", 130, 144), ("t", 147, 157), ("h", 159, 174), ("e", 176, 191), ("r", 194, 204), ("S", 210, 226),
        ("t", 228, 238), ("o", 240, 255), ("r", 258, 268), ("y", 270, 286), ("i", 329, 333), ("f", 336, 346), ("r", 353, 363), ("o", 365, 380),
        ("u", 383, 397), ("t", 400, 410), ("e", 412, 426)]


def caixa_original(W, x0, x1, vizinhos):
    """recorte y 115–140, x0−1..x1+1; pixels que pertencem ao núcleo vizinho (colados) são zerados pela coluna-limite do núcleo"""
    m = W[115:141, x0 - 1:x1 + 2].copy()
    for vx0, vx1 in vizinhos:
        for x in range(max(vx0, x0 - 1), min(vx1, x1 + 1) + 1):
            if x < x0 or x > x1:
                m[:, x - (x0 - 1)] = 0
    return m


def contraformas(m):
    vazio = m < 0.3; h, w = vazio.shape; vis = np.zeros_like(vazio); fila = deque()
    for y in range(h):
        for x in (0, w - 1):
            if vazio[y, x]:
                vis[y, x] = True; fila.append((y, x))
    for x in range(w):
        for y in (0, h - 1):
            if vazio[y, x] and not vis[y, x]:
                vis[y, x] = True; fila.append((y, x))
    while fila:
        y, x = fila.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < h and 0 <= xx < w and vazio[yy, xx] and not vis[yy, xx]:
                vis[yy, xx] = True; fila.append((yy, xx))
    fechado = vazio & ~vis; ys, xs = np.where(fechado)
    return dict(area=int(fechado.sum()), largura=int(xs.max() - xs.min() + 1) if len(xs) else 0, altura=int(ys.max() - ys.min() + 1) if len(ys) else 0)


def corridas(v):
    out = []; n = 0
    for b in v:
        if b:
            n += 1
        elif n:
            out.append(n); n = 0
    if n:
        out.append(n)
    return out


def medir(m, nome):
    nuc = m > 0.5; tin = m > 0.1; ys, xs = np.where(nuc); yt, xt = np.where(tin)
    meio = int(round((xs.min() + xs.max()) / 2))
    return dict(glifo=nome, nucleo_x=[int(xs.min()), int(xs.max())], largura_nucleo=int(xs.max() - xs.min() + 1), largura_tinta=int(xt.max() - xt.min() + 1),
                topo=115 + int(ys.min()), base=115 + int(ys.max()), altura_nucleo=int(ys.max() - ys.min() + 1), topo_tinta=115 + int(yt.min()), base_tinta=115 + int(yt.max()),
                hastes_y131=corridas(nuc[131 - 115]), hastes_y127=corridas(nuc[127 - 115]), espessura_coluna_central=corridas(nuc[:, meio]),
                contraforma=contraformas(m), px_intermediarios=int(((m > 0.1) & (m < 0.9)).sum()), razao_intermediarios_nucleo=round(float(((m > 0.1) & (m < 0.9)).sum() / max(1, nuc.sum())), 3))


def par(a, b, gap):
    """a, b: caixas com a mesma origem vertical; b colocada com vão 'gap' entre núcleos (núcleo a termina em na1, b começa em nb0)"""
    na = np.where((a > 0.5).any(0))[0]; nb = np.where((b > 0.5).any(0))[0]; larg = a.shape[1] + b.shape[1] + gap + 4
    W = np.zeros((26, larg)); W[:, :a.shape[1]] = a; ox = na.max() + 1 + gap - nb.min()
    sl = W[:, ox:ox + b.shape[1]]; W[:, ox:ox + b.shape[1]] = 1 - (1 - sl) * (1 - b)
    return W


def main():
    W = G.original_w(); linhas = []; nucs = [(x0, x1) for _, x0, x1 in ORIG]
    for i, (c, x0, x1) in enumerate(ORIG):
        viz = [nucs[j] for j in (i - 1, i + 1) if 0 <= j < len(nucs)]
        linhas.append(dict(origem="EN original", x=[x0, x1], **medir(caixa_original(W, x0, x1, viz), c)))
    pares = []
    for i in range(1, len(ORIG)):
        (ca, a0, a1), (cb, b0, b1) = ORIG[i - 1], ORIG[i]
        gap = b0 - a1 - 1; sub = W[115:141, a0:b1 + 1]
        ef = []
        for y in range(26):
            ra = np.where(W[115 + y, a0:a1 + 1] > 0.5)[0]; lb = np.where(W[115 + y, b0:b1 + 1] > 0.5)[0]
            if len(ra) and len(lb):
                xa = a0 + ra.max(); xb = b0 + lb.min(); ef.append(float((1 - W[115 + y, xa + 1:xb]).sum()))
        pares.append(dict(par=ca + cb, vao_nucleo=gap, vao_efetivo=round(float(np.mean(np.minimum(ef, 8))), 2) if ef else None,
                          tipo="espaço entre palavras" if gap > 4 else "letras"))
    Z = np.load(G.DEST / "glifos_v2.npz") if (G.DEST / "glifos_v2.npz").exists() else None
    if Z is not None:
        for k in ("a_v1", "a_manual", "s_v1", "s_manual", "l", "H", "v", "o_acento"):
            if k in Z.files:
                linhas.append(dict(origem="PT estudo", x=None, **medir(Z[k], {"o_acento": "ó", "a_manual": "a (manual)", "s_manual": "s (manual)", "a_v1": "a (1ª versão)", "s_v1": "s (1ª versão)"}.get(k, k))))
    D = G.DEST; json.dump(dict(glifos=linhas, pares=pares), open(D / "metricas.json", "w"), indent=1, ensure_ascii=False)
    cols = ["origem", "glifo", "x", "nucleo_x", "largura_nucleo", "largura_tinta", "topo", "base", "altura_nucleo", "topo_tinta", "base_tinta",
            "hastes_y131", "hastes_y127", "espessura_coluna_central", "contraforma", "px_intermediarios", "razao_intermediarios_nucleo"]
    with open(D / "metricas.tsv", "w") as f:
        f.write("\t".join(cols) + "\n")
        for l in linhas:
            f.write("\t".join(str(l[c]) for c in cols) + "\n")
        f.write("\npar\tvao_nucleo\tvao_efetivo\ttipo\n")
        for p in pares:
            f.write(f"{p['par']}\t{p['vao_nucleo']}\t{p['vao_efetivo']}\t{p['tipo']}\n")
    for l in linhas:
        print(l["origem"][:2], l["glifo"], "larg", l["largura_nucleo"], "/", l["largura_tinta"], "y", l["topo"], "–", l["base"], f"({l['altura_nucleo']})",
              "hastes131", l["hastes_y131"], "col.central", l["espessura_coluna_central"], "contraf", l["contraforma"], "AA", l["px_intermediarios"], l["razao_intermediarios_nucleo"])
    print([(p["par"], p["vao_nucleo"], p["vao_efetivo"]) for p in pares])


if __name__ == "__main__":
    main()
