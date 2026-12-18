#!/usr/bin/env python3
"""Etapa gráfica (13/11): carimbos s2_t00x — preserva o preenchimento/degradê JP fora do texto PT.

  build/venv/bin/python recompor_carimbo_jp.py <jp.png> <pt_corrigido.png> <saida.png> [--tinta-estrita]

--tinta-estrita (v8): só o contorno marrom conta como tinta das letras; sem a opção, comportamento da v7.

pt_corrigido = a versão já limpa (v3/v4: restos removidos, entalhe fechado). Regras:
  * tinta PT (letras + contorno + brilho) = pixels do PT que diferem do JP e que pertencem às letras PT: máscara das
    componentes conexas de "tinta PT" (contorno marrom R−B>30 e lum<200, ou preenchimento laranja/amarelo saturado
    ligado a ele), dilatada 2 px;
  * texto JP = idem no JP, dilatada 2 px;
  * fora das duas máscaras: pixel do JP (silhueta, pontas, contorno amarelo, degradê, transparência exatamente iguais);
  * dentro do texto JP e fora da tinta PT: inpaint (Navier-Stokes) do JP sem o texto, a partir do degradê vizinho;
  * dentro da tinta PT: pixel do PT (as letras aprovadas não mudam);
  * alfa: o do JP fora da tinta PT, salvo onde o PT corrigido acrescentou silhueta (entalhe G12) — ali, o do PT;
  * cores: só os pixels refeitos vão à paleta mais próxima (paleta JP ∪ cores da tinta PT).
"""
import sys

import cv2
import numpy as np
from PIL import Image


ESTRITA = False   # v8: contorno das letras = só o marrom (R < 200). Na v7 o critério (média < 200) também pegava o
                  # amarelo saturado das pontas da explosão, que por isso não ficava igual ao JP.


def tinta(a, dil=5):
    rgb = a[..., :3].astype(int)
    if ESTRITA:
        contorno = (rgb[..., 0] < 200) & (a[..., 3] > 128) & ((rgb[..., 0] - rgb[..., 2]) > 30)
    else:
        contorno = (rgb.mean(2) < 200) & (a[..., 3] > 128) & ((rgb[..., 0] - rgb[..., 2]) > 30)
    n, lab, st, _ = cv2.connectedComponentsWithStats(contorno.astype(np.uint8), 8)
    grandes = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 30])
    # o interior das letras (laranja/amarelo) fica dentro do contorno: fecha os buracos da máscara das letras
    m = grandes.astype(np.uint8)
    cnt, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cheio = np.zeros_like(m)
    cv2.drawContours(cheio, cnt, -1, 1, thickness=cv2.FILLED)
    return cv2.dilate(cheio, np.ones((dil, dil), np.uint8)) > 0


def main(fj, fp, fs):
    j = np.array(Image.open(fj).convert("RGBA"))
    p = np.array(Image.open(fp).convert("RGBA"))
    mp, mj = tinta(p), tinta(j, 9)          # o brilho dos kanjis JP vai ~4 px além do contorno
    opaco = p[..., 3] >= 128                 # silhueta = a do PT (igual à do JP fora da etiqueta; entalhe G12 fechado)
    # v7: o degradê da explosão/balão é função da distância até a borda (amarelo junto da borda e das pontas, branco no
    # centro). Mede-se essa função no JP, fora do texto JP, e com ela se preenche a área antes ocupada pelos kanjis.
    dist = cv2.distanceTransform(opaco.astype(np.uint8), cv2.DIST_L2, 5)
    dj = cv2.distanceTransform((j[..., 3] >= 128).astype(np.uint8), cv2.DIST_L2, 5)
    amostra = (j[..., 3] >= 250) & ~mj
    lut = {}
    for k in range(0, int(dist.max()) + 2):
        sel = amostra & (np.round(dj) == k)
        if sel.sum() >= 5:
            lut[k] = np.median(j[sel][:, :3], axis=0)
    ks = sorted(lut)
    def cor(dv):
        k = int(round(dv))
        if k in lut:
            return lut[k]
        return lut[min(ks, key=lambda q: abs(q - k))]
    refazer = mj & ~mp & opaco
    out = j.copy()
    for y, x in zip(*np.where(refazer)):
        out[y, x, :3] = cor(dist[y, x]); out[y, x, 3] = 255
    out[mp] = p[mp]
    out[~opaco] = p[~opaco]                  # transparência = a do PT (etiqueta 京介 fora da arte removida)
    acresc = opaco & (j[..., 3] < 128)       # silhueta acrescentada (entalhe G12)
    out[acresc] = p[acresc]
    pal = np.unique(np.concatenate([j.reshape(-1, 4), p[mp].reshape(-1, 4)]), axis=0).astype(int)
    pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
    out[refazer] = pal[((pre(out[refazer].astype(float))[:, None] - pre(pal.astype(float))[None]) ** 2).sum(2).argmin(1)]
    Image.fromarray(out, "RGBA").save(fs)
    igual_jp = int(((out == j).all(2)).sum())
    print(f"{fs.split('/')[-1]}: tinta PT {int(mp.sum())} px; refeitos pela função de distância {int(refazer.sum())}; idênticos ao JP {igual_jp}/{j.shape[0] * j.shape[1]}")


if __name__ == "__main__":
    if "--tinta-estrita" in sys.argv:
        ESTRITA = True
        sys.argv.remove("--tinta-estrita")
    main(*sys.argv[1:4])
