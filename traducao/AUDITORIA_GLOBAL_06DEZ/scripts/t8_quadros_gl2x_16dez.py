#!/usr/bin/env python3
"""T-8 (16/12/2026): quadros OpenGL 2× do vídeo da sessão 5 (ISO entregue do D1, só leitura) para as 5 páginas, na entrega e com o
texto temporário em memória. Para cada página, escolhe o quadro do vídeo mais parecido com a captura software 1× da sessão 4 ampliada ×2
(vizinho mais próximo) — mesmo método de d1_folha_janela118_07dez.py — e grava o quadro inteiro em PNG (sem perda) + uma folha.
Uso: t8_quadros_gl2x_16dez.py VIDEO.avi S4_capturas SAIDA
"""
import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

PAGS = ["08", "18", "22", "46", "64"]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)


def main():
    vid, s4, sai = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); sai.mkdir(parents=True, exist_ok=True)
    refs = {}
    for est in ("orig2", "mod2"):
        for no in PAGS:
            r = np.asarray(Image.open(s4 / f"{est}_no{no}_a.png").convert("RGB"))
            refs[(est, no)] = cv2.resize(r, (960, 544), interpolation=cv2.INTER_NEAREST).astype(np.int16)
    best = {k: (1e9, -1, None) for k in refs}
    c = cv2.VideoCapture(str(vid)); i = 0
    while True:
        ok, f = c.read()
        if not ok:
            break
        f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
        fi = f.astype(np.int16)
        for k, r in refs.items():
            d = float(np.abs(fi[::2, ::2] - r[::2, ::2]).mean())
            if d < best[k][0]:
                best[k] = (d, i, f.copy())
        i += 1
    med = {}
    for (est, no), (d, idx, f) in best.items():
        Image.fromarray(f).save(sai / f"gl2x_{est}_no{no}_quadro{idx}.png")
        med[f"{est}_no{no}"] = dict(quadro=idx, dif_media_vs_sw1x_ampliada=round(d, 2))
    json.dump(dict(video=vid.name, quadros_lidos=i, escolhidos=med), open(sai / "quadros_gl2x.json", "w"), ensure_ascii=False, indent=1)
    # folha: por página, entrega × memória (quadros inteiros reduzidos a 50% para caber) + faixa do título em tamanho real 2×
    linhas = []
    for no in PAGS:
        o, m = (Image.fromarray(best[(e, no)][2]) for e in ("orig2", "mod2"))
        lin = Image.new("RGB", (1920 + 8, 544 + 30), (20, 20, 20)); d = ImageDraw.Draw(lin)
        d.text((6, 4), f"No. {no} — OpenGL 2× — ENTREGA (quadro {best[('orig2', no)][1]})", fill=(255, 255, 255), font=F)
        d.text((968, 4), f"No. {no} — OpenGL 2× — MEMÓRIA (quadro {best[('mod2', no)][1]})", fill=(255, 255, 255), font=F)
        lin.paste(o, (0, 30)); lin.paste(m, (968, 30)); linhas.append(lin)
    g = Image.new("RGB", (1928, sum(l.height for l in linhas)), (20, 20, 20)); y = 0
    for l in linhas:
        g.paste(l, (0, y)); y += l.height
    g.save(sai / "FOLHA_T8_paginas_entrega_memoria_gl2x.png")
    print(json.dumps(med))


if __name__ == "__main__":
    main()
