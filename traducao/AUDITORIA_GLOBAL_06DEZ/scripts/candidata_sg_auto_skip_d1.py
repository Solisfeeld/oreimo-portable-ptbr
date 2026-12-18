#!/usr/bin/env python3
"""P11 / complemento item 3 — CANDIDATA (não formalizada) do sg_auto_skip do DISCO 1: mesmas translações verticais do texto
da candidata do D2 (bases nas linhas 13/31/49, iguais ao EN), ■ parado.

O D1 não tem PNG vigente deste recurso no manifesto 22NOV_ap (o D1 é o entregue); a base é a textura do D1 ENTREGUE
(`entrega/Oreimo_Disco1_PTBR.iso`, lida sem modificar). Faixa do D1 = verde (89,214,0) com degradê só no alfa; letras =
mistura da faixa com amarelo (255,255,0,255) pela cobertura c = (R − R_faixa)/(255 − R_faixa).
Passos: (1) cobertura das letras PT por linha; (2) apaga as letras (cor da faixa daquela linha); (3) recoloca as letras com a
cobertura transladada dy[k] SÓ nas colunas do texto (x ≥ 38); só os px cuja cobertura muda são reescritos (com dy = 0,0,0
o resultado é idêntico ao entregue — verificado pelo script).

Uso: candidata_sg_auto_skip_d1.py ENTREGUE.png SAIDA.png DY0,DY1,DY2 [--base-jp JP.png]
  --base-jp: em vez de mexer no entregue, recompõe sobre o JP do D1 pixel a pixel (como o método aprovado do D2): o texto
  EN/JP é coberto pela cor da faixa daquela linha do JP e as letras PT (cobertura medida no entregue) entram com a translação.
  Corrige também o degradê de alfa da faixa, que no entregue ficou em 2 degraus (195/178) em vez de 198→170.
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

FAIXAS = ((0, 18), (18, 37), (37, 56))
X_TEXTO, X_MIN = 38, 29
AMARELO = np.array([255.0, 255.0, 0.0, 255.0])


def gerar(P, dys):
    H, W = P.shape[:2]
    out = P.copy()
    fundo = {}
    cob = np.zeros((H, W))
    for y in range(H):
        fx = (P[y, :, 3] > 100) & (P[y, :, 0] < 95) & (P[y, :, 2] < 60) & (P[y, :, 1] > 150)
        if fx.sum() < 15:
            continue
        cores, n = np.unique(P[y, fx], axis=0, return_counts=True)
        f = cores[n.argmax()]
        fundo[y] = f
        letra = (P[y, :, 3] > 100) & (P[y, :, 2] < 60) & (P[y, :, 0] > f[0]) & (np.arange(W) >= X_MIN)
        cob[y, letra] = np.clip((P[y, letra, 0] - f[0]) / (255.0 - f[0]), 0, 1)
    desl = np.zeros_like(cob)
    for (y0, y1), dy in zip(FAIXAS, dys):
        for y in range(y0, y1):
            desl[y, :X_TEXTO] = cob[y, :X_TEXTO]
            if y0 <= y - dy < y1:
                desl[y, X_TEXTO:] = cob[y - dy, X_TEXTO:]
    for y, f in fundo.items():
        muda = desl[y] != cob[y]                 # só os px cuja cobertura mudou; o resto fica idêntico ao entregue
        out[y, muda] = desl[y, muda, None] * AMARELO + (1 - desl[y, muda, None]) * f
    return out.round().astype(np.uint8)


def cobertura_e_fundo(P):
    H, W = P.shape[:2]
    fundo, cob = {}, np.zeros((H, W))
    for y in range(H):
        fx = (P[y, :, 3] > 100) & (P[y, :, 0] < 95) & (P[y, :, 2] < 60) & (P[y, :, 1] > 150)
        if fx.sum() < 15:
            continue
        cores, n = np.unique(P[y, fx], axis=0, return_counts=True)
        f = cores[n.argmax()]
        fundo[y] = f
        letra = (P[y, :, 3] > 100) & (P[y, :, 2] < 60) & (P[y, :, 0] > f[0]) & (np.arange(W) >= X_MIN)
        cob[y, letra] = np.clip((P[y, letra, 0] - f[0]) / (255.0 - f[0]), 0, 1)
    return fundo, cob


def recompor_jp(J, P, dys):
    fj, cj = cobertura_e_fundo(J)
    _, cp = cobertura_e_fundo(P)
    out = J.copy()
    for (y0, y1), dy in zip(FAIXAS, dys):
        for y in range(y0, y1):
            if y not in fj:
                continue
            f = fj[y]
            out[y, cj[y] > 0] = f                       # apaga o texto EN/JP (e o ■, recolocado abaixo)
            c = np.zeros(J.shape[1])
            c[:X_TEXTO] = cp[y, :X_TEXTO]
            if y0 <= y - dy < y1:
                c[X_TEXTO:] = cp[y - dy, X_TEXTO:]
            m = c > 0
            out[y, m] = c[m, None] * AMARELO + (1 - c[m, None]) * f
    return out.round().astype(np.uint8)


def main():
    args = sys.argv[1:]
    base_jp = None
    if "--base-jp" in args:
        i = args.index("--base-jp"); base_jp = Path(args[i + 1]); args = args[:i] + args[i + 2:]
    ent, saida, dys = Path(args[0]), Path(args[1]), [int(v) for v in args[2].split(",")]
    if base_jp:
        J = np.array(Image.open(base_jp).convert("RGBA")).astype(float)
        P = np.array(Image.open(ent).convert("RGBA")).astype(float)
        o = recompor_jp(J, P, dys)
        z = recompor_jp(J, P, [0, 0, 0]).astype(int)
        d = np.abs(z - P.astype(int)).max(-1)
        print(f"base JP, dy=0 × entregue: px ≠ {int((d > 0).sum())}, máx {int(d.max())} (esperado: degradê da faixa restaurado)")
        saida.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(o, "RGBA").save(saida)
        print(saida, "dy =", dys, "| cores:", len(np.unique(o.reshape(-1, 4), axis=0)))
        return
    P = np.array(Image.open(ent).convert("RGBA")).astype(float)
    z = gerar(P, [0, 0, 0]).astype(int)
    d = np.abs(z - P.astype(int)).max(-1)
    print(f"dy=0 × entregue: px com diferença {int((d > 0).sum())}, máx {int(d.max())} (reconstrução por cobertura)")
    o = gerar(P, dys)
    saida.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(o, "RGBA").save(saida)
    print(saida, "dy =", dys, "| px ≠ entregue:", int((o != P.astype(np.uint8)).any(-1).sum()),
          "| cores:", len(np.unique(o.reshape(-1, 4), axis=0)))


if __name__ == "__main__":
    main()
