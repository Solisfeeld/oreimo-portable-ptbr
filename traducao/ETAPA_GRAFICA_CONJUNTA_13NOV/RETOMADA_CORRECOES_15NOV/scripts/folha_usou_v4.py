#!/usr/bin/env python3
"""Retomada 17/11 — "USOU!!" grande v4: folhas U1 (1×), U2 (8×), U3 (só as letras, 8×) e U4 (pixels trocados v3→v4)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path(__file__).resolve().parent.parent; E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
CX = (0, 200, 40, 238)          # caixa do ícone grande (com 2 px de folga em cima/embaixo)


def V(d):
    v = [("JP original (SET!!)", E / f"_trabalho/png/d{d}/jp/image_main__os_icon.gim.png"),
         ("PT atual (v3)", N / f"recursos/d{d}_os_icon_v3.png")]
    if d == 2: v.append(("referência do Mike (17/11)", None))
    v.append(("candidata v4", N / f"recursos/d{d}_os_icon_v4.png"))
    return v


def icone(p, fundo=(96, 96, 96)):
    if p is None:      # referência reconstruída a 1× (40×34, já sobre cinza 96), posta no mesmo enquadramento
        r = Image.open(N / "_intermediarias/usou/referencia_1x.png").convert("RGB")
        b = Image.new("RGB", (CX[2] - CX[0], CX[3] - CX[1]), fundo); b.paste(r, (0, 202 - CX[1])); return b
    a = Image.open(p).convert("RGBA").crop(CX); b = Image.new("RGBA", a.size, fundo + (255,)); b.alpha_composite(a)
    return b.convert("RGB")


cel1, cel2, cel3 = [], [], []
for d in (2, 1):
    for r, p in V(d):
        im = icone(p)
        c = Image.new("RGB", (120, 60), (96, 96, 96)); c.paste(im, (40, 11)); cel1.append((f"D{d} {r}", c))
        cel2.append((f"D{d} {r} — 8×", im.resize((im.width * 8, im.height * 8), Image.NEAREST)))
        a = np.array(im).astype(int)
        letra = (a.min(-1) > 170)                  # branco/rosado claro = corpo das letras
        s = np.full(a.shape, 255, np.uint8); s[letra] = (20, 20, 20)
        cel3.append((f"D{d} {r} — só as letras (8×)", Image.fromarray(s).resize((im.width * 8, im.height * 8), Image.NEAREST)))
folha("U1_usou_v4_1x.png", "“USOU!!” grande — 1× (resolução nativa) sobre cinza", "Disco 2 (com a referência) e Disco 1",
      cel1, 120, 60, ncol=4)
folha("U2_usou_v4_8x.png", "“USOU!!” grande — ampliado 8×", ["v4 = a referência do Mike pixel a pixel no Disco 2 (resíduo ≤ 3 de 255);",
      "Disco 1: as mesmas edições nas cores da paleta do D1 (a explosão do D1 é a dele, intacta)."], cel2, 320, 304, ncol=4)
folha("U3_usou_v4_letras.png", "“USOU!!” — só o corpo claro das letras (sem explosão nem contorno), 8×", "", cel3, 320, 304, ncol=4)
cel4 = []
for d in (2, 1):
    a = np.array(Image.open(N / f"recursos/d{d}_os_icon_v3.png").convert("RGBA").crop(CX)).astype(int)
    b = np.array(Image.open(N / f"recursos/d{d}_os_icon_v4.png").convert("RGBA").crop(CX)).astype(int)
    vis = np.array(icone(N / f"recursos/d{d}_os_icon_v4.png")) // 3 + 60
    vis[(a != b).any(-1)] = (255, 220, 0)
    cel4.append((f"D{d}: pixels trocados v3 → v4 (amarelo), 8×", Image.fromarray(vis.astype(np.uint8)).resize((320, 304), Image.NEAREST)))
folha("U4_usou_v4_diferencas.png", "“USOU!!” — onde a v4 difere da v3 (primeiro U, ponto das exclamações)", "", cel4, 320, 304, ncol=2)
print("ok")
