#!/usr/bin/env python3
"""Retomada 17/11 — CG312A v10 (cabeçalho pelas linhas vermelhas do Mike): L1 1× sem guias (v8 · v9 · referência do Mike ·
v10); L2 ampliado 3× com as linhas do Mike EXATAMENTE como ele desenhou (pixels vermelhos dele, +1 px de registro) sobre a v9 e
a v10, com os pés de cada palavra marcados e o vão até o topo de "SALA DE CONSELHOS" medido em 4 pontos."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
N = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
REF = N / "_intermediarias/cg312a_v10/linhas_mike_17nov.png"
V = [("1 · v8 (antes do alinhamento)", N / "recursos/d2_CG312A_v8.png"), ("2 · v9 atual", N / "recursos/d2_CG312A_v9.png"),
     ("4 · NOVA v10", N / "recursos/d2_CG312A_v10.png")]
PALAVRAS = (("Kousaka", 42, 120, "SALA", 40, 110), ("Daisuke,", 125, 205, "DE", 120, 170), ("NA", 217, 262, "CONSE", 185, 320),
            ("PORRADA", 270, 388, "LHOS", 330, 440))


def vermelho():
    r = np.array(Image.open(REF).convert("RGB")).astype(int)
    m = (r[..., 0] > 170) & (r[..., 1] < 90) & (r[..., 2] < 90)
    out = np.zeros((272, 480), bool); out[1:1 + m.shape[0], :m.shape[1]] = m[:271]     # registro: +1 px em y
    return out


def medidas(p):
    k = np.array(Image.open(p).convert("RGB")).astype(float).mean(-1)[:, :480] < 110
    t = np.array(Image.open(N / "recursos/d2_CG312A_v9.png").convert("RGB")).astype(float).mean(-1)[:, :480] < 110
    t = cv2.morphologyEx(t.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0       # corpo das letras (sem respingos)
    res = []
    for w, a, b, tw, ta, tb in PALAVRAS:
        pes = [25 + np.nonzero(k[25:70, x])[0].max() for x in range(a, b) if k[25:70, x].any()]
        topo = min(62 + np.nonzero(t[62:120, x])[0].min() for x in range(ta, tb) if t[62:120, x].any())
        res.append((w, float(np.median(pes)), tw, topo, (a + b) / 2))
    return res


ref = Image.open(REF).convert("RGB"); refc = Image.new("RGB", (480, 272), (255, 255, 255)); refc.paste(ref, (0, 1))
cel1 = [(r, Image.open(p).convert("RGB").crop((0, 0, 480, 272))) for r, p in V[:2]] + [("3 · referência do Mike (linhas vermelhas)", refc),
        (V[2][0], Image.open(V[2][1]).convert("RGB").crop((0, 0, 480, 272)))]
txt = []
for r, p in V:
    m = medidas(p)
    txt.append(f"{r.split(' · ')[1]}: pés " + " / ".join(f"{w} {y:.0f}" for w, y, *_ in m) + " · vão até o topo do título " +
               " / ".join(f"{t - y:.0f}" for w, y, tw, t, x in m) + " px")
folha("L1_CG312A_v10_nativo.png", "CG312A — cabeçalho nivelado pelas linhas do Mike: resolução nativa (sem guias)", txt, cel1, 480, 272, ncol=2)
red = vermelho(); cel2 = []
base9 = {w: y for w, y, *_ in medidas(V[1][1])}
for r, p in V[1:]:
    im = Image.open(p).convert("RGB").crop((0, 0, 480, 272)); a = np.array(im); a[red] = (230, 0, 0)
    z = 3; x0, y0, x1, y1 = 25, 25, 455, 100
    c = Image.fromarray(a).crop((x0, y0, x1, y1)).resize(((x1 - x0) * z, (y1 - y0) * z), Image.NEAREST); d = ImageDraw.Draw(c)
    for w, y, tw, t, xm in medidas(p):
        xa = (xm - x0) * z
        d.line((xa - 40, (y + 0.5 - y0) * z, xa + 40, (y + 0.5 - y0) * z), fill=(0, 170, 0), width=3)            # pé da palavra
        d.line((xa, (y + 0.5 - y0) * z, xa, (t - y0) * z), fill=(0, 90, 255), width=3)                             # vão até o título
        d.text((xa + 6, ((y + t) / 2 - y0) * z - 6), f"{t - y:.0f} px", fill=(0, 60, 200))
        if "v10" in r: d.text((xa - 40, (y - y0) * z + 6), f"{w}: {y - base9[w]:+.0f} px", fill=(0, 120, 0))
    cel2.append((r + " — linhas do Mike como desenhadas · verde = pé de cada palavra · azul = vão até o topo do título (3×)", c))
folha("L2_CG312A_v10_guias.png", "CG312A — v9 × v10 com as duas linhas vermelhas do Mike (3×)",
      ["v10: o cabeçalho inteiro (as duas partes juntas, mesma base) girado −0,92° — a inclinação da linha inferior, que acompanha o",
       "topo de “SALA DE CONSELHOS” — e assentado na linha superior no meio do cabeçalho; título idêntico à v9 pixel a pixel."],
      cel2, cel2[0][1].width, cel2[0][1].height, ncol=1)
print("\n".join(txt))
