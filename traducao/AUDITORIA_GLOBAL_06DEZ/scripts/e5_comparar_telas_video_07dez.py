#!/usr/bin/env python3
"""Compara telas estáticas em VÍDEOS REAIS do PPSSPP (OpenGL 2×, 960×544): para cada tela de referência (captura de software 1× da
mesma rota), acha no vídeo os quadros mais parecidos e tira a mediana; depois compara experimental × anterior (diferença de
luminância por px de tela) e grava recortes ×3 lado a lado com o JP. Só leitura.
Uso: SAIDA REFDIR tela1,tela2,... rotulo=video.avi ...   (REFDIR/<tela>_a.png = captura 480×272)"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
saida, refdir = Path(sys.argv[1]), Path(sys.argv[2]); saida.mkdir(parents=True, exist_ok=True)
telas = sys.argv[3].split(",")
vids = [a.split("=", 1) for a in sys.argv[4:]]
refs = {t: cv2.resize(np.array(Image.open(refdir / f"{t}_a.png").convert("L")), (240, 136), interpolation=cv2.INTER_AREA).astype(float) for t in telas}


def lum(a):
    return a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114


med = {}
for rot, v in vids:
    c = cv2.VideoCapture(v); dist = {t: [] for t in telas}; frames = []
    while True:
        ok, f = c.read()
        if not ok:
            break
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (240, 136), interpolation=cv2.INTER_AREA).astype(float)
        frames.append(f)
        for t in telas:
            dist[t].append(float(((g - refs[t]) ** 2).mean()))
    for t in telas:
        d = np.array(dist[t]); best = np.argsort(d)[:40]
        sel = [i for i in best if d[i] <= d[best[0]] * 1.5 + 5]
        med[(rot, t)] = (np.median(np.stack([cv2.cvtColor(frames[i], cv2.COLOR_BGR2RGB) for i in sel]), 0), len(sel), d[best[0]])
        print(rot, t, "quadros", len(sel), "dist", round(d[best[0]], 1), flush=True)
    del frames
rots = [r for r, _ in vids]
lin = ["tela\tcomparacao\tpx_mais_claros(>16)\tpx_mais_escuros(<-16)\tdif_max"]
for t in telas:
    for a, b in ((rots[0], rots[1]),):
        A, B = med[(a, t)][0], med[(b, t)][0]
        dd = lum(A) - lum(B)
        lin.append(f"{t}\t{a} − {b}\t{int((dd > 16).sum())}\t{int((dd < -16).sum())}\t{round(float(np.abs(dd).max()), 1)}")
        m = np.clip(128 + dd * 3, 0, 255).astype(np.uint8)
        Image.fromarray(m).save(saida / f"DIF_{t}_{a}_menos_{b}.png")
    for r in rots:
        Image.fromarray(med[(r, t)][0].astype(np.uint8)).save(saida / f"MEDIANA_{t}_{r}.png")
(saida / "COMPARACAO_TELAS.tsv").write_text("\n".join(lin) + "\n")
print("\n".join(lin))
