#!/usr/bin/env python3
"""Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v14: margens SIMÉTRICAS no balão vermelho (pedido do Mike):
3 px da borda interna vermelha até "vidas" (já na v12/v13) e ≥ 3 px do último pixel visível de cada algarismo até a
borda interna vermelha, medidos LINHA A LINHA (a borda é curva), buscando exatamente 3 px no ponto mais próximo.

Medida (a mesma da esquerda): visível = alfa ≥ 102 (≈ 40 % de branco sobre o vermelho); margem numa linha = fim do vermelho
nessa linha − última coluna visível; fim do vermelho (fundo d1_bd_gbg_v12): y 180–181 → 473; 182–192 → 474;
193–194 → 473; 195–196 → 472. Logo o último pixel permitido é x 470 / 471 / 470 / 469.

Algarismos = desenho JP do 残 (caixa comum 14×19), reduzidos; altura comum ALT, centro vertical y 188 (eixo de "vidas");
borda esquerda visível de todos em x 461 (4 px depois de "vidas", que termina em 456). Para cada algarismo, a largura
da caixa é a MAIOR que cabe no contorno com ≥ 3 px em todas as linhas, limitada à proporção do JP (+1 px no máximo:
ALT × 14/19 arredondado + 1) — o 1 não é alargado (mesma caixa dos demais). Área de desenho: registro do envpsp.dat
452,176,24,20 (v13; inalterado) e textura 32×120.

  build/venv/bin/python hud_d1_v14.py --alt 16|14 [--sufixo S]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
XC, YC, X_NUM, CENTRO, MARGEM = 452, 176, 461, 188.0, 3
# 16/11 (D2 v5): parametrizável — disco da textura JP, fundo de onde se mede a borda e cor do círculo
DISCO, FUNDO = 1, N / "recursos/d1_bd_gbg_v12.png"
COR_CIRCULO = lambda r: (r[:, 0] > 150) & (r[:, 1] < 140) & (r[:, 2] < 170)      # vermelho do D1


def fim_vermelho():
    g = np.array(Image.open(FUNDO).convert("RGB")).astype(int)
    out = {}
    for y in range(170, 206):
        r = g[y, 420:480]; red = np.where(COR_CIRCULO(r))[0]
        out[y] = 420 + red.max()
    return out


def glifo(g, larg, alt, dx):
    S = 16
    big = np.clip(cv2.resize(g, (larg * S, alt * S), interpolation=cv2.INTER_CUBIC), 0, 1)
    m = cv2.warpAffine(big, np.float32([[1, 0, dx * S], [0, 1, 0]]), (larg * S, alt * S))
    return m.reshape(alt, S, larg, S).mean((1, 3))


def montar(alt):
    z = np.array(textura(DISCO, "image_block/game_sharing/bd_zano.gim"))[..., 3].astype(np.float32) / 255
    fv = fim_vermelho()
    y0 = int(round(CENTRO - alt / 2))
    teto = int(round(alt * 14 / 19)) + 1
    out = np.zeros((120, 32, 4), np.uint8); out[..., :3] = 255
    rel = []
    larg_1 = None
    for i in [0, 2, 3, 4, 5, 1]:
        g = z[20 * i + 1:20 * i + 20, 1:15]
        escolha = None
        larguras = [larg_1] if i == 1 else range(teto, 6, -1)
        for larg in larguras:
            melhores = []
            for dx in np.arange(-3, 4) / 8:
                a = glifo(g, larg, alt, dx)
                q = (np.round(np.clip(a, 0, 1) * 15) * 17).astype(np.uint8)
                vis = q >= 102
                cols = np.where(vis.any(0))[0]
                if len(cols) == 0: continue
                x_esq = X_NUM - cols.min()                       # desloca para a borda esquerda visível em x 461
                margens = [fv[y0 + yy] - (x_esq + np.where(vis[yy])[0].max()) for yy in range(alt) if vis[yy].any()]
                if min(margens) < MARGEM: continue
                if x_esq + q.shape[1] > XC + 32: continue
                melhores.append(((a * (1 - a)).sum(), dx, q, x_esq, min(margens)))
            if melhores:
                melhores.sort(key=lambda t: (t[4], t[0]))          # o mais próximo de 3 px, depois o mais nítido
                escolha = (larg,) + melhores[0][1:]
                break
        larg, dx, q, x_esq, mmin = escolha
        if i == 0: larg_1 = larg
        c = x_esq - XC
        out[20 * i + (y0 - YC):20 * i + (y0 - YC) + alt, c:c + larg, 3] = np.maximum(out[20 * i + (y0 - YC):20 * i + (y0 - YC) + alt, c:c + larg, 3], q)
        vis = q >= 102; cols = np.where(vis.any(0))[0]
        rel.append((i, larg, x_esq + cols.min(), x_esq + cols.max(), mmin, dx))
    out[out[..., 3] == 0] = (255, 255, 255, 0)
    return out, sorted(rel), (y0, y0 + alt - 1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--alt", type=int, default=16); ap.add_argument("--sufixo", default="")
    ap.add_argument("--disco2", action="store_true", help="D2: textura JP do D2, borda LARANJA medida no JP do D2, saída d2_bd_zano_v2")
    a = ap.parse_args()
    if a.disco2:
        DISCO = 2
        FUNDO = Path("/home/mike/Documentos/Oreimo/build/extraido/disco2_jp")  # marcador; o fundo vem do JP abaixo
        _jp2 = textura(2, "image_block/game_sharing/bd_gbg.gim").convert("RGB")
        _tmp = N / "_intermediarias/d2_bd_gbg_jp_rgb.png"; _jp2.save(_tmp); FUNDO = _tmp
        COR_CIRCULO = lambda r: (r[:, 0] > 235) & (r[:, 1] > 170) & (r[:, 1] < 225) & (r[:, 2] < 175)   # laranja do D2
    z, rel, ys = montar(a.alt)
    nome = f"d2_bd_zano_v2{a.sufixo}.png" if a.disco2 else f"d1_bd_zano_v14{a.sufixo}.png"
    Image.fromarray(z, "RGBA").save(N / "recursos" / nome)
    print(f"{nome} | altura {a.alt} (y {ys[0]}–{ys[1]}, centro {(ys[0] + ys[1] + 1) / 2})")
    for i, larg, xa, xb, mmin, dx in rel:
        print(f"   {i}: caixa {larg} px → visível x {xa}–{xb} ({xb - xa + 1} px) | margem direita mínima {mmin} px")
