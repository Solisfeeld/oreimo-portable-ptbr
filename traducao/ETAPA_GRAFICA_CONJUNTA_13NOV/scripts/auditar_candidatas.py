#!/usr/bin/env python3
"""Etapa gráfica (consolidação): verificação técnica final de cada candidata do MANIFESTO contra o JP do seu disco.
Só leitura; gera AUDITORIA_CANDIDATAS.tsv.

  dims / alfa0   mesmas dimensões; pixels vazios no JP continuam vazios longe da edição
  cores          nº de cores (P8: ≤ 256)
  mudou_%        fração editada (diferença > 24, pré-multiplicado)
  longe_px/max   pixels com diferença ≥ 6 a mais de 16 px de qualquer edição (o que mudou sem dever) e o máximo
  alfa_perdido   opaco no JP (≥ 250) com alfa < 240 na candidata, fora da edição
  borda          pixels opacos novos na borda da textura onde o JP era vazio
"""
import csv
import glob
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
pre = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
inv = {}
for d in (1, 2):
    for r in csv.DictReader(open(E / f"INVENTARIO_DISCO{d}.tsv", encoding="utf-8"), delimiter="\t"):
        inv[(str(d), r["recurso"])] = r["png_jp"]
out = []
for r in csv.DictReader(open(E / "MANIFESTO_CANDIDATAS.tsv", encoding="utf-8"), delimiter="\t"):
    if not r["candidata"].endswith(".png"):
        continue
    for d in r["disco"].replace(" e ", ",").split(","):
        nome = r["recurso"].split(" / ")[0]
        pj = inv.get((d, nome))
        if not pj or not (E / pj).exists():
            g = glob.glob(str(E / f"_trabalho/png/d{d}/jp/*__{nome}.png"))
            pj = g[0] if g else None
        if not pj:
            out.append([d, nome, r["grupo"], "sem PNG JP", "", "", "", "", "", "", "VER"]); continue
        J = np.array(Image.open(E / pj).convert("RGBA")).astype(float)
        P = np.array(Image.open(E / r["candidata"]).convert("RGBA")).astype(float)
        if J.shape != P.shape:
            out.append([d, nome, r["grupo"], f"DIFERENTES {P.shape} × {J.shape}", "", "", "", "", "", "", "VER"]); continue
        Pz = P.copy(); Pz[Pz[..., 3] == 0] = 0
        cores = len(np.unique(Pz.reshape(-1, 4), axis=0))
        dif = np.abs(pre(J) - pre(P)).max(-1)
        ed = dif > 24
        longe = ~(cv2.dilate(ed.astype(np.uint8), np.ones((33, 33), np.uint8)) > 0)
        lp = (dif >= 6) & longe
        ap = (J[..., 3] >= 250) & (P[..., 3] < 240) & ~ed
        bj = np.zeros(ed.shape, bool); bj[0] = bj[-1] = True; bj[:, 0] = bj[:, -1] = True
        borda = int((bj & (P[..., 3] > 128) & (J[..., 3] < 16)).sum())
        sinal = "VER" if cores > 256 or lp.sum() > 30 or ap.sum() > 30 or borda else "OK"
        out.append([d, nome, r["grupo"], "iguais", cores, f"{ed.mean() * 100:.1f}", int(lp.sum()), f"{dif[longe].max() if longe.any() else 0:.0f}", int(ap.sum()), borda, sinal])
with open(E / "AUDITORIA_CANDIDATAS.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["disco", "recurso", "grupo", "dims", "cores", "mudou_%", "longe_px", "longe_max", "alfa_perdido", "borda", "sinal"])
    w.writerows(out)
from collections import Counter
print(len(out), sorted(Counter((o[2], o[-1]) for o in out).items()))
for o in out:
    if o[-1] == "VER" and "balões" not in o[2] and "Pegou" not in o[2]:
        print(o)
