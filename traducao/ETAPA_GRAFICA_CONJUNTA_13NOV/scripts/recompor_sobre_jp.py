#!/usr/bin/env python3
"""Etapa gráfica (13/11): recompõe uma imagem PT SOBRE o JP original, preservando todos os pixels fora do texto.

  build/venv/bin/python recompor_sobre_jp.py <jp.png> <pt_atual.png> <saida.png> --tipo aviso|claro [--cor R,G,B]

Problema que corrige: a imagem PT foi reconvertida inteira (requantização), apagando degradês e marcas d'água fora do
texto (CG200A/CG300A: logotipo de fundo apagado; sg_page: faixas no círculo). Método:
  1. base = JP com o texto JP removido por inpaint (OpenCV TELEA) numa máscara do texto JP dilatada;
  2. tinta do texto PT = a do PT atual (mesmo texto, fonte, corpo e posição já aprovados), recortada pela máscara de tinta;
     aviso (texto colorido sobre branco): alfa da tinta = distância do branco ÷ distância da cor do texto;
     claro (texto branco sobre fundo colorido): pixels do PT claros (mín. RGB ≥ 150) na faixa do texto, + 1 px de borda;
  3. só os pixels da máscara (texto JP removido ∪ tinta PT) vão para a cor mais próxima da PALETA JP; o resto = JP byte a byte.
Grava também <saida>.mapa.png (pixels alterados × JP) e imprime quantos pixels fora da máscara mudaram (tem de ser 0).
"""
import argparse

import cv2
import numpy as np
from PIL import Image


def paleta_jp(j, a, m):
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(float)
    pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
    out = j.copy()
    px = pre(a[m].astype(float))
    out[m] = pal[((px[:, None, :] - pre(pal)[None]) ** 2).sum(2).argmin(1)].astype(np.uint8)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("jp"); ap.add_argument("pt"); ap.add_argument("saida")
    ap.add_argument("--tipo", choices=("aviso", "claro"), required=True)
    ap.add_argument("--cor", default="")
    ap.add_argument("--dil-jp", type=int, default=3)
    a = ap.parse_args()
    j = np.array(Image.open(a.jp).convert("RGBA"))
    p = np.array(Image.open(a.pt).convert("RGBA"))
    assert j.shape == p.shape
    rgb_j, rgb_p = j[..., :3].astype(int), p[..., :3].astype(int)
    k = lambda n: np.ones((2 * n + 1, 2 * n + 1), np.uint8)
    if a.tipo == "aviso":
        cor = np.array([int(x) for x in a.cor.split(",")])
        # texto JP: pixels coloridos (saturação alta) — mesma regra do gerador original
        sat_j = rgb_j.max(2) - rgb_j.min(2)
        txt_j = (sat_j > 60) & (j[..., 3] > 0)
        sat_p = rgb_p.max(2) - rgb_p.min(2)
        tinta_p = (sat_p > 25) & (p[..., 3] > 0)
    else:
        txt_j = (rgb_j.min(2) >= 150) & (j[..., 3] > 200)
        tinta_p = (rgb_p.min(2) >= 150) & (p[..., 3] > 200)
        # só a faixa onde há texto (linhas com tinta no PT ou no JP)
    mj = cv2.dilate(txt_j.astype(np.uint8), k(a.dil_jp)) > 0
    base_rgb = cv2.inpaint(np.ascontiguousarray(j[..., :3]), mj.astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA)
    base = j.copy()
    base[..., :3][mj] = base_rgb[mj]
    out = base.astype(float)
    if a.tipo == "aviso":
        branco = np.array([255, 255, 255])
        dist = np.linalg.norm(rgb_p - branco, axis=2) / np.linalg.norm(cor - branco)
        alfa = np.clip(dist, 0, 1) * (cv2.dilate(tinta_p.astype(np.uint8), k(1)) > 0)
        for c in range(3):
            out[..., c] = out[..., c] * (1 - alfa) + cor[c] * alfa
        mp = alfa > 0.02
    else:
        mp = cv2.dilate(tinta_p.astype(np.uint8), k(1)) > 0
        out[mp] = p[mp]
    mascara = mj | mp
    res = paleta_jp(j, out.round().astype(np.uint8), mascara)
    fora = int(((res != j).any(2) & ~mascara).sum())
    Image.fromarray(res, "RGBA").save(a.saida)
    mapa = np.zeros(j.shape[:2] + (3,), np.uint8)
    mapa[(res != j).any(2)] = (255, 0, 0)
    Image.fromarray(mapa).save(a.saida + ".mapa.png")
    print(f"{a.saida}: máscara {int(mascara.sum())} px; alterados {int((res != j).any(2).sum())}; fora da máscara {fora}; cores {len(np.unique(res.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
