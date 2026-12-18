#!/usr/bin/env python3
"""Etapa gráfica (lote 4): sg_auto_skip.gim do DISCO 2 ("modo pular", "modo auto", "pular e auto") — cópia isolada.

  build/venv/bin/python recompor_auto_skip_d2.py

Defeitos do PT da candidata F14 (apontados pelo Mike): em cada aba, na faixa do texto, a 2ª linha ficou totalmente
transparente (alfa 0 — vê-se o jogo por trás, como um "traço preto") e a linha branca do topo foi repetida uma linha
abaixo, parecendo interrompida; o laranja da aba, que no JP clareia linha a linha, virou 3 faixas chapadas.
Correção: a base é o JP do Disco 2, pixel a pixel (linha branca, curva, degradê e transparência originais). Só as letras
mudam: o texto JP amarelo é coberto pela cor da própria linha da aba (mediana dos pixels sem letra daquela linha) e as
letras PT entram por cima com a cobertura (antisserrilhado) medida no PT atual pelo canal azul (amarelo = 0, aba = 67–95).
Nada é copiado do Disco 1 (lá a aba é verde). Saída: RECURSOS_CORRIGIDOS/imagens/d2_sg_auto_skip_v1.png
"""
import glob
from pathlib import Path

import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")


def main():
    J = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__sg_auto_skip.gim.png"))[0]).convert("RGBA")).astype(float)
    P = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/pt/*__sg_auto_skip.gim.png"))[0]).convert("RGBA")).astype(float)
    out = J.copy()
    amarelo = np.array([255.0, 255.0, 0.0, 255.0])
    H, W = J.shape[:2]
    for y in range(H):
        aba_j = (J[y, :, 3] > 100) & (J[y, :, 2] > 40) & (J[y, :, 2] < 140) & (J[y, :, 1] < 215)      # laranja da aba, sem letra
        if aba_j.sum() < 20:
            continue
        fundo = np.median(J[y, aba_j], axis=0)                                                        # cor da linha no JP
        # texto JP = todo pixel da aba que foge da cor da linha (inclui o antisserrilhado fraco, que deixava "fantasmas")
        letra_j = (J[y, :, 3] > 100) & (np.abs(J[y, :, :3] - fundo[:3]).max(1) > 3) & (J[y, :, 2] < 200) & (np.arange(W) > 28)
        out[y, letra_j] = fundo                                                                       # apaga o texto JP
        aba_p = (P[y, :, 3] > 100) & (P[y, :, 2] > 40) & (P[y, :, 2] < 140) & (P[y, :, 1] < 215)
        if aba_p.sum() < 20:
            continue
        bp = np.median(P[y, aba_p, 2])                                                                # azul da aba no PT
        cob = np.clip(1 - P[y, :, 2] / bp, 0, 1)
        cob[(P[y, :, 3] < 100) | (P[y, :, 1] < 195) | (np.arange(W) <= 28)] = 0                        # só letras amarelas
        cob[cob < 0.08] = 0
        zona = (J[y, :, 3] > 100) & (cob > 0)
        out[y, zona] = cob[zona, None] * amarelo + (1 - cob[zona, None]) * out[y, zona]
    o = out.round().astype(np.uint8)
    saida = E / "RECURSOS_CORRIGIDOS/imagens/d2_sg_auto_skip_v1.png"
    Image.fromarray(o, "RGBA").save(saida)
    j8 = J.astype(np.uint8)
    am = lambda a: (a[..., 1].astype(int) > 195) & (a[..., 2] < 150) & (a[..., 3] > 100)
    fora = (o != j8).any(2) & ~am(o) & ~am(j8)
    print(saida.name, "| cores:", len(np.unique(o.reshape(-1, 4), axis=0)), "| pixels ≠ JP fora das letras (JP ou PT):", int(fora.sum()),
          "| transparência igual à do JP:", bool(((o[..., 3] == 0) == (j8[..., 3] == 0)).all()))


if __name__ == "__main__":
    main()
