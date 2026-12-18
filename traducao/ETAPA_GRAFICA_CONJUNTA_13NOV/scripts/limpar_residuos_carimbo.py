#!/usr/bin/env python3
"""Etapa gráfica (13/11): remove restos do texto JP no miolo claro dos carimbos s2_t00x (Discos 1 e 2, mesma arte PT).

  build/venv/bin/python limpar_residuos_carimbo.py <pt.png> <jp.png> <saida.png>

Resto (v2, pixel a pixel) = componente conexa, depois de descartar os pixels a < 1,5 px do transparente, de pixels escuros/âmbar (lum < 200, R − B > 30) com ≤ 30 px, a mais de 2 px de qualquer pixel
transparente (alfa < 128: a borda externa da explosão/balão tem pontinhos legítimos, também no JP) e sem tocar as letras
PT (componentes grandes, dilatadas 1 px). v3: além disso, ≥ 50 % dos pixels do resto têm de ter sido CONTORNO DO TEXTO JP (componente escura > 30 px no JP);
pontinhos que já eram da borda no JP ficam. Cada resto (dilatado 1 px) é preenchido por inpaint (TELEA, raio 3) a partir do
miolo vizinho e levado à cor mais próxima da PALETA DA PRÓPRIA IMAGEM PT (aprovada). Nenhum outro pixel muda.
Grava <saida>.mapa.png com os pixels alterados.
"""
import sys

import cv2
import numpy as np
from PIL import Image


def main(ent, jpf, sai):
    p = np.array(Image.open(ent).convert("RGBA"))
    j = np.array(Image.open(jpf).convert("RGBA"))
    rj = j[..., :3].astype(int)
    escj = ((rj.mean(2) < 200) & (j[..., 3] > 128) & ((rj[..., 0] - rj[..., 2]) > 30)).astype(np.uint8)
    nj, labj, stj, _ = cv2.connectedComponentsWithStats(escj, 8)
    texto_jp = np.isin(labj, [i for i in range(1, nj) if stj[i, 4] > 30])   # v3: contorno do texto JP (componente grande no JP)
    rgb = p[..., :3].astype(int)
    esc = ((rgb.mean(2) < 200) & (p[..., 3] > 128) & ((rgb[..., 0] - rgb[..., 2]) > 30)).astype(np.uint8)
    transp = p[..., 3] < 128
    dist = cv2.distanceTransform((~transp).astype(np.uint8), cv2.DIST_L2, 3)
    n0, lab0, st0, _ = cv2.connectedComponentsWithStats(esc, 8)
    grandes0 = np.isin(lab0, [i for i in range(1, n0) if st0[i, 4] > 30])
    esc = (esc.astype(bool) & ((dist >= 1.5) | grandes0)).astype(np.uint8)   # v2: borda (≤1 px do transparente) = arte legítima
    n, lab, st, _ = cv2.connectedComponentsWithStats(esc, 8)
    grandes = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 30])
    grandes = cv2.dilate(grandes.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    longe = dist >= 1.5
    resto = np.zeros(esc.shape, bool)
    achados = []
    for i in range(1, n):
        if st[i, 4] > 30:
            continue
        m = lab == i
        if longe[m].all() and not (m & grandes).any() and texto_jp[m].mean() >= 0.5:   # v3: era texto no JP
            resto |= m
            achados.append(tuple(int(v) for v in st[i, :4]))
    m = cv2.dilate(resto.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    m &= ~grandes & ~transp
    out = p.copy()
    if m.any():
        rgb_in = cv2.inpaint(np.ascontiguousarray(p[..., :3]), m.astype(np.uint8) * 255, 3, cv2.INPAINT_TELEA)
        pal = np.unique(p[~m].reshape(-1, 4), axis=0).astype(int)
        cand = np.concatenate([rgb_in[m].astype(int), p[m][:, 3:].astype(int)], 1)
        out[m] = pal[((cand[:, None, :] - pal[None]) ** 2).sum(2).argmin(1)]
    Image.fromarray(out, "RGBA").save(sai)
    mapa = np.zeros(p.shape[:2] + (3,), np.uint8)
    mapa[(out != p).any(2)] = (255, 0, 0)
    Image.fromarray(mapa).save(sai + ".mapa.png")
    print(f"{ent.split('/')[-1]}: restos {len(achados)} {achados}; pixels alterados {int((out != p).any(2).sum())}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
