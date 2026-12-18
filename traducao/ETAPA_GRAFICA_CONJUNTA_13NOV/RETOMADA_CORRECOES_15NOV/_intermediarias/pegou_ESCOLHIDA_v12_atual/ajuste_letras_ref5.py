#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v11: encaixa cada letra de alta resolução (contornos do desenho do Figma; "o" da v10) na letra
correspondente da referência do Mike (ref5, 210×74): para cada letra, escala horizontal, escala vertical e posição (subpixel)
que minimizam a diferença do preenchimento renderizado na escala da ref5 com o preenchimento da ref5 (e e g, que se tocam
na ref5, juntos). Resultado: o MESMO desenho de alta resolução, com a medida, a altura, a linha de base e o espaçamento que
o Mike deu a cada letra na ref5. Salva _intermediarias/pegou_v11/ajuste_ref5.json.

  ajuste_letras_ref5.py
"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from scipy.optimize import minimize
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_v9 as v9, pegou_v10 as v10  # noqa: E402

SAIDA = Path(__file__).resolve().parents[1] / "_intermediarias/pegou_v11/ajuste_ref5.json"
SS = 4
S0 = 1 / 1.930        # escala Figma → ref5 (medida pelo "u" e pelo "P")


def ref5():
    a = np.array(Image.open(v10.REF5).convert("RGB")).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    nuc = ((g - r > 25) & (g - b > 35)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(nuc, 8)
    ids = sorted([i for i in range(1, n) if st[i, 4] > 100], key=lambda i: st[i, 0])
    alfa = np.clip((235 - b) / 190, 0, 1)
    perto = cv2.dilate((lab > 0).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    return np.where(perto, alfa, 0).astype(np.float32), lab, ids


def render(glifo, p, shape):
    sx, sy, tx, ty = p
    w = max(1, int(round(glifo.shape[1] * S0 * sx * SS))); h = max(1, int(round(glifo.shape[0] * S0 * sy * SS)))
    g = cv2.resize(glifo, (w, h), interpolation=cv2.INTER_AREA)
    M = np.float32([[1, 0, tx * SS], [0, 1, ty * SS]])
    big = cv2.warpAffine(g, M, (shape[1] * SS, shape[0] * SS), flags=cv2.INTER_LINEAR)
    return cv2.resize(big, (shape[1], shape[0]), interpolation=cv2.INTER_AREA)


def main():
    R, lab, ids = ref5()
    G = v9._extrai()
    al, ox, oy, _ = v10.o_novo()
    G["o"] = (al, ox, oy)
    grupos = [(["P"], [ids[0]]), (["e", "g"], [ids[1]]), (["o"], [ids[2]]), (["u"], [ids[3]]), (["!"], [ids[4], ids[5]])]
    res = {}
    for letras, comp in grupos:
        zona = cv2.dilate(np.isin(lab, comp).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        ys, xs = np.where(np.isin(lab, comp))
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        # chute inicial: e/g lado a lado na caixa; os demais na caixa
        p0 = []
        if letras == ["e", "g"]:
            we = G["e"][0].shape[1] * S0; p0 = [1, 1, x0, y0, 1, 1, x0 + we + 0.5, y0]
        else:
            p0 = [1, 1, x0, y0]
        def custo(p):
            acc = np.zeros(R.shape, np.float32)
            for i, L in enumerate(letras):
                acc = np.maximum(acc, render(G[L][0], p[4 * i:4 * i + 4], R.shape))
            return float((((acc - R) ** 2)[zona]).sum())
        best = minimize(custo, p0, method="Nelder-Mead", options=dict(xatol=0.01, fatol=1e-3, maxiter=4000))
        best = minimize(custo, best.x, method="Nelder-Mead", options=dict(xatol=0.005, fatol=1e-4, maxiter=4000))
        acc = np.zeros(R.shape, np.float32)
        for i, L in enumerate(letras):
            p = [float(v) for v in best.x[4 * i:4 * i + 4]]
            res[L] = dict(sx=p[0], sy=p[1], tx=p[2], ty=p[3])
            acc = np.maximum(acc, render(G[L][0], p, R.shape))
        A, B = acc > 0.5, R > 0.5
        iou = (A & B & zona).sum() / ((A | B) & zona).sum()
        print(f"{'+'.join(letras):5s} " + "  ".join(f"{L}: sx {res[L]['sx']:.3f} sy {res[L]['sy']:.3f} x {res[L]['tx']:.2f} y {res[L]['ty']:.2f}"
                                               for L in letras) + f"   IoU {iou:.3f}")
    SAIDA.write_text(json.dumps(res, indent=1))
    print("salvo", SAIDA)


if __name__ == "__main__":
    main()
