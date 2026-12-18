#!/usr/bin/env python3
"""Mede no VÍDEO REAL do PPSSPP (OpenGL 2×, 960×544) a franja em volta do USOU!! sobre a parede clara (janela 946).
Para cada quadro com o ícone: compara com o quadro de referência (mesmo cenário, antes do ícone). Franja escura = px vizinhos (≤2 px)
do ícone, sem tom vermelho (R−G < 40), que ficaram mais escuros que a parede em > 16 de luminância; franja clara = mais claros (> 16),
fora da tinta branca. Estado pequeno/grande pela largura da tinta branca. Só leitura.
Uso: e5_medir_video_usou_07dez.py SAIDA_DIR rotulo=video.avi [rotulo=video.avi ...]"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
X0, X1, Y0, Y1 = 90, 200, 45, 130


def lum(a):
    return a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114


def dil(m, r=2):
    return cv2.dilate(m.astype(np.uint8), np.ones((2 * r + 1, 2 * r + 1), np.uint8)) > 0


saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
res = []
zooms = {}
for arg in sys.argv[2:]:
    rot, v = arg.split("=", 1)
    c = cv2.VideoCapture(v); q = 0; ref = None; buf = []
    por = {"pequeno": [], "grande": []}
    while True:
        ok, f = c.read()
        if not ok:
            break
        q += 1
        a = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)[Y0:Y1, X0:X1].astype(float)
        red = (a[..., 0] > 200) & (a[..., 1] < 60) & (a[..., 2] < 60)
        if red.sum() < 400:
            buf.append(a); buf = buf[-30:]; continue
        if ref is None:
            ref = np.median(np.stack(buf[-20:-5]), 0) if len(buf) >= 20 else buf[0]
        branco = (a.min(-1) > 200)
        xs = np.nonzero(branco.any(0))[0]
        larg = xs.max() - xs.min() + 1 if len(xs) else 0
        est = "grande" if larg > 62 else "pequeno"
        nucleo = red | branco | (a[..., 0] - a[..., 1] > 40)
        viz = dil(nucleo) & ~nucleo
        dl = lum(a) - lum(ref)
        esc = viz & (dl < -16); cla = viz & (dl > 16) & ~branco
        por[est].append((q, int(esc.sum()), int(cla.sum()), float(dl[viz].min()) if viz.any() else 0.0))
        if est not in zooms.get(rot, {}) and len(por[est]) == 3:
            zooms.setdefault(rot, {})[est] = (a.astype(np.uint8), q)
        if q > 20000:
            break
    for est, l in por.items():
        if not l:
            continue
        e = np.array([x[1] for x in l]); cl = np.array([x[2] for x in l]); mn = np.array([x[3] for x in l])
        res.append([rot, est, len(l), round(float(np.median(e)), 1), int(e.max()), round(float(np.median(cl)), 1), int(cl.max()),
                    round(float(np.median(mn)), 1)])
        print(res[-1], flush=True)
with open(saida / "MEDIDAS_VIDEO_USOU.tsv", "w") as s:
    s.write("video\testado\tquadros\tfranja_escura_mediana\tfranja_escura_max\tfranja_clara_mediana\tfranja_clara_max\tdL_min_mediano\n")
    for r in res:
        s.write("\t".join(map(str, r)) + "\n")
# folha: zoom ×6 dos quadros (3º quadro de cada estado)
tiles = []
for rot, d in zooms.items():
    for est in ("pequeno", "grande"):
        if est in d:
            im, q = d[est]
            tiles.append((f"{rot} · {est} · quadro {q}", Image.fromarray(im).resize(((X1 - X0) * 6, (Y1 - Y0) * 6), Image.NEAREST)))
if tiles:
    from PIL import ImageDraw
    w, h = tiles[0][1].size
    F = Image.new("RGB", (2 * (w + 10) + 10, ((len(tiles) + 1) // 2) * (h + 24) + 10), (40, 40, 40))
    d = ImageDraw.Draw(F)
    for i, (t, im) in enumerate(tiles):
        x = 10 + (i % 2) * (w + 10); y = 10 + (i // 2) * (h + 24)
        d.text((x, y), t, fill=(255, 255, 255)); F.paste(im, (x, y + 14))
    F.save(saida / "ZOOM_VIDEO_USOU_x6.png")
