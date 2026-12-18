#!/usr/bin/env python3
"""Retomada 17/11 — "USOU!!" grande (os_icon.gim, ícone de baixo: x 0–39, y 202–235), v4 = a REFERÊNCIA do Mike (17/11).
A referência (`_intermediarias/usou/referencia_mike_17nov.png`, 197×171) é uma captura ampliada ~4,88× (não inteira) do
ícone do Disco 2 composto sobre cinza 96. Reconstrução 1×: grade ajustada às bordas dos blocos (passo 4,883 × 4,875,
origem −0,03 / 1,75), cor = média 3×3 no centro de cada bloco (blocos uniformes: desvio ≤ 3,3) →
`_intermediarias/usou/referencia_1x.png` (40×34). Encaixe na textura: canto (0, 202) (casamento exato com a v3 do D2 fora
das edições).

Candidata: textura os_icon v3 de cada disco; SÓ os pixels em que a referência difere da v3 do D2 (composta sobre o mesmo
cinza; tolerância TOL) são trocados — por cor EXATA da paleta da própria textura cuja composição sobre cinza 96 reproduz a
referência (cinza 96 na referência = transparente). No Disco 1 (letras com tons ligeiramente diferentes e explosão própria)
as mesmas posições recebem a cor da paleta do D1 mais próxima da escolhida no D2. Nada fora do ícone grande muda.

  usou_v4.py DISCO SAIDA.png
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

N = Path(__file__).resolve().parent.parent
I = N / "_intermediarias/usou"
Y0, X0, H, W = 202, 0, 34, 40
FUNDO = 96.0
TOL = 6


def comp(a):
    a = a.astype(float)
    return a[..., :3] * a[..., 3:] / 255 + FUNDO * (1 - a[..., 3:] / 255)


def paleta(a):
    return np.unique(a.reshape(-1, 4), axis=0)


def edicoes():
    ref = np.array(Image.open(I / "referencia_1x.png").convert("RGB")).astype(float)
    v3 = np.array(Image.open(N / "recursos/d2_os_icon_v3.png").convert("RGBA"))
    cel = v3[Y0:Y0 + H, X0:X0 + W]
    dif = np.abs(comp(cel) - ref).max(-1) > TOL
    pal = paleta(v3)
    cp = comp(pal[None])[0]
    novo = {}
    for i, j in zip(*np.nonzero(dif)):
        if np.abs(ref[i, j] - FUNDO).max() <= 2:
            novo[(i, j)] = np.array([0, 0, 0, 0], np.uint8)          # fundo da referência = transparente
            continue
        k = np.abs(cp - ref[i, j]).sum(-1).argmin()
        novo[(i, j)] = pal[k]
    return novo, dif, ref


def main():
    d = int(sys.argv[1]); saida = sys.argv[2]
    base = np.array(Image.open(N / f"recursos/d{d}_os_icon_v3.png").convert("RGBA"))
    novo, dif, ref = edicoes()
    out = base.copy()
    pal_d = paleta(base)
    for (i, j), c in novo.items():
        if d == 2 or c[3] == 0:
            cc = c
        else:
            # alfa pesa 3×; a cor conta mesmo com alfa baixo (a distância pré-multiplicada levava uma sombra fraca a um oliva)
            P = pal_d.astype(float); q = c.astype(float)
            dist = 3 * (P[:, 3] - q[3]) ** 2 + ((P[:, :3] - q[:3]) ** 2).sum(-1) * max(q[3] / 255, 0.15)
            k = dist.argmin()
            # sem cor próxima no D1 (ex.: o cinza da sombra fraca) → a cor exata da referência (o D1 usa 219 de 256)
            cc = pal_d[k] if np.abs(P[k] - q).max() <= 24 else c
        out[Y0 + i, X0 + j] = cc
    # conferência: D2 composto × referência
    e = np.abs(comp(out[Y0:Y0 + H, X0:X0 + W]) - ref).max(-1)
    print(f"Disco {d}: {len(novo)} px trocados (posições onde a referência difere da v3); "
          f"resíduo máx. em relação à referência (composto sobre cinza): {e.max():.0f} (D2 deve ser ≤ {TOL})")
    fora = np.ones(base.shape[:2], bool); fora[Y0:Y0 + H, X0:X0 + W] = False
    print(f"  fora do ícone grande: {int((out[fora] != base[fora]).any(-1).sum())} px ≠ v3; cores {len(paleta(out))}")
    Image.fromarray(out, "RGBA").save(saida)


if __name__ == "__main__":
    main()
