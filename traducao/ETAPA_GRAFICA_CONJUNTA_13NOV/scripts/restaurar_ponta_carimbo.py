#!/usr/bin/env python3
"""Etapa gráfica (13/11): ponta superior esquerda dos carimbos de explosão s2_t001/002/005/006 (Discos 1 e 2) — v8.

  build/venv/bin/python restaurar_ponta_carimbo.py <base.png> <saida.png>

base = carimbo com o degradê JP recomposto (recompor_carimbo_jp.py) SEM o preenchimento do "entalhe" (G12/v4, descartado).

Geometria medida no JP (igual nos 4 carimbos; marcação do Mike de 13/11, linha vermelha):
  * a explosão tem uma ponta atrás de 京介. O que se vê dela no JP: a faixa amarela entre o 京 e o 介 (x 39–44, y 21–40),
    com a borda ESQUERDA vertical em x ≈ 38,7 (coluna 38 com cobertura ~0,3) e a borda de CIMA em y ≈ 20,2
    (linha 20: alfa 206/186 em x 41/42 = cobertura 0,81/0,73), descendo de leve para a direita (0,08 px por px);
  * do outro lado do 介, o vale em (70,6; 22,5), onde essa borda encontra a borda esquerda da ponta grande
    (x = 71,0 + 0,4·(21,5 − y), medida nas linhas 16–22);
  * entre x 45 e x 70 a borda fica escondida pelo 介: usa-se a reta que liga os dois trechos visíveis (as bordas da
    explosão são retas); acima de y 20 o JP é transparente em x 41–46 e x 66–71, logo a ponta NÃO sobe além disso.
Na versão PT, o corpo do balão já é opaco de y 22 para baixo; as letras de "Kyousuke" começam em y 20–21, exatamente
sobre a borda da ponta. Diferença real: os pixels das linhas 20–22 nos vãos entre as letras, que no PT ficaram
transparentes ou semitransparentes onde o JP tem balão. Este script preenche SÓ esses pixels: balão (cor da borda JP)
por baixo da tinta PT existente, com a cobertura do modelo (superamostragem 8×8), e leva o resultado à paleta da base.
Nenhum pixel opaco da base muda; nada muda fora de x 38–71, y 19–23.
"""
import sys

import numpy as np
from PIL import Image

AX, AY, INCL = 41.5, 20.19, 0.08        # borda de cima: y = AY + INCL·(x − AX)
XESQ = 38.7                             # borda esquerda (vertical)
COR = np.array([255.0, 204.0, 30.0])    # amarelo do balão junto dessa borda no JP (x 39–44, y 21–23)
SS = 8


def cobertura(x, y):
    n = 0
    for i in range(SS):
        for k in range(SS):
            xs, ys = x + (i + 0.5) / SS, y + (k + 0.5) / SS
            if xs >= XESQ and ys >= AY + INCL * (xs - AX) and xs <= 71.0 + 0.4 * (21.5 - ys):
                n += 1
    return n / (SS * SS)


def main(ent, sai):
    b = np.array(Image.open(ent).convert("RGBA")).astype(float)
    out = b.copy()
    m = np.zeros(b.shape[:2], bool)
    for y in range(19, 24):
        for x in range(38, 72):
            a_t = b[y, x, 3] / 255
            c = cobertura(x, y)
            if a_t >= 0.98 or c <= 0.02:
                continue
            a = a_t + c * (1 - a_t)
            out[y, x, :3] = (b[y, x, :3] * a_t + COR * c * (1 - a_t)) / a
            out[y, x, 3] = 255 * a
            m[y, x] = True
    o = out.round().astype(np.uint8)
    orig = b.astype(np.uint8)
    pal = np.unique(orig.reshape(-1, 4), axis=0).astype(float)
    pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)
    o[m] = pal[((pre(o[m].astype(float))[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)].astype(np.uint8)
    m &= (o != orig).any(2)
    Image.fromarray(o, "RGBA").save(sai)
    ys, xs = np.where(m)
    print(f"{sai.split('/')[-1]}: {int(m.sum())} px alterados (x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()}); "
          f"alterados fora da zona: {int(((o != orig).any(2) & ~m).sum())}; cores: {len(np.unique(o.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
