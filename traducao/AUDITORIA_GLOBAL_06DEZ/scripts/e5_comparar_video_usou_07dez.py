#!/usr/bin/env python3
"""Compara no VÍDEO REAL (OpenGL 2×) o USOU!! do PT anterior (s16, ISO 22NOV_ap) e do PT experimental (s20, ISO EXP E5) no mesmo ponto
do jogo (janela 946, parede clara). Para cada vídeo: quadros com a explosão; estado pelo tamanho da tinta branca DENTRO da caixa do
vermelho; mediana dos quadros de cada estado; quadro de referência sem ícone (mediana de quadros anteriores). Mede, em volta do ícone
(até 2 px), os px de tela mais escuros (franja escura) e mais claros (franja clara) que a parede em > 16 de luminância, sem tom
vermelho. E a diferença direta experimental − anterior. Só leitura. Uso: SAIDA anterior.avi experimental.avi"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
X0, X1, Y0, Y1 = 90, 200, 45, 130
saida = Path(sys.argv[1]); saida.mkdir(parents=True, exist_ok=True)


def lum(a):
    return a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114


def ler(v):
    c = cv2.VideoCapture(v); buf = []; ref = None; est = {"pequeno": [], "grande": []}
    while True:
        ok, f = c.read()
        if not ok:
            break
        a = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)[Y0:Y1, X0:X1].astype(float)
        red = (a[..., 0] > 200) & (a[..., 1] < 60) & (a[..., 2] < 60)
        if red.sum() < 400:
            buf.append(a); buf = buf[-40:]; continue
        if ref is None:
            ref = np.median(np.stack(buf[-30:-6]), 0)
        ys, xs = np.nonzero(red)
        cx = slice(xs.min(), xs.max() + 1); cy = slice(ys.min(), ys.max() + 1)
        br = a[cy, cx].min(-1) > 200
        bx = np.nonzero(br.any(0))[0]
        larg = (bx.max() - bx.min() + 1) if len(bx) else 0
        est["grande" if larg >= 66 else "pequeno"].append((a, larg))
    return ref, est


def fr(a, ref):
    red = (a[..., 0] - a[..., 1] > 40)
    branco = a.min(-1) > 200
    nuc = red | branco
    viz = cv2.dilate(nuc.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & ~nuc
    d = lum(a) - lum(ref)
    return int((viz & (d < -16)).sum()), int((viz & (d > 16)).sum()), d, viz


ra, ea = ler(sys.argv[2]); rb, eb = ler(sys.argv[3])
lin = ["estado\tquadros_ant\tquadros_exp\tlargura_tinta_ant\tlargura_tinta_exp\tant_franja_esc\tant_franja_cla\texp_franja_esc\texp_franja_cla\tdif_exp_mais_claro\tdif_exp_mais_escuro"]
tiles = []
for e in ("pequeno", "grande"):
    if not ea[e] or not eb[e]:
        lin.append(f"{e}\t{len(ea[e])}\t{len(eb[e])}\t-\t-\t-\t-\t-\t-\t-\t-"); continue
    A = np.median(np.stack([x[0] for x in ea[e]]), 0); B = np.median(np.stack([x[0] for x in eb[e]]), 0)
    fa = fr(A, ra); fb = fr(B, rb)
    dd = lum(B) - lum(A)
    lin.append("\t".join(map(str, [e, len(ea[e]), len(eb[e]), int(np.median([x[1] for x in ea[e]])), int(np.median([x[1] for x in eb[e]])),
                                   fa[0], fa[1], fb[0], fb[1], int((dd > 16).sum()), int((dd < -16).sum())])))
    for rot, im in (("PT anterior (22NOV_ap, s16)", A), ("PT experimental (E5, s20)", B)):
        tiles.append((f"{rot} · {e} · mediana", Image.fromarray(im.astype(np.uint8)).resize(((X1 - X0) * 6, (Y1 - Y0) * 6), Image.NEAREST)))
    m = np.clip(128 + dd * 3, 0, 255).astype(np.uint8)
    tiles.append((f"diferença exp − ant (cinza = igual; claro = exp mais claro) · {e}", Image.fromarray(m).convert("RGB").resize(((X1 - X0) * 6, (Y1 - Y0) * 6), Image.NEAREST)))
(saida / "COMPARACAO_VIDEO_USOU.tsv").write_text("\n".join(lin) + "\n")
print("\n".join(lin))
w, h = tiles[0][1].size
F = Image.new("RGB", (3 * (w + 10) + 10, 2 * (h + 24) + 10), (40, 40, 40)); d = ImageDraw.Draw(F)
for i, (t, im) in enumerate(tiles):
    x = 10 + (i % 3) * (w + 10); y = 10 + (i // 3) * (h + 24)
    d.text((x, y), t, fill=(255, 255, 255)); F.paste(im, (x, y + 14))
F.save(saida / "COMPARACAO_VIDEO_USOU_x6.png")
