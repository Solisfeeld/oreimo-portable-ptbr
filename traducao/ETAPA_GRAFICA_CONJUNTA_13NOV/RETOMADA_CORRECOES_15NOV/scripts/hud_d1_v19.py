#!/usr/bin/env python3
"""Retomada 16/11 — HUD do quebra-blocos do DISCO 1, v19: contador azul com EXATAMENTE 1 px entre os algarismos.

Por que é preciso igualar as larguras: o motor desenha as 3 células com passo fixo (registro do envpsp.dat) e cada
algarismo tem uma única imagem; espaço entre a e b = passo + início(b) − fim(a) − 1 → 1 px em todo par só se todas as
larguras visíveis forem iguais (W) e o passo for W + 1. Largura variável por algarismo exigiria reescrever o laço de
desenho no código do executável (não feito — mais arriscado; ver relatório).
Mike autorizou ajustar o desenho, principalmente do 1 e do 3 (16/11).

  --larg 9 (alternativa, sufixo _alt_W9): 0, 4, 5, 7 = pixels JP intactos (9 px); 2, 6, 8, 9 = +1 coluna; 3 = +2 colunas — por DUPLICAÇÃO de
    coluna interna (alarga o miolo, sem engrossar o traço); 1 = haste e bandeirinha do JP + pé de 2 linhas (como a base
    do 2), 9 px. Passo 10. Grupo de 29 px → centro 0,5 px de "bloco" (418,0) em TODOS os valores (paridade 29 × 22).
  --larg 8 (ESCOLHIDA = recursos/d1_bd_blno_v5.png): 2, 6, 8, 9 intactos; 0, 4, 5, 7 −1 coluna interna; 3 +1; 1 com pé de 8 px. Passo 9; grupo de 26 px → centro
    exato em 418.
Visível = alfa ≥ 102 (≈ 40 %). Todos os algarismos começam na coluna 0 da célula; linhas inalteradas.
"""
import argparse, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
VIS = 102


def recorta(a):
    cols = np.where((a >= VIS).any(0))[0]
    return a[:, cols.min():cols.max() + 1]


def coluna_central(a):
    """coluna interna (fora das 2 primeiras e 2 últimas) mais perto do centro, preferindo a de menos tinta (miolo)"""
    w = a.shape[1]; c0 = w / 2 - 0.5
    cand = range(2, w - 2)
    return min(cand, key=lambda c: (abs(c - c0) > 1.0, a[:, c].sum(), abs(c - c0)))


def alarga(a, k):
    for _ in range(k):
        c = coluna_central(a); a = np.insert(a, c, a[:, c], axis=1)
    return a


def estreita(a, k):
    for _ in range(k):
        c = coluna_central(a); a = np.delete(a, c, axis=1)
    return a


def um(W, jp1):
    """1 de W px: haste (2 col) e bandeirinha do JP, haste no centro óptico; pé de 2 linhas (rows 10–11) com W px"""
    a = np.zeros((12, W), np.int32)
    hst = jp1[:, 5:7]                                      # haste JP (255, 204)
    hx = W // 2 - (0 if W % 2 else 1) + (0 if W % 2 == 0 else 0)
    hx = (W - 2) // 2 + (1 if W % 2 else 0)               # W=9 → cols 4–5; W=8 → cols 3–4... ajustado abaixo
    hx = 4 if W == 9 else 3
    a[:, hx:hx + 2] = hst
    a[1:3, hx - 2:hx] = jp1[1:3, 3:5]                     # bandeirinha (85/255 e 170/255 do JP)
    a[3, hx - 2:hx] = jp1[3, 3:5]
    a[10, :] = 255; a[11, :] = 255                         # pé (como a base do 2: 2 linhas)
    a[10, 0] = a[10, W - 1] = 170; a[11, 0] = a[11, W - 1] = 255
    return a


def montar(W):
    b = np.array(textura(1, "image_block/game_sharing/bd_blno.gim"))[..., 3].astype(np.int32)
    out = np.zeros((120, 10, 4), np.uint8); out[..., :3] = 255
    rel = {}
    for d in range(10):
        c = b[12 * d:12 * d + 12]
        if d == 1:
            g = um(W, c)
        else:
            g = recorta(c)
            w = g.shape[1]
            g = alarga(g, W - w) if w < W else estreita(g, w - W) if w > W else g
        assert ((g >= VIS).any(0)).sum() == W and (g >= VIS).any(0)[0] and (g >= VIS).any(0)[-1], (d, g.shape)
        cel = np.zeros((12, 10), np.int32); cel[:, :W] = g
        out[12 * d:12 * d + 12, :, 3] = np.clip(cel, 0, 255).astype(np.uint8)
        rel[d] = "JP" if (d != 1 and recorta(c).shape[1] == W) else ("+%d" % (W - recorta(c).shape[1]) if d != 1 else "novo")
    out[out[..., 3] == 0] = (255, 255, 255, 0)
    return out, rel


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--larg", type=int, default=9); ap.add_argument("--sufixo", default="")
    a = ap.parse_args()
    out, rel = montar(a.larg)
    nome = f"d1_bd_blno_v5{a.sufixo}.png"
    Image.fromarray(out, "RGBA").save(N / "recursos" / nome)
    passo = a.larg + 1; grupo = 3 * a.larg + 2
    x0 = int(np.floor(418.0 - grupo / 2 + 0.5))
    print(f"{nome} | W {a.larg}, passo {passo}, grupo {grupo} px | algarismos: {rel}")
    print(f"envpsp.dat contador azul: ({x0 + 2 * passo}, 164, 10, 12, {passo}) → células {x0}/{x0 + passo}/{x0 + 2 * passo}, grupo x {x0}–{x0 + grupo - 1} (centro {x0 + grupo / 2})")
