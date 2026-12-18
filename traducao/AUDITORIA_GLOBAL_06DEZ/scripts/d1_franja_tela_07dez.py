#!/usr/bin/env python3
"""D1 (07/12/2026): franja escura / halo claro em volta de uma arte desenhada com ESCALA (cut-in que desliza, balão de réplica
reduzido), sem depender da posição nem da escala. Só leitura.

Para cada versão: um quadro COM a arte e um quadro SEM ela (mesma cena, mesmo enquadramento), na mesma resolução, e uma caixa da tela
onde a arte fica (em coordenadas de 480×272; para quadros 960×544 a caixa é dobrada).
  * máscara = px que diferem do quadro sem a arte em > 24 (canal máximo), fechada morfologicamente;
  * anel externo = px da máscara com vizinho fora dela (a borda desenhada, onde a franja aparece);
  * para cada px do anel: fundo = o quadro sem a arte no mesmo ponto; miolo = mediana da luminância dos px da máscara a 2–4 px para
    dentro. Com filtragem correta o px fica entre o fundo e o miolo. Franja escura = lum < min(fundo, miolo) − 16;
    halo claro = lum > max(fundo, miolo) + 16.
Uso: SAIDA rotulo=com.png=sem.png=x0,y0,x1,y1 ...       (aceita .avi:N para o N-ésimo quadro de um vídeo)
"""
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw


def lum(a):
    return a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114


def ler(p):
    if ".avi:" in p:
        v, n = p.rsplit(":", 1)
        c = cv2.VideoCapture(v); c.set(cv2.CAP_PROP_POS_FRAMES, int(n)); ok, f = c.read()
        return cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(float)
    return np.array(Image.open(p).convert("RGB")).astype(float)


def medir(com, sem, caixa):
    x0, y0, x1, y1 = caixa
    A, B = com[y0:y1, x0:x1], sem[y0:y1, x0:x1]
    m = (np.abs(A - B).max(2) > 24).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    anel = m.astype(bool) & ~cv2.erode(m, np.ones((3, 3), np.uint8)).astype(bool)
    miolo_m = cv2.erode(m, np.ones((5, 5), np.uint8)).astype(bool)   # px da máscara pelo menos 2 px para dentro
    LA, LB = lum(A), lum(B)
    fe = hc = 0; marca = np.zeros(m.shape, np.uint8)
    H, W = m.shape
    for y, x in zip(*np.nonzero(anel)):
        ya, yb, xa, xb = max(0, y - 4), min(H, y + 5), max(0, x - 4), min(W, x + 5)
        viz = LA[ya:yb, xa:xb][miolo_m[ya:yb, xa:xb]]
        if viz.size == 0:
            continue
        mi = float(np.median(viz)); fu = LB[y, x]; L = LA[y, x]
        if L < min(fu, mi) - 16:
            fe += 1; marca[y, x] = 1
        elif L > max(fu, mi) + 16:
            hc += 1; marca[y, x] = 2
    return int(anel.sum()), fe, hc, A, marca


def main():
    saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)
    lin = ["versao\tpx_anel\tfranja_escura\thalo_claro\tfranja_escura_%\thalo_claro_%"]
    folhas = []
    for arg in sys.argv[2:]:
        rot, com, sem, cx = arg.split("=")
        C, S = ler(com), ler(sem)
        k = C.shape[1] // 480
        caixa = [int(v) * k for v in cx.split(",")]
        n, fe, hc, A, marca = medir(C, S, caixa)
        lin.append(f"{rot}\t{n}\t{fe}\t{hc}\t{100 * fe / max(n, 1):.2f}\t{100 * hc / max(n, 1):.2f}")
        print(lin[-1], flush=True)
        vis = A.copy(); vis[marca == 1] = (255, 0, 255); vis[marca == 2] = (0, 255, 255)
        folhas.append((rot, A.astype(np.uint8), vis.astype(np.uint8)))
    (saida / "FRANJA_TELA.tsv").write_text("\n".join(lin) + "\n", encoding="utf-8")
    esc = 3 if folhas[0][1].shape[1] <= 300 else 2
    h, w = folhas[0][1].shape[:2]
    F = Image.new("RGB", (w * esc * len(folhas), 2 * h * esc + 40), "white"); dr = ImageDraw.Draw(F)
    for i, (rot, a, v) in enumerate(folhas):
        F.paste(Image.fromarray(a).resize((w * esc, h * esc), Image.NEAREST), (i * w * esc, 20))
        F.paste(Image.fromarray(v).resize((w * esc, h * esc), Image.NEAREST), (i * w * esc, h * esc + 40))
        dr.text((i * w * esc + 4, 4), f"{rot} x{esc}", fill="black")
        dr.text((i * w * esc + 4, h * esc + 24), f"{rot}: magenta = franja escura, ciano = halo claro", fill="black")
    F.save(saida / "FOLHA_FRANJA_TELA.png")


if __name__ == "__main__":
    main()
