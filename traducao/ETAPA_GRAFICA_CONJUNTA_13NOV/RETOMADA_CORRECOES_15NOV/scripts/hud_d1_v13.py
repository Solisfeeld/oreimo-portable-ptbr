#!/usr/bin/env python3
"""Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v13: número das vidas numa área de desenho AMPLIADA (cópia isolada).

Causa do limite de 16 px (investigação I1–I4, 16/11): o retângulo do número é criado a partir de uma tabela de layout
lida no boot de USRDIR/envpsp.dat (int32 LE): registro das vidas = (x 452, y 176, largura 16, altura 20); o seguinte,
(422, 164, 10, 12, passo 10), é o contador azul. O jogo copia a tabela para a .bss (0x08A9A0FC no D2, escrita por
0x089D76C4) e cria o sprite: quad de largura×altura em (x, y), u = largura / largura da textura. Provado na RAM (I3):
largura 16 → 24 faz o jogo desenhar 24 colunas da textura, 1:1.

v13: largura 24 (x 452–475; posição, altura e o contador azul inalterados) + bd_zano de 32×120 (células 32×20) com os
algarismos JP do 残 (14×19) reduzidos PROPORCIONALMENTE a 12×16 (sem engrossar), em x 461–472 (4 px depois de "vidas",
que termina em 456; 2 px antes do fim do vermelho, 474), y 180–195 (centro 188 = eixo de "vidas").

  build/venv/bin/python hud_d1_v13.py [--larg 12] [--alt 16] [--sufixo S]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
X_CELULA, Y_CELULA, X_NUM, CENTRO_Y = 452, 176, 461, 188.0


def zano_largo(larg, alt, tex_larg=32):
    z = np.array(textura(1, "image_block/game_sharing/bd_zano.gim"))[..., 3].astype(np.float32) / 255
    S = 16
    col0 = X_NUM - X_CELULA
    lin0 = int(round(CENTRO_Y - alt / 2)) - Y_CELULA
    out = np.zeros((120, tex_larg, 4), np.uint8); out[..., :3] = 255
    rel = []
    for i in range(6):
        g = z[20 * i + 1:20 * i + 20, 1:15]                      # caixa comum 14×19 do JP
        big = np.clip(cv2.resize(g, (larg * S, alt * S), interpolation=cv2.INTER_CUBIC), 0, 1)
        melhor = None
        for dx in np.arange(-3, 4) / 8:
            m = cv2.warpAffine(big, np.float32([[1, 0, dx * S], [0, 1, 0]]), (larg * S, alt * S))
            a = m.reshape(alt, S, larg, S).mean((1, 3))
            if i != 1 and (a[:, 0].max() < 0.4):                 # a borda esquerda continua em x 461
                continue
            nit = (a * (1 - a)).sum()
            if melhor is None or nit < melhor[0] - 1e-6:
                melhor = (nit, dx, a)
        out[20 * i + lin0:20 * i + lin0 + alt, col0:col0 + larg, 3] = (np.round(np.clip(melhor[2], 0, 1) * 15) * 17).astype(np.uint8)
        rel.append(f"{i}:{melhor[1]:+.3f}")
    out[out[..., 3] == 0] = (255, 255, 255, 0)
    # alinhamento da borda esquerda VISÍVEL (alfa ≥ 102) de todos em x 461, por deslocamento inteiro
    for i in range(6):
        c = out[20 * i:20 * i + 20]
        vis = np.where((c[..., 3] >= 102).any(0))[0]
        dx = col0 - vis.min()
        if dx:
            novo = np.zeros_like(c); novo[..., :3] = 255
            if dx > 0: novo[:, dx:] = c[:, :-dx]
            else: novo[:, :dx] = c[:, -dx:]
            out[20 * i:20 * i + 20] = novo
    return out, rel, (Y_CELULA + lin0, Y_CELULA + lin0 + alt - 1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--larg", type=int, default=12); ap.add_argument("--alt", type=int, default=16); ap.add_argument("--sufixo", default="")
    a = ap.parse_args()
    z, rel, ys = zano_largo(a.larg, a.alt)
    nome = f"d1_bd_zano_v13{a.sufixo}.png"
    Image.fromarray(z, "RGBA").save(N / "recursos" / nome)
    print(f"{nome} | 32×120; algarismos JP {a.larg}×{a.alt} em x {X_NUM}–{X_NUM + a.larg - 1}, y {ys[0]}–{ys[1]}; subpixel {' '.join(rel)}")
