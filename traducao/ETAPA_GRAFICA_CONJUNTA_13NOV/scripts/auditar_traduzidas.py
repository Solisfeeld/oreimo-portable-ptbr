#!/usr/bin/env python3
"""Etapa gráfica (lote 8): auditoria automática dos recursos JÁ TRADUZIDOS dos dois discos (PT da candidata × JP do
próprio disco), a partir dos inventários. Só leitura; gera AUDITORIA_TRADUZIDAS.tsv.

Mede, por recurso (pré-multiplicado, 0–255):
  dims          dimensões iguais às do JP
  mudou_%       fração de pixels com diferença > 24 (a edição propriamente dita)
  deriva_px     pixels com diferença ≥ 6 a mais de 16 px de qualquer edição → áreas que não deviam mudar e mudaram de
                forma perceptível (a paleta nova de cada imagem editada dá variações de 1–5, invisíveis: não contam)
  deriva_max    maior diferença longe da edição
  alfa_perdido  pixels opacos no JP (alfa ≥ 250) com alfa < 240 no PT fora da edição (transparência indevida)
  alfa_ganho    pixels vazios no JP (alfa 0) com alfa > 16 no PT a mais de 16 px da edição (resíduo)
  borda         pixels opacos novos na borda da textura onde o JP era vazio (texto possivelmente cortado)
  sinal         OK | VER (algum indicador acima do limite)
"""
import csv
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
pre = lambda a: np.concatenate([a[..., :3] * a[..., 3:] / 255, a[..., 3:]], -1)
linhas = []
for d in (1, 2):
    for r in csv.DictReader(open(E / f"INVENTARIO_DISCO{d}.tsv", encoding="utf-8"), delimiter="\t"):
        if r["pt_altera"] != "sim" or not r["png_jp"].endswith(".png") or not r["png_pt"].endswith(".png"):
            continue
        pj, pp = E / r["png_jp"], E / r["png_pt"]
        if not pj.exists() or not pp.exists():
            continue
        J = np.array(Image.open(pj).convert("RGBA")).astype(float)
        P = np.array(Image.open(pp).convert("RGBA")).astype(float)
        if J.shape != P.shape:
            linhas.append([d, r["recurso"], r["tipo"], "DIFERENTES", "", "", "", "", "", "", "VER"])
            continue
        dif = np.abs(pre(J) - pre(P)).max(-1)
        ed = dif > 24
        viz = cv2.dilate(ed.astype(np.uint8), np.ones((33, 33), np.uint8)) > 0      # 16 px em volta da edição (brilhos)
        longe = ~viz
        deriva = (dif >= 6) & longe                                               # mudança perceptível longe da edição
        ap = (J[..., 3] >= 250) & (P[..., 3] < 240) & ~ed                          # opaco no JP → translúcido, fora da edição
        ag = (J[..., 3] == 0) & (P[..., 3] > 16) & longe                           # resíduo opaco onde o JP era vazio
        bj = np.zeros(ed.shape, bool); bj[0] = bj[-1] = True; bj[:, 0] = bj[:, -1] = True
        borda = int((bj & (P[..., 3] > 128) & (J[..., 3] < 16)).sum())             # conteúdo novo encostado na borda
        dm = float(dif[longe].max()) if longe.any() else 0.0
        sinal = "VER" if deriva.sum() > 30 or ap.sum() > 30 or ag.sum() > 10 or borda > 0 else "OK"
        linhas.append([d, r["recurso"], r["tipo"], "iguais", f"{ed.mean() * 100:.1f}", int(deriva.sum()), f"{dm:.0f}",
                       int(ap.sum()), int(ag.sum()), borda, sinal])
with open(E / "AUDITORIA_TRADUZIDAS.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["disco", "recurso", "tipo", "dims", "mudou_%", "deriva_px", "deriva_max", "alfa_perdido", "alfa_ganho", "borda", "sinal"])
    w.writerows(linhas)
from collections import Counter
print(len(linhas), Counter((l[0], l[-1]) for l in linhas))
for l in linhas:
    if l[-1] == "VER" and "balão" not in l[2] and "Pegou" not in l[2]:
        print(l)
print("balões/Pegou com VER:", Counter((l[0], l[2][:20]) for l in linhas if l[-1] == "VER" and ("balão" in l[2] or "Pegou" in l[2])))
