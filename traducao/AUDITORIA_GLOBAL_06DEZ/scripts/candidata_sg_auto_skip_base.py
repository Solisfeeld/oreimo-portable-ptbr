#!/usr/bin/env python3
"""P11 — CANDIDATA (não formalizada): sg_auto_skip do D2 com as letras PT transladadas verticalmente por faixa.

Mesmo método aprovado de `traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts/recompor_auto_skip_d2.py` (base = JP do D2 pixel a pixel;
texto JP coberto pela cor da linha; letras PT entram com a cobertura medida no PT da F14 pelo canal azul). A ÚNICA mudança: a
cobertura da linha y da faixa k vem da linha y − dy[k] do PT (translação vertical inteira), SÓ nas colunas do texto (x ≥ 38);
o ■ fica onde está (corrigido em 06/12: a 1ª candidata movia o ■ junto — arquivada em `_descartada_quadrado_movido/`). Com dy = 0,0,0 o resultado tem de
ser idêntico a `RECURSOS_CORRIGIDOS/imagens/d2_sg_auto_skip_v1.png` (vigente, 22NOV_ap linha 344) — conferido pelo script.

Uso: candidata_sg_auto_skip_base.py SAIDA.png DY0,DY1,DY2
"""
import glob
import sys
from pathlib import Path
import numpy as np
from PIL import Image

E = Path(__file__).resolve().parents[2] / "ETAPA_GRAFICA_CONJUNTA_13NOV"
FAIXAS = ((0, 18), (18, 37), (37, 56))
X_TEXTO = 38   # ■ em x 31–36, vão em 37, texto a partir de 38 (medido no v1)


def gerar(dys):
    J = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__sg_auto_skip.gim.png"))[0]).convert("RGBA")).astype(float)
    P = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/pt/*__sg_auto_skip.gim.png"))[0]).convert("RGBA")).astype(float)
    out = J.copy()
    amarelo = np.array([255.0, 255.0, 0.0, 255.0])
    H, W = J.shape[:2]
    cobs = np.zeros((H, W))
    for y in range(H):          # cobertura PT por linha (igual ao método aprovado)
        aba_p = (P[y, :, 3] > 100) & (P[y, :, 2] > 40) & (P[y, :, 2] < 140) & (P[y, :, 1] < 215)
        if aba_p.sum() < 20:
            continue
        bp = np.median(P[y, aba_p, 2])
        cob = np.clip(1 - P[y, :, 2] / bp, 0, 1)
        cob[(P[y, :, 3] < 100) | (P[y, :, 1] < 195) | (np.arange(W) <= 28)] = 0
        cob[cob < 0.08] = 0
        cobs[y] = cob
    desloc = np.zeros((H, W))
    for (y0, y1), dy in zip(FAIXAS, dys):
        for y in range(y0, y1):
            ys = y - dy
            if y0 <= ys < y1:
                desloc[y, X_TEXTO:] = cobs[ys, X_TEXTO:]
            desloc[y, :X_TEXTO] = cobs[y, :X_TEXTO]      # o ■ (x 31–36) NÃO se move: já está na posição do EN
    for y in range(H):
        aba_j = (J[y, :, 3] > 100) & (J[y, :, 2] > 40) & (J[y, :, 2] < 140) & (J[y, :, 1] < 215)
        if aba_j.sum() < 20:
            continue
        fundo = np.median(J[y, aba_j], axis=0)
        letra_j = (J[y, :, 3] > 100) & (np.abs(J[y, :, :3] - fundo[:3]).max(1) > 3) & (J[y, :, 2] < 200) & (np.arange(W) > 28)
        out[y, letra_j] = fundo
        cob = desloc[y]
        zona = (J[y, :, 3] > 100) & (cob > 0)
        out[y, zona] = cob[zona, None] * amarelo + (1 - cob[zona, None]) * out[y, zona]
    return out.round().astype(np.uint8)


def main():
    saida, dys = Path(sys.argv[1]), [int(v) for v in sys.argv[2].split(",")]
    v1 = np.array(Image.open(E / "RECURSOS_CORRIGIDOS/imagens/d2_sg_auto_skip_v1.png").convert("RGBA"))
    z = gerar([0, 0, 0])
    print("dy=0 × vigente v1: px diferentes =", int((z != v1).any(-1).sum()))
    o = gerar(dys)
    saida.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(o, "RGBA").save(saida)
    print(saida, "dy =", dys, "| px ≠ v1:", int((o != v1).any(-1).sum()),
          "| alfa igual ao v1:", bool((o[..., 3] == v1[..., 3]).all()))


if __name__ == "__main__":
    main()
