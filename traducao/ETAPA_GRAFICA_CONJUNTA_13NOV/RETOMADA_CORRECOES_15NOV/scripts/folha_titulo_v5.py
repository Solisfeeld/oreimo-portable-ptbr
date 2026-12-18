#!/usr/bin/env python3
"""Retomada 17/11 — menu principal v5: Y3 (por opção: legenda inglesa × PT atual × v5, ângulos medidos, 6×, D1 e D2),
Y4_espacamento.tsv (vão óptico de cada par: anterior → v5) e Y5_posicoes.txt (posição na tela por estado)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
N = Path(__file__).resolve().parent.parent; E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
import angulo_legendas as al  # noqa: E402
import titulo_v4 as t4  # noqa: E402
F = al.F; L = al.LINHAS; C = al.COLS
DX = {0: 0, 1: -6, 2: -4, 3: 0}
CANTO = {0: (344, 144), 1: (239, 130), 2: (359, 178), 3: (140, 194), 4: (245, 197), 5: (133, 147)}


def sobre(a, cor=(60, 60, 60)):
    im = Image.fromarray(a, "RGBA"); b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


def guia(im, ang, z):
    """reta vermelha com o ângulo dado (+ = sobe p/ direita) passando pelo centro — referência visual"""
    d = ImageDraw.Draw(im); w, h = im.size; cx, cy = w / 2, h / 2
    dy = np.tan(np.radians(ang)) * w / 2
    d.line((0, cy + dy, w, cy - dy), fill=(230, 0, 0), width=2); return im


cel = []
for d in (1, 2):
    jp = np.array(Image.open(E / f"_trabalho/png/d{d}/jp/{F}").convert("RGBA"))
    ant = np.array(Image.open(E / f"_trabalho/png/d{d}/pt/{F}").convert("RGBA"))
    v5 = np.array(Image.open(N / f"recursos/d{d}_sg_title_select_v5.png").convert("RGBA"))
    for li, (en, rect, modo) in enumerate(al.LEG):
        z = 6
        m = al.mascara(jp, li, 1, rect, modo); aen = al.medir(m)["final"]
        c = jp[L[li][0]:L[li][1], C[1][0]:C[1][1]].copy()
        k = m > 0.05; c[~k] = (0, 0, 0, 255)                         # só a legenda (o kana apagado)
        ys, xs = np.nonzero(k)
        cc = c[max(0, ys.min() - 4):ys.max() + 5, max(0, xs.min() - 4):xs.max() + 5]
        im = guia(sobre(cc).resize((cc.shape[1] * z, cc.shape[0] * z), Image.NEAREST), aen, z)
        cel.append((f"D{d} {en} (legenda EN) — medido {aen:+.1f}°", im))
        for rot, tx in (("PT atual", ant), ("PT corrigido v5", v5)):
            a = al.medir(al.mascara(tx, li, 1))["final"]
            cc = tx[L[li][0]:L[li][1], C[1][0]:C[1][1]]
            im = guia(sobre(cc).resize((cc.shape[1] * z, cc.shape[0] * z), Image.NEAREST), aen, z)
            cel.append((f"D{d} {rot} “{al.PT[li]}” — medido {a:+.1f}° (linha = EN)", im))
W = max(i.width for _, i in cel); H = max(i.height for _, i in cel)
cel = [(r, (lambda b: (b.paste(i, (0, 0)), b)[1])(Image.new("RGB", (W, H), "white"))) for r, i in cel]
folha("Y3_titulo_v5_angulos.png", "Legenda inglesa × PT atual × PT corrigido (v5), estado selecionado, 6× — Discos 1 e 2",
      ["Ângulo medido = média da reta dos pés das letras e do perfil (+ = sobe para a direita); a linha vermelha tem o ângulo do",
       "inglês em todas as colunas. v5: espaçamento óptico par a par (¼ px, antes da rotação) e rotação calibrada no inglês."],
      cel, W, H, ncol=3)

# espaçamento par a par (antes da rotação; igual em D1/D2)
f = t4._fonte(); lin = ["opção\tpar\tajuste_px\tvão_óptico_anterior\tvão_óptico_v5\tcontato_anterior\tcontato_v5\tcontato_altura_inteira_v5"]
for li, txt in enumerate(t4.TEXTOS):
    for _, rel in [t4.linha4(x, f) for x in txt.split("\n")]:
        for p in rel:
            lin.append(f"{al.PT[li]}\t{p['par']}\t{p['k']:+.2f}\t{p['G0']:.2f}\t{p['G']:.2f}\t{p['dmin0']:.2f}\t{p['dmin']:.2f}\t{p['tot']:.2f}")
(N / "comparacoes/Y4_espacamento.tsv").write_text("\n".join(lin) + "\n")

# posição na tela por estado
lin = ["posição na TELA do centro da palavra por estado (canto da célula medido no PPSSPP + posição na célula)"]
for d in (1, 2):
    for nm, p in (("PT anterior", E / f"_trabalho/png/d{d}/pt/{F}"), ("v5", N / f"recursos/d{d}_sg_title_select_v5.png")):
        a = np.array(Image.open(p).convert("RGBA")).astype(float)
        for li in range(6):
            pos = []
            for ci in range(4):
                c = a[L[li][0]:L[li][1], C[ci][0]:C[ci][1]]; alf = c[..., 3] / 255; lum = c[..., :3].mean(-1); sat = c[..., :3].max(-1) - c[..., :3].min(-1)
                ink = {0: (alf > .5) & (lum < 110), 1: (alf > .5) & (lum > 170) & (sat < 40), 2: (alf > .5) & (sat > 60),
                       3: (alf > .5) & (lum > 140) & (lum < 225) & (sat < 25)}[ci]
                if ink.sum() < 30: continue
                ys, xs = np.nonzero(ink)
                pos.append((ci, CANTO[li][0] + DX[ci] + (xs.min() + xs.max() + 1) / 2, CANTO[li][1] + (ys.min() + ys.max() + 1) / 2))
            dx = max(p_[1] for p_ in pos) - min(p_[1] for p_ in pos); dy = max(p_[2] for p_ in pos) - min(p_[2] for p_ in pos)
            lin.append(f"D{d} {nm:11s} {al.PT[li]:17s} estados {[p_[0] for p_ in pos]}  deslocamento máx entre estados ({dx:.1f}, {dy:.1f}) px")
(N / "comparacoes/Y5_posicoes.txt").write_text("\n".join(lin) + "\n")
print("\n".join(lin))
