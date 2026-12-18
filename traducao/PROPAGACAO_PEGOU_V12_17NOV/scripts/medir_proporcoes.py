#!/usr/bin/env python3
"""Proporções "Get!" × "Pegou!" v12 (pedido do Mike 17/11) — SÓ o preenchimento das letras (sem contorno e sem sombra).
Get!: máscara do miolo medida pelo gerador (ornamentos.estilo_get → est["miolo"]); Pegou!: a camada da letra v12 (cobertura
≥ 0,5) do cut-in. Por letra: caixa, topo, base, altura, largura; espessura das hastes verticais (corridas horizontais na faixa
central da letra) e dos traços horizontais (corridas verticais nas colunas centrais).
  build/venv/bin/python medir_proporcoes.py DISCO K [K ...]  → proporcoes/medidas_d{n}.json
"""
import contextlib, io, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts"))
disco, ks = sys.argv[1], [int(k) for k in sys.argv[2:]]
with contextlib.redirect_stdout(io.StringIO()):
    if disco == "2":
        import disco2_imagens  # noqa
    import ornamentos as o
    l29 = o.novo(so_base=True) if disco == "1" else None
med = json.load(open(PG / f"candidatas/medidas_d{disco}.json"))
M1 = np.load(PG / "candidatas/mestre_1x.npy")


def corridas(lin):
    d = np.diff(np.r_[0, lin.astype(np.int8), 0]); return list(np.where(d == -1)[0] - np.where(d == 1)[0])


def letras(m, n_esp):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    comp = sorted([i for i in range(1, n) if st[i, 4] >= 4], key=lambda i: st[i, 0])
    return [(lab == i) for i in comp], [st[i] for i in comp]


def perfil(L):
    ys, xs = np.where(L); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    h, w = y1 - y0, x1 - x0
    hr = []
    for y in range(y0 + int(0.3 * h), y0 + int(0.7 * h)):
        hr += corridas(L[y, x0:x1])
    hr = [r for r in hr if r < 0.6 * w] or hr
    vr = []
    for x in range(x0 + int(0.3 * w), x0 + max(int(0.7 * w), int(0.3 * w) + 1)):
        vr += corridas(L[y0:y1, x])
    vr = [r for r in vr if r < 0.6 * h] or vr
    return dict(x0=int(x0), x1=int(x1), topo=int(y0), base=int(y1 - 1), altura=int(h), largura=int(w),
                haste_vertical=float(np.median(hr)) if hr else None, traco_horizontal=float(np.median(vr)) if vr else None)


out = {}
for k in ks:
    est = o.estilo_get(k, l29 if (disco == "1" and k == 29) else None)
    get = est["miolo"].astype(bool)
    m = med[str(k)]
    cl = np.zeros((128, 128), np.float32); h, w = M1.shape; cl[m["Y"]:m["Y"] + h, m["X"]:m["X"] + w] = M1
    peg = cl >= 0.5
    r = {}
    for nome, mm in (("Get!", get), ("Pegou!", peg)):
        ys, xs = np.where(mm)
        Ls, _ = letras(mm, 0)
        r[nome] = dict(topo=int(ys.min()), base=int(ys.max()), altura=int(ys.max() - ys.min() + 1), x0=int(xs.min()), x1=int(xs.max() + 1),
                       largura=int(xs.max() + 1 - xs.min()), letras=[perfil(L) for L in Ls])
        r[nome]["largura_por_altura"] = round(r[nome]["largura"] / r[nome]["altura"], 3)
    out[k] = r
    for nome in ("Get!", "Pegou!"):
        v = r[nome]
        print(f"D{disco} {k:>3} {nome:<6} topo {v['topo']} base {v['base']} altura {v['altura']} | x {v['x0']}–{v['x1']} largura {v['largura']} | L/A {v['largura_por_altura']}")
        for L in v["letras"]:
            print(f"        letra x {L['x0']:>3}–{L['x1']:<3} topo {L['topo']:>3} base {L['base']:>3} alt {L['altura']:>2} larg {L['largura']:>2} | haste {L['haste_vertical']} traço horiz {L['traco_horizontal']}")
json.dump(out, open(PG / f"proporcoes/medidas_d{disco}.json", "w"), indent=1)
