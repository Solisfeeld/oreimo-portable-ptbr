#!/usr/bin/env python3
"""Retomada 16/11 — CG312A v7 (cabeçalho inteiro +10 %): H32a 1× (JP · EN · v6 · v7); H32b cabeçalhos ampliados 4×; medidas."""
import glob, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
ab = lambda p: Image.open(p).convert("RGB").crop((0, 0, 480, 272))
jp = ab(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG312A.gim.png"))[0]); en = ab(glob.glob(str(E / "_trabalho/png/d2/en/*__CG312A.gim.png"))[0])
v5 = ab(N / "recursos/d2_CG312A_v6.png"); v6 = ab(N / "_intermediarias/cg312a_v7/d2_CG312A_v7.png")


def glifos(im, caixa):
    a = np.array(im.convert("L")).astype(np.float32)
    papel = cv2.GaussianBlur(cv2.dilate(a, np.ones((11, 11), np.uint8)), (0, 0), 4)
    al = np.clip((papel - a) / (papel - 15), 0, 1)
    x0, y0, x1, y1 = caixa
    n, lab, st, _ = cv2.connectedComponentsWithStats((al[y0:y1, x0:x1] > 0.5).astype(np.uint8), 8)
    return sorted([(x0 + st[i, 0], y0 + st[i, 1], st[i, 3]) for i in range(1, n) if st[i, 4] > 6])


for nome, im in (("v6", v5), ("v7", v6)):
    g = glifos(im, (35, 28, 330, 64))
    k = [h for x, y, h in g if x < 100][:1]; nn = [h for x, y, h in g if h >= 15][:1]
    print(f"{nome}: K {k} px, N {nn} px → relação {nn[0] / k[0]:.2f}; base K {[y + h for x, y, h in g if x < 50][:1]}, base N {[y + h for x, y, h in g if h >= 15][:1]}")
cel = [("1 · JP original", jp), ("2 · EN original", en), ("3 · v6 atual", v5), ("4 · NOVA v7 (cabeçalho +10 %)", v6)]
folha("H32a_CG312A_v7_nativo.png", "CG312A — cabeçalho: resolução nativa (480 × 272)",
      ["v7: o cabeçalho inteiro da v6 10 % maior (as duas partes; mesma base, mesma relação);",
       "linhas grandes idênticas à v5/v6."], cel, 480, 272, ncol=2)
cel = []
for rot, im, cx in (("JP", jp, (30, 52, 330, 102)), ("EN", en, (35, 44, 335, 94)), ("v6 atual", v5, (35, 28, 335, 70)), ("NOVA v7", v6, (35, 28, 335, 70))):
    cr = im.crop(cx); cel.append((f"{rot} — cabeçalho (4×)", cr.resize((cr.width * 4, cr.height * 4), Image.NEAREST)))
folha("H32b_CG312A_v7_cabecalho_4x.png", "CG312A — cabeçalhos ampliados 4×: JP · EN · v6 · v7",
      "Nos dois originais a parte de destaque é bem maior e as duas partes se apoiam na mesma base.", cel,
      max(x[1].width for x in cel), max(x[1].height for x in cel), ncol=1)
print("ok")
