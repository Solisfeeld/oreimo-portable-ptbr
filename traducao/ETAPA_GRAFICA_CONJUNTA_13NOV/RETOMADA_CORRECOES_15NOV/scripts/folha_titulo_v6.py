#!/usr/bin/env python3
"""Retomada 17/11 — menu principal v6: PROVA VISUAL da inclinação com as linhas do Mike (Z1_titulo_v6_linhas_D{d}).
Por opção (estado selecionado, 6×):
  A  legenda inglesa (kana esmaecido) + linha VERMELHA do Mike na posição em que ele a desenhou + linha de base AZUL medida
     nos pés das letras inglesas (sem descendentes);
  B  PT v5 + linha de base VERDE medida no PT + vermelha tracejada = ângulo do Mike passando pelo meio da base PT;
  C  PT v6 (idem);
  D  as retas sobrepostas a partir de um mesmo centro (só ÂNGULO): vermelho Mike, azul EN, laranja v5, verde v6.
Abaixo de cada linha: diferença angular (graus), posição (deslocamento vertical do meio da base PT em relação ao meio da base
EN, só informativo — a linha é guia de inclinação, não de posição) e rasterização (parâmetro de rotação × base medida)."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
N = Path(__file__).resolve().parent.parent; E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
import angulo_legendas as al  # noqa: E402
import titulo_v6 as t6  # noqa: E402
F = al.F; L = al.LINHAS; C = al.COLS
Z = 6
PAINEIS = [(0, 290), (290, 588), (588, 886), (886, 1184), (1184, 1482), (1482, 1743)]   # linhas_mike_17nov.png
ANG_PARAM = {"v5": t6.ANG_V5, "v6": t6.ANG_V6}


def reta(xs, ys):
    """reta robusta pelos pés (rejeita o que fica abaixo: descendentes) → (inclinação dy/dx, intercepto) em px da célula"""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float); m = np.ones(len(xs), bool)
    for _ in range(8):
        p = np.polyfit(xs[m], ys[m], 1); r = ys - np.polyval(p, xs)
        s = max(0.6, 1.4826 * np.median(np.abs(r[m])))
        m = (r < 1.5 * s) & (np.abs(r) < 3 * s)
    return p, xs[m].min(), xs[m].max()


def base(v):
    xs, ys = t6.pes(v); return reta(xs, ys)


def linhas_mike():
    a = np.array(Image.open(N / "_intermediarias/titulo_v6/linhas_mike_17nov.png").convert("RGB")).astype(int)
    red = (a[..., 0] > 150) & (a[..., 1] < 80) & (a[..., 2] < 80)
    out = []
    rng = np.random.default_rng(0)
    for i, (y0, y1) in enumerate(PAINEIS):
        yy, xx = np.nonzero(red[y0:y1]); yy = yy + y0
        best = None
        for _ in range(3000):
            p, q = rng.choice(len(xx), 2, replace=False)
            if xx[p] == xx[q]: continue
            m = (yy[q] - yy[p]) / (xx[q] - xx[p]); b = yy[p] - m * xx[p]
            n = (np.abs(yy - (m * xx + b)) < 1.5).sum()
            if best is None or n > best[0]: best = (n, m, b)
        sel = np.abs(yy - (best[1] * xx + best[2])) < 1.5
        m, b = np.polyfit(xx[sel], yy[sel], 1)
        # imagem do Mike = coluna JP da folha de prévia (5×, painéis a cada 298 px, 3 px cortados em cima)
        topo = 298 * i - 3
        out.append((m, (b - topo) / Z * (Z / 5)))      # em px da célula: y = m·x + b'
    return out


def desenha(img, p, cor, x0=0, x1=None, tracejado=False, largura=2):
    d = ImageDraw.Draw(img); x1 = img.width / Z if x1 is None else x1
    pts = [(x * Z, (p[0] * x + p[1]) * Z) for x in np.linspace(x0, x1, 60)]
    for k in range(len(pts) - 1):
        if tracejado and k % 2: continue
        d.line((pts[k], pts[k + 1]), fill=cor, width=largura)


def sobre(c, esmaecer=None):
    c = c.astype(float).copy()
    if esmaecer is not None: c[esmaecer, :3] *= 0.35
    im = Image.fromarray(c.round().clip(0, 255).astype(np.uint8), "RGBA")
    b = Image.new("RGBA", im.size, (70, 70, 70, 255)); b.alpha_composite(im)
    return b.convert("RGB").resize((im.width * Z, im.height * Z), Image.NEAREST)


def ang(p):
    return float(-np.degrees(np.arctan(p[0])))


MK = linhas_mike()
for d in (1, 2):
    jp = np.array(Image.open(E / f"_trabalho/png/d{d}/jp/{F}").convert("RGBA"))
    V = {"v5": np.array(Image.open(N / f"recursos/d{d}_sg_title_select_v5.png").convert("RGBA")),
         "v6": np.array(Image.open(N / f"recursos/d{d}_sg_title_select_v6.png").convert("RGBA"))}
    cel = []
    for li, (en, rect, modo) in enumerate(al.LEG):
        c = jp[L[li][0]:L[li][1], C[1][0]:C[1][1]]
        m = al.mascara(jp, li, 1, rect, modo)
        pe, xa, xb = base(m)
        kana = (c[..., 3] > 0) & (c[..., :3].mean(-1) > 60) & ~(cv2.dilate((m > 0.05).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
        im = sobre(c, kana)
        mm = (np.tan(-np.radians(t6.MIKE[li])), MK[li][1] + 0 * MK[li][0])
        desenha(im, (MK[li][0], MK[li][1]), (255, 30, 30), largura=2)
        desenha(im, pe, (60, 140, 255), xa, xb, largura=3)
        cel.append((f"D{d} {en}: vermelho = linha do Mike {t6.MIKE[li]:+.2f}° · azul = base EN medida {ang(pe):+.2f}°", im))
        res = {}
        for nome, tx in V.items():
            cc = tx[L[li][0]:L[li][1], C[1][0]:C[1][1]]
            mp = al.mascara(tx, li, 1)
            pp, xa2, xb2 = base(mp)
            im = sobre(cc)
            xm = (xa2 + xb2) / 2; ym = pp[0] * xm + pp[1]
            sm = np.tan(-np.radians(t6.MIKE[li]))
            desenha(im, (sm, ym - sm * xm), (255, 30, 30), tracejado=True)
            desenha(im, pp, (60, 230, 60), xa2, xb2, largura=3)
            res[nome] = (pp, xm, ym)
            dpos = ym - (pe[0] * xm + pe[1])
            cel.append((f"PT {nome} “{al.PT[li]}”: base {ang(pp):+.2f}° (Mike {t6.MIKE[li]:+.2f}; Δ {ang(pp) - t6.MIKE[li]:+.2f}°) · "
                        f"parâmetro {ANG_PARAM[nome][li]:+.2f}° (rasterização {ang(pp) - ANG_PARAM[nome][li]:+.2f}°)", im))
        # sobreposição: só ângulo, mesmo centro
        W, H = c.shape[1] * Z, c.shape[0] * Z
        im = Image.new("RGB", (W, H), "white"); dd = ImageDraw.Draw(im)
        for k_, (rot, a_, cor) in enumerate((("Mike", t6.MIKE[li], (230, 0, 0)), ("EN", ang(pe), (40, 110, 255)),
                                             ("v5", ang(res["v5"][0]), (255, 150, 0)), ("v6", ang(res["v6"][0]), (0, 170, 0)))):
            s_ = np.tan(-np.radians(a_)); dy = s_ * W / 2
            dd.line((0, H / 2 - dy, W, H / 2 + dy), fill=cor, width=3 if rot in ("Mike", "v6") else 2)
            dd.text((8, 8 + 18 * k_), f"{rot} {a_:+.2f}°", fill=cor)
        cel.append(("sobreposição (mesmo centro): vermelho Mike · azul EN · laranja v5 · verde v6", im))
    Wc = max(i.width for _, i in cel); Hc = max(i.height for _, i in cel)
    cel = [(r, (lambda b: (b.paste(i, (0, 0)), b)[1])(Image.new("RGB", (Wc, Hc), "white"))) for r, i in cel]
    folha(f"Z1_titulo_v6_linhas_D{d}.png", f"Disco {d} — inclinação: linhas do Mike × legenda inglesa × PT v5 × PT v6 (estado selecionado, 6×)",
          ["Base = reta pelos pés das letras (sem descendentes j/g/p/ç; acentos não entram). A linha vermelha é guia de ÂNGULO:",
           "nas colunas PT ela passa pelo meio da base PT só para comparar o paralelismo (a palavra não foi movida até ela)."],
          cel, Wc, Hc, ncol=4)
print("ok")
