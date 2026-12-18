#!/usr/bin/env python3
"""Retomada 17/11 — os_icon.gim v6: "ESCOLHA" e "USAR?" SEM diminuir nem comprimir (v5 REJEITADA pelo Mike: letras de 3 px,
menores e mais fracas que SELECT/SET?, "?" copiado e borrado, borda com cantos semitransparentes).
Anatomia medida no JP (os 2 discos):
  SELECT  6 linhas; S 3 px, E 4 px (haste mais fraca), L 3 px, E 4, C 4, T 3; 1 px entre letras; traço de 1 px.
  SET?    7 linhas; S, E, T e ? com 4 px; 1 px entre letras; "?" = barra no alto, gancho à direita, diagonal, vão, ponto.
v6: glifos de pixel desenhados À MÃO, BRANCO PURO, na largura de letra do original (ESCOLHA: E/C/O/H/A 4 px, S/L 3 px como
no SELECT; USAR?: todas 4 px como no SET?), mesma altura (6 / 7 linhas), mesmo traço de 1 px, 1 px entre letras — a palavra
fica mais LONGA que a inglesa em vez de encolher. "?" redesenhado no traçado do "?" do SET? (sem cópia de pixels).
Borda: 1 px OPACO na cor da plaquinha JP do disco em volta das letras (dilatação 3×3), cantos externos recortados (1 px,
como a plaquinha arredondada do JP, sem semitransparência); sombra = a do JP (deslocada 1,1). Centro = centro do texto JP.
Base = v4 (USOU!! do Mike intacto); fora das faixas dos rótulos nada muda.
  os_icon_v6.py DISCO SAIDA.png"""
import glob
import sys
from pathlib import Path
import numpy as np
from PIL import Image

N = Path(__file__).resolve().parent.parent; E = N.parent

G6 = {   # 6 linhas — estilo do SELECT
    "E": ["####", "#...", "###.", "#...", "#...", "####"],
    "S": [".##", "#..", ".#.", "..#", "..#", "##."],
    "C": [".###", "#...", "#...", "#...", "#...", ".###"],
    "O": [".##.", "#..#", "#..#", "#..#", "#..#", ".##."],
    "L": ["#..", "#..", "#..", "#..", "#..", "###"],
    "H": ["#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "A": [".##.", "#..#", "#..#", "####", "#..#", "#..#"],
}
G7 = {   # 7 linhas — estilo do SET? (letras de 4 px)
    "U": ["#..#", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "S": [".##.", "#...", "#...", ".##.", "...#", "#..#", ".##."],
    "A": [".##.", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "R": ["###.", "#..#", "#..#", "###.", "#.#.", "#..#", "#..#"],
    "?": ["###.", "#..#", "...#", "..#.", ".#..", "....", ".#.."],   # = traçado do "?" do SET? (x25–28 no JP)
}
ZONAS = (((31, 37), "ESCOLHA", G6), ((71, 77), "ESCOLHA", G6), ((110, 117), "USAR?", G7), ((150, 157), "USAR?", G7))


def mascara(texto, G):
    cols = []
    h = len(next(iter(G.values())))
    for k, c in enumerate(texto):
        if k: cols.append(np.zeros((h, 1), bool))
        cols.append(np.array([[ch == "#" for ch in row] for row in G[c]]))
    return np.concatenate(cols, 1)


def letras_jp(J, t0, t1):
    z = J[t0:t1, :40].astype(int)
    m = (z[..., :3].min(2) > 150) & (z[..., 3] > 120); m[:, :2] = False
    return m


def cor_plaquinha(J, t0, t1):
    z = J[t0 - 1:t1 + 1, :40].reshape(-1, 4).astype(int)
    f = (z[:, 3] > 250) & (z[:, :3].min(1) <= 150) & (z[:, :3].max(1) > 120)
    cores, n = np.unique(z[f], axis=0, return_counts=True)
    return cores[n.argmax()]                                  # a cor sólida mais frequente da plaquinha


def cor_sombra(J, t0, t1):
    ult = max(y for y in range(t1, t1 + 3) if (J[y, 2:38, 3] > 0).sum() >= 6)
    s = J[ult, 2:38].astype(int); s = s[(s[:, 3] > 0) & (s[:, 3] < 200)]
    return np.median(s, 0).round().astype(np.uint8)


def desenhar(out, t0, m, x0, cor, som):
    h, w = m.shape
    H, W = out.shape[:2]
    let = np.zeros((H, 40), bool); let[t0:t0 + h, x0:x0 + w] = m
    cont = let.copy()
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            cont |= np.roll(np.roll(let, dy, 0), dx, 1)
    ys, xs = np.where(cont)
    for yy in (ys.min(), ys.max()):                           # cantos externos recortados (plaquinha arredondada)
        for xx in (xs.min(), xs.max()):
            if not let[yy, xx]: cont[yy, xx] = False
    somb = np.roll(np.roll(cont, 1, 0), 1, 1) & ~cont
    out[t0:t0 + h + 2, :40] = 0                               # limpa letras, borda de baixo e sombra antigas
    sub = out[:, :40]
    sub[somb & (np.arange(H)[:, None] >= t0)] = som
    sub[cont] = cor
    sub[let] = (255, 255, 255, 255)
    return let, cont, somb


def main(d, saida):
    J = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{d}/jp/*__os_icon.gim.png"))[0]).convert("RGBA"))
    base = np.array(Image.open(N / f"recursos/d{d}_os_icon_v4.png").convert("RGBA"))
    out = base.copy()
    for (t0, t1), texto, G in ZONAS:
        out[t0 - 1:t1 + 3, :40] = J[t0 - 1:t1 + 3, :40]        # volta ao JP do disco nas linhas do rótulo
        mj = letras_jp(J, t0, t1); ys, xs = np.where(mj)
        cx = (xs.min() + xs.max()) / 2
        m = mascara(texto, G)
        x0 = int(round(cx - (m.shape[1] - 1) / 2))
        let, cont, somb = desenhar(out, t0, m, x0, cor_plaquinha(J, t0, t1), cor_sombra(J, t0, t1))
        print(f"  {texto} linhas {t0}–{t0 + m.shape[0] - 1}: letras x {x0}–{x0 + m.shape[1] - 1} ({m.shape[1]} px × {m.shape[0]}); "
              f"JP x {xs.min()}–{xs.max()} ({xs.max() - xs.min() + 1} px × {ys.max() - ys.min() + 1}); plaquinha x {np.where(cont)[1].min()}–{np.where(cont)[1].max()}")
    print(f"{Path(saida).name}: cores {len(np.unique(out.reshape(-1, 4), axis=0))}; USOU!! (y≥160) = v4: {bool((out[160:] == base[160:]).all())}; "
          f"fora das faixas = v4: {bool(all((out[a:b] == base[a:b]).all() for a, b in ((0, 30), (40, 70), (80, 109), (121, 149))))}")
    Image.fromarray(out, "RGBA").save(saida)


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])
