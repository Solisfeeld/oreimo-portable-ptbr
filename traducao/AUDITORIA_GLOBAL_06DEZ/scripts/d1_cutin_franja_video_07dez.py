#!/usr/bin/env python3
"""D1 (07/12/2026): mede franja escura e halo claro de um cut-in no VÍDEO REAL do PPSSPP (OpenGL 2×, 960×544). Só leitura.

Entrada por versão: rotulo=video.avi=captura_sw1x.png=textura.png=X,Y
  * captura_sw1x.png: quadro de software 1× (480×272) com o cut-in parado (desenho 1:1, sem filtragem);
  * textura.png: o GIM do cut-in daquela ISO (RGBA), desenhado em (X,Y) na tela (posição achada por casamento exato no sw1x).
Passos:
  1. no vídeo, escolhe os quadros mais parecidos com o sw1x ampliado 2× (região do cut-in) e tira a mediana (quadro do cut-in parado);
  2. faixa = px da tela 2× cuja posição cai num texel de alfa 0 vizinho (8-vizinhança) de um texel de alfa > 0;
  3. em cada px da faixa: fundo = o sw1x naquele ponto (alfa 0 → só fundo); borda = cor visível do texel de alfa > 0 mais próximo
     (como aparece no sw1x). Com filtragem correta o px fica entre o fundo e a borda. Franja escura = lum < min(fundo, borda) − 16;
     halo claro = lum > max(fundo, borda) + 16.
Saída: TSV com as contagens, a mediana PNG e recortes ×3 lado a lado.
Uso: SAIDA rotulo=video=sw1x=textura=X,Y ...
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw


def lum(a):
    return a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114


def main():
    saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
    lin = ["versao\tquadros_mediana\tdist_min\tpx_faixa\tfranja_escura(<min-16)\thalo_claro(>max+16)\tfranja_escura_%\thalo_claro_%"]
    recortes = []
    for arg in sys.argv[2:]:
        rot, video, sw, tex, pos = arg.split("=")
        X, Y = map(int, pos.split(","))
        s = np.array(Image.open(sw).convert("RGB")).astype(float)
        t = np.array(Image.open(tex).convert("RGBA")).astype(float)
        h, w = t.shape[:2]
        x0, y0, x1, y1 = 2 * X, 2 * Y, 2 * (X + w), 2 * (Y + h)
        ref = cv2.resize(s, (960, 544), interpolation=cv2.INTER_NEAREST)[y0:y1, x0:x1]
        c = cv2.VideoCapture(video); quadros, dist = [], []
        while True:
            ok, f = c.read()
            if not ok:
                break
            f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
            if f.shape[:2] != (544, 960):
                f = cv2.resize(f, (960, 544), interpolation=cv2.INTER_AREA)
            reg = f[y0:y1, x0:x1].astype(float)
            dist.append(float(np.abs(reg - ref).mean()))
            quadros.append(f)
        d = np.array(dist); best = np.argsort(d)[:30]
        sel = [i for i in best if d[i] <= d[best[0]] * 1.3 + 2]
        med = np.median(np.stack([quadros[i] for i in sel]), 0)
        del quadros
        Image.fromarray(med.astype(np.uint8)).save(saida / f"MEDIANA_gl2x_{rot}.png")
        a = t[..., 3]
        op = a > 0
        viz = cv2.dilate(op.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
        faixa_t = viz & ~op
        # borda: cor (no sw1x) do texel opaco mais próximo
        _, lab = cv2.distanceTransformWithLabels((~op).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
        ys, xs = np.nonzero(op)
        cor_lab = np.zeros((lab.max() + 1, 3))
        cor_lab[lab[ys, xs]] = s[Y + ys, X + xs]
        n = fe = hc = 0
        marca = np.zeros((2 * h, 2 * w), np.uint8)
        for ty, tx in zip(*np.nonzero(faixa_t)):
            fundo = lum(s[Y + ty, X + tx]); borda = lum(cor_lab[lab[ty, tx]])
            for dy in (0, 1):
                for dx in (0, 1):
                    L = lum(med[y0 + 2 * ty + dy, x0 + 2 * tx + dx])
                    n += 1
                    if L < min(fundo, borda) - 16:
                        fe += 1; marca[2 * ty + dy, 2 * tx + dx] = 1
                    elif L > max(fundo, borda) + 16:
                        hc += 1; marca[2 * ty + dy, 2 * tx + dx] = 2
        lin.append(f"{rot}\t{len(sel)}\t{round(d[best[0]], 1)}\t{n}\t{fe}\t{hc}\t{100 * fe / n:.2f}\t{100 * hc / n:.2f}")
        reg = med[y0:y1, x0:x1].astype(np.uint8)
        vis = reg.copy(); vis[marca == 1] = (255, 0, 255); vis[marca == 2] = (0, 255, 255)
        recortes.append((rot, reg, vis))
        print(lin[-1], flush=True)
    (saida / "FRANJA_CUTIN_gl2x.tsv").write_text("\n".join(lin) + "\n", encoding="utf-8")
    k = 3
    W, H = 2 * 128 * k, 2 * 128 * k
    F = Image.new("RGB", (W * len(recortes), 2 * H + 40), "white"); dr = ImageDraw.Draw(F)
    for i, (rot, reg, vis) in enumerate(recortes):
        F.paste(Image.fromarray(reg).resize((W, H), Image.NEAREST), (i * W, 20))
        F.paste(Image.fromarray(vis).resize((W, H), Image.NEAREST), (i * W, H + 40))
        dr.text((i * W + 6, 4), f"{rot}: video OpenGL 2x (mediana), x3", fill="black")
        dr.text((i * W + 6, H + 24), f"{rot}: magenta = franja escura, ciano = halo claro", fill="black")
    F.save(saida / "FOLHA_FRANJA_CUTIN_gl2x.png")


if __name__ == "__main__":
    main()
