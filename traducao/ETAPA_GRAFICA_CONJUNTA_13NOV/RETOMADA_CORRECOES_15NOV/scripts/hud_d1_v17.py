#!/usr/bin/env python3
"""Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v17: contador azul ("bloco") com espaçamento regular e grupo centrado.

O registro do contador azul no envpsp.dat é (x do último dígito 422, y 164, largura 10, altura 12, PASSO 10) — mesma
tabela do registro das vidas (v13). Com passo 10, dois algarismos de 9 px (0, 4, 5, 7) ficam a 1 px e os outros pares a 2–4.
v17 (desenho dos algarismos INTACTO — glifos JP pixel a pixel, só deslocados por inteiro na célula):
  * cada algarismo é posto com o CENTRO DE MASSA da tinta na coluna 5,0 da célula (critério visual: no 1, a haste —
    não a bandeirinha); erro ≤ 0,5 px; só o 1 (−1) e o 7 (+1) mudam em relação ao JP;
  * passo 11 (envpsp.dat): centros dos 3 algarismos a 11 px exatos; nenhum par a 1 px;
  * x do último dígito 424 → células 402 / 413 / 424: o centro do algarismo do meio fica sempre em x 418,0 = centro de
    "bloco" (v16, x 407–428) e do círculo azul.
  build/venv/bin/python hud_d1_v17.py [--passo 11] [--sufixo S]
"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
ALVO, CENTRO_BLOCO = 5.0, 418.0


def montar():
    b = np.array(textura(1, "image_block/game_sharing/bd_blno.gim"))
    out = np.zeros_like(b); out[..., :3] = 255
    rel = {}
    for d in range(10):
        c = b[12 * d:12 * d + 12]; a = c[..., 3].astype(float) / 255
        col = a.sum(0); cm = ((np.arange(10) + 0.5) * col).sum() / col.sum()
        t = np.where(c[..., 3].max(0) > 0)[0]
        dx = int(np.clip(round(ALVO - cm), -t.min(), 9 - t.max()))
        novo = np.zeros_like(c); novo[..., :3] = 255
        if dx >= 0: novo[:, dx:] = c[:, :10 - dx]
        else: novo[:, :dx] = c[:, -dx:]
        assert (np.roll(c[..., 3], dx, 1) == novo[..., 3]).all()      # mesmos pixels, só deslocados
        out[12 * d:12 * d + 12] = novo
        rel[d] = (dx, round(cm + dx - ALVO, 2))
    return out, rel


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--passo", type=int, default=11); ap.add_argument("--sufixo", default="")
    a = ap.parse_args()
    out, rel = montar()
    Image.fromarray(out, "RGBA").save(N / f"recursos/d1_bd_blno_v3{a.sufixo}.png")
    x0 = int(round(CENTRO_BLOCO - ALVO - a.passo))
    print(f"d1_bd_blno_v3{a.sufixo}.png | deslocamento (erro do centro de massa): {rel}")
    print(f"envpsp.dat contador azul: (x último {x0 + 2 * a.passo}, 164, 10, 12, passo {a.passo}) → células {x0}/{x0 + a.passo}/{x0 + 2 * a.passo}")
