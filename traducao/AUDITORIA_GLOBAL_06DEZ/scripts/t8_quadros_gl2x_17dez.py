#!/usr/bin/env python3
"""T-8 (17/12/2026): quadros OpenGL 2× das páginas das Dicas a partir do vídeo gravado (OREIMO_GRAVAR=1) no PPSSPP isolado.

Em OpenGL a captura pela API sai preta; por isso a sessão grava o vídeo e, para cada página, este script escolhe o quadro mais parecido com
a captura software 1× da mesma página e da mesma ISO, ampliada ×2 por vizinho mais próximo (mesmo método de t8_quadros_gl2x_16dez.py).
Grava o quadro inteiro em PNG (sem perda) e um JSON com a diferença média por canal (0–255) do melhor quadro, o índice e a resolução.
Uso: t8_quadros_gl2x_17dez.py VIDEO.avi PASTA_SW1X SAIDA NOME [NOME…]   (NOME = prefixo da captura sw1x, sem "_a.png")
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image


def main():
    vid, sw, sai, nomes = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4:]
    sai.mkdir(parents=True, exist_ok=True)
    c = cv2.VideoCapture(str(vid))
    ok, f = c.read()
    if not ok:
        raise SystemExit("vídeo vazio")
    h, w = f.shape[:2]
    refs = {n: cv2.resize(np.asarray(Image.open(sw / f"{n}_a.png").convert("RGB"))[:, :, ::-1], (w, h),
                          interpolation=cv2.INTER_NEAREST).astype(np.int16) for n in nomes}
    best = {n: (1e9, -1, None) for n in nomes}
    i = 0
    while ok:
        fi = f.astype(np.int16)
        for n, r in refs.items():
            dif = float(np.abs(fi - r).mean())
            if dif < best[n][0]:
                best[n] = (dif, i, f.copy())
        ok, f = c.read()
        i += 1
    res = {"video": str(vid), "quadros": i, "resolucao": [w, h], "paginas": {}}
    for n, (dif, idx, q) in best.items():
        cv2.imwrite(str(sai / f"GL2x_{n}.png"), q)
        res["paginas"][n] = {"quadro": idx, "dif_media_vs_sw1x_x2": round(dif, 2)}
    (sai / "quadros_gl2x.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
