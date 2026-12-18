#!/usr/bin/env python3
"""Retomada 16/11 — Extras do DISCO 2, candidata v5 (correção mínima sobre a v4; só os rótulos de 2 linhas mudam, todo o
resto da textura fica idêntico pixel a pixel).

Diagnóstico (medir_extras.py / medir_extras_linhas.py):
  * TROCA-ROUPA / QUEBRA-BLOCOS (v4): espaçamento −0,6 px E letras a 85,6 % → 76,8 % da largura natural; letras a 0,24 px
    umas das outras (os demais rótulos: 0,6–0,95; FLUXOGRAMA 0,36) e hastes 14 % mais finas que as dos outros rótulos;
  * as 2 linhas (TROCA-ROUPA/QUEBRA-BLOCOS e CENÁRIOS/EXTRAS) com passo de 7 px: 1 px entre as linhas (JP: 2 px).
Correção (mantém a largura escolhida, 44 px, corpo 7,25 e a fonte):
  * espaçamento −0,6 → TRK; letras estreitadas UMA A UMA preservando a espessura das hastes (escala horizontal c1 e
    engrossamento horizontal até a haste voltar à espessura natural) até a linha mais larga medir 44 px;
  * 2ª linha 1 px mais baixa (base 50 → 51) nos dois rótulos de 2 linhas: 2 px entre as linhas, como no JP; 2 px de folga
    até a borda do seletor (medido na captura R15b: interior até a linha 53 da textura).

  extras_d2_v5.py SAIDA [--trk -0.3]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import extras_d2 as e2  # noqa: E402

N = Path(__file__).resolve().parents[1]
K, CORPO, ALVO = 8, 7.25, 44.0


def glifo(ch, f):
    r = Image.new("L", (16 * K, 16 * K), 0)
    ImageDraw.Draw(r).text((4 * K, 12 * K), ch, font=f, anchor="ls", fill=255)
    return np.array(r) > 127


def haste(f):
    """espessura natural da haste (px a K×): haste do I"""
    b = glifo("I", f); return int(b.any(0).sum())


def linha_cond(texto, trk, c, f, s):
    """linha a K×: letras na posição do avanço da fonte (+ trk) × c; cada letra estreitada para c × a largura da tinta,
    com a haste mantida em s px (K×)"""
    xs, x = [], 4.0 * K
    for ch in texto:
        xs.append(x); x += f.getlength(ch) + trk * K
    W = int(x * c + 16 * K)
    out = np.zeros((16 * K, W), np.uint8)
    for ch, x0 in zip(texto, xs):
        if ch == " ":
            continue
        b = glifo(ch, f)
        cols = np.where(b.any(0))[0]
        if len(cols) == 0:
            continue
        g = b[:, cols.min():cols.max() + 1]
        w = g.shape[1]; alvo = c * w
        if w > s * 1.5:                                  # letra com haste: estreita e devolve a espessura
            c1 = max(0.3, (alvo - s) / (w - s))
            gg = cv2.resize(g.astype(np.uint8) * 255, (max(1, int(round(w * c1))), g.shape[0]), interpolation=cv2.INTER_AREA) > 127
            n = int(round((s - c1 * s) / 2))
            if n > 0:
                gg = cv2.dilate(gg.astype(np.uint8), np.ones((1, 2 * n + 1), np.uint8)) > 0
        else:                                            # traço/ponto: só escala
            gg = cv2.resize(g.astype(np.uint8) * 255, (max(1, int(round(alvo))), g.shape[0]), interpolation=cv2.INTER_AREA) > 127
        xi = int(round((x0 - 4 * K) * c + 4 * K + cols.min() * c - 4 * K * 0))
        xi = int(round(4 * K + (x0 + cols.min() - 4 * K) * c))
        out[:, xi:xi + gg.shape[1]] |= gg.astype(np.uint8) * 255
    im = Image.fromarray(out)
    b = im.getbbox()
    return im.crop((b[0], 0, b[2], 16 * K))


def dmin(img):
    r = np.array(img) > 127
    n, lab = cv2.connectedComponents(r.astype(np.uint8), connectivity=8)
    d = 99.0
    for q in range(1, n):
        dq = cv2.distanceTransform((lab != q).astype(np.uint8), cv2.DIST_L2, 3); o = (lab > 0) & (lab != q)
        if o.any(): d = min(d, float(dq[o].min()) / K)
    return d


def compor(base_png, saida, rotulos, trk, log):
    a = np.array(Image.open(base_png).convert("RGBA"))
    pal = np.unique(a.reshape(-1, 4), axis=0)
    rgb = a[..., :3].astype(int)
    lab = (a[..., 3] > 200) & (rgb[..., 0] - rgb[..., 2] > 60) & (rgb[..., 1] < 120) & (np.arange(a.shape[0])[:, None] >= 35)
    cor = np.median(a[lab][:, :3], 0).round().astype(int)
    f = ImageFont.truetype(e2.FONTE, int(CORPO * K)); s = haste(f)
    for i, linhas, cx, cond in rotulos:
        x0, x1 = int(cx - 30), int(cx + 31)
        a[35:, max(0, x0):x1] = 0                               # limpa só o rótulo deste bloco
        if cond:
            c = 1.0
            for _ in range(40):                                 # c até a linha mais larga = ALVO
                w = max(linha_cond(t, trk, c, f, s).width for t in linhas) / K
                c *= ALVO / w
            rs = [linha_cond(t, trk, c, f, s) for t in linhas]
            log.append(f"{' / '.join(linhas)}: espaçamento {trk:+.2f} px, letras a {c:.3f} com haste mantida ({s / K:.2f} px); "
                       f"largura {max(r.width for r in rs) / K:.1f} px; distância mínima entre letras {min(dmin(r) for r in rs):.2f} px")
        else:
            rs = [e2.linha(t) for t in linhas]
            log.append(f"{' / '.join(linhas)}: sem compressão (como na v4); só a 2ª linha 1 px mais baixa")
        tinta = Image.new("L", (a.shape[1] * K, a.shape[0] * K), 0)
        for j, r in enumerate(rs):
            base = (43, 51)[j]                                   # v4: 43 / 50
            tinta.paste(r, (int(round(cx * K - r.width / 2)), (base - 12) * K), r)
        al = (np.array(tinta.resize((a.shape[1], a.shape[0]), Image.BOX)) / 255.0) ** 0.8
        m = al > 0
        a[m, :3] = cor; a[m, 3] = (al[m] * 255).astype(np.uint8)
    a[a[..., 3] == 0] = 0
    # paleta: a da v4 (cada pixel novo → cor mais próxima, pré-multiplicada)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    reg = a[35:].reshape(-1, 4).astype(float)
    a[35:] = pal[((pre(reg)[:, None] - pre(pal.astype(float))[None]) ** 2).sum(2).argmin(1)].reshape(a[35:].shape).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(saida)
    return a


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("saida"); ap.add_argument("--trk", type=float, default=-0.3)
    a = ap.parse_args()
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    for nome, rot in (("d2_et_icon", [(0, ("TROCA-ROUPA", "QUEBRA-BLOCOS"), e2.BLOCOS[0], True)]),
                      ("d2_et_icon2", [(0, ("TROCA-ROUPA", "QUEBRA-BLOCOS"), e2.BLOCOS[0], True),
                                       (6, ("CENÁRIOS", "EXTRAS"), e2.BLOCOS[6], False)])):
        log = []
        base = N / f"recursos/{nome}_v4.png"
        novo = compor(base, sai / f"{nome}_v5.png", rot, a.trk, log)
        v4 = np.array(Image.open(base).convert("RGBA"))
        d = np.abs(novo.astype(int) - v4.astype(int)).max(-1) > 0
        ys, xs = np.where(d)
        print(f"{nome}_v5.png: pixels mudados {d.sum()} (x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()}); cores {len(np.unique(novo.reshape(-1, 4), axis=0))}")
        for l in log: print("   ", l)


if __name__ == "__main__":
    main()
