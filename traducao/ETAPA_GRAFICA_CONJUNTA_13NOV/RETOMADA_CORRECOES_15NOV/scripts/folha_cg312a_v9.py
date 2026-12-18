#!/usr/bin/env python3
"""Retomada 17/11 — CG312A v9 (paralelismo do cabeçalho): J1 1× (v8 · v9), J2 2×, J3 cabeçalho 4× com guias e o vão medido.
Guias medidas na imagem 1× (o que se vê): VERMELHO = reta pelo pé do cabeçalho (pés por coluna, a vírgula e os respingos
rejeitados); AZUL = reta pelo envelope do topo de "SALA DE CONSELHOS" (o ponto mais alto de cada trecho de 12 px, só tinta
contínua ≥ 3 px — sem respingos); vão = distância vertical entre as duas retas em 3 pontos do cabeçalho."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
N = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
V = [("PT atual (v8)", N / "recursos/d2_CG312A_v8.png"), ("NOVA v9", N / "recursos/d2_CG312A_v9.png")]


def reta(xs, ys, rejeita):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float); m = np.ones(len(xs), bool)
    for _ in range(10):
        p = np.polyfit(xs[m], ys[m], 1); r = ys - np.polyval(p, xs)
        s = max(0.5, 1.4826 * np.median(np.abs(r[m])))
        m = ((r < 1.5 * s) if rejeita == "abaixo" else (r > -1.5 * s)) & (np.abs(r) < 3 * s)
    return p


def guias(p):
    im = np.array(Image.open(p).convert("RGB")).astype(float).mean(-1)[:, :480]
    k = im < 110
    xs, ys = [], []
    for x in range(42, 389):
        c = np.nonzero(k[25:62, x])[0]
        if len(c): xs.append(x); ys.append(25 + c.max())
    ph = reta(xs, ys, "abaixo")
    sala = cv2.morphologyEx(k[62:120].astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    # envelope do topo: o ângulo varia com a largura da janela (pincel irregular) → mediana dos ângulos das janelas 8–24 px;
    # a altura da reta = mediana dos topos de janela de 12 px em relação a essa inclinação
    angs, pts = [], {}
    for w in (8, 12, 16, 20, 24):
        tx, ty = [], []
        for x0 in range(40, 440, w):
            tops = [62 + np.nonzero(sala[:, x])[0].min() for x in range(x0, min(x0 + w, 480)) if sala[:, x].any()]
            if tops: tx.append(x0 + w / 2); ty.append(min(tops))
        angs.append(reta(tx, ty, "acima")[0]); pts[w] = (tx, ty)
    inc = float(np.median(angs)); tx, ty = pts[12]
    r = np.array(ty) - inc * np.array(tx)
    ps = np.array([inc, float(np.median(r))])
    return ph, ps, (xs, ys), (tx, ty)


ang = lambda p: float(-np.degrees(np.arctan(p[0])))
cel1, cel2, cel3, txt = [], [], [], []
for rot, p in V:
    im = Image.open(p).convert("RGB").crop((0, 0, 480, 272))
    cel1.append((rot, im)); cel2.append((rot + " (2×)", im.resize((960, 544), Image.NEAREST)))
    ph, ps, _, (tx, ty) = guias(p)
    z = 4; x0, y0, x1, y1 = 30, 22, 450, 100
    c = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * z, (y1 - y0) * z), Image.NEAREST); d = ImageDraw.Draw(c)
    for pp, cor in ((ph, (230, 0, 0)), (ps, (0, 90, 255))):
        d.line(((0, (np.polyval(pp, x0) - y0) * z), (c.width, (np.polyval(pp, x1) - y0) * z)), fill=cor, width=3)
    for x_, y_ in zip(tx, ty): d.ellipse(((x_ - x0) * z - 4, (y_ - y0) * z - 4, (x_ - x0) * z + 4, (y_ - y0) * z + 4), outline=(0, 90, 255), width=2)
    vaos = []
    for xm in (60, 215, 380):
        a_, b_ = np.polyval(ph, xm), np.polyval(ps, xm); vaos.append(b_ - a_)
        d.line((((xm - x0) * z, (a_ - y0) * z), ((xm - x0) * z, (b_ - y0) * z)), fill=(0, 160, 0), width=3)
        d.text(((xm - x0) * z + 6, ((a_ + b_) / 2 - y0) * z - 8), f"{b_ - a_:.1f} px", fill=(0, 120, 0))
    s = (f"{rot}: pé do cabeçalho {ang(ph):+.2f}° · topo do SALA {ang(ps):+.2f}° · diferença {ang(ph) - ang(ps):+.2f}° · "
         f"vão {vaos[0]:.1f} / {vaos[1]:.1f} / {vaos[2]:.1f} px (esq./meio/dir.; variação {vaos[2] - vaos[0]:+.1f})")
    txt.append(s); cel3.append((s, c))
folha("J1_CG312A_v9_nativo.png", "CG312A — paralelismo do cabeçalho: resolução nativa", txt, cel1, 480, 272, ncol=2)
folha("J2_CG312A_v9_2x.png", "CG312A — ampliado 2×", "", cel2, 960, 544, ncol=1)
folha("J3_CG312A_v9_guias.png", "CG312A — cabeçalho × topo do título com guias (4×)",
      ["vermelho = reta pelo pé do cabeçalho · azul = reta pelo envelope do topo de “SALA DE CONSELHOS” (círculos = topo de cada",
       "trecho de 12 px; inclinação = mediana das janelas de 8 a 24 px) · verde = vão em 3 pontos. v9: só “NA PORRADA” girado −0,50° e",
       "assentado na base de “Kousaka Daisuke,” (descido 1,8 px)."],
      cel3, cel3[0][1].width, cel3[0][1].height, ncol=1)
print("\n".join(txt))
