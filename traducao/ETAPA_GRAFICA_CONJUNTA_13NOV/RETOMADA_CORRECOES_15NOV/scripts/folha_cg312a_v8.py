#!/usr/bin/env python3
"""Retomada 17/11 — CG312A v8 (cabeçalho reproporcionado, sem ':'): I1 1× (JP · EN · PT atual v7 · v8), I2 2×, I3 cabeçalhos 4×."""
import glob, sys
from pathlib import Path
from PIL import Image
N = Path(__file__).resolve().parent.parent; E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
ab = lambda p: Image.open(p).convert("RGB").crop((0, 0, 480, 272))
V = [("1 · JP original", ab(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG312A.gim.png"))[0])),
     ("2 · EN original", ab(glob.glob(str(E / "_trabalho/png/d2/en/*__CG312A.gim.png"))[0])),
     ("3 · PT atual (v7)", ab(N / "recursos/d2_CG312A_v7.png")), ("4 · NOVA v8", ab(N / "recursos/d2_CG312A_v8.png"))]
SUB = ["Altura por linha em % da linha do título — nome · destaque (destaque ÷ nome):",
       "JP 29 % · 39 % (1,35×) · EN 28 % por linha (2 linhas) · 58 % · v7 18 % · 30 % (1,62×) · v8 25 % · 35 % (1,39×).",
       "v8: sem os dois-pontos; traço do nome 4,4 px e do destaque 7,2 px (= JP); linhas grandes, papel e falhas idênticos à v7."]
folha("I1_CG312A_v8_nativo.png", "CG312A — cabeçalho reproporcionado: resolução nativa (480 × 272)", SUB, V, 480, 272, ncol=2)
folha("I2_CG312A_v8_2x.png", "CG312A — ampliado 2×", "", [(r, im.resize((960, 544), Image.NEAREST)) for r, im in V], 960, 544, ncol=2)
CX = [(30, 52, 340, 102), (35, 44, 345, 94), (35, 26, 395, 70), (35, 26, 395, 70)]
cel = []
for (r, im), cx in zip(V, CX):
    c = im.crop(cx); cel.append((r + " — cabeçalho (4×)", c.resize((c.width * 4, c.height * 4), Image.NEAREST)))
folha("I3_CG312A_v8_cabecalho_4x.png", "CG312A — só o cabeçalho, 4×: JP · EN · PT atual (v7) · v8", "", cel,
      max(x[1].width for x in cel), max(x[1].height for x in cel), ncol=1)
print("ok")
