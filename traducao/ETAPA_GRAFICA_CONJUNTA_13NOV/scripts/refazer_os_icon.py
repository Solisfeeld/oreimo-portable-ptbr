#!/usr/bin/env python3
"""Etapa gráfica (lote 6): os_icon.gim — rótulos "ESCOLHA" e "USAR?" em letras de pixel, como o JP. Cópia isolada.

  build/venv/bin/python refazer_os_icon.py DISCO SAIDA.png

Medido no JP (os dois discos): os rótulos "SELECT" e "SET?" são letras de PIXEL — 6 linhas de altura, traço de 1 px,
3 px de largura e 1 px entre letras — brancas sobre uma plaquinha colorida (verde/laranja, cores trocadas entre os
discos). No PT anterior, uma fonte vetorial condensada e suavizada foi espremida no mesmo espaço: as letras fundem-se
numa massa clara (o "retângulo").
Este script:
  * parte do PT atual do disco (ícones e o "USOU!!" — 4ª edição do Mike, 25/10, aprovada — ficam intactos);
  * nas 4 plaquinhas (2× SELECT, 2× SET?) volta aos pixels do JP do PRÓPRIO disco e apaga as letras JP com a cor da
    plaquinha linha a linha;
  * escreve "ESCOLHA" / "USAR?" com glifos de pixel 3×6 no desenho das letras JP (S, E, C, L e ? copiam o traçado do
    JP; O, H, A, U, R seguem o mesmo traço), brancos, centralizados no centro do texto JP, na mesma linha de topo;
  * se o texto PT for mais largo, a plaquinha cresce 1 px de cada lado repetindo a coluna da borda.
"""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
G6 = {                                    # 6 linhas: altura das letras de "SELECT" no JP
    "E": ["###", "#..", "###", "#..", "#..", "###"],
    "S": [".##", "#..", ".#.", "..#", "..#", "##."],
    "C": [".##", "#..", "#..", "#..", "#..", ".##"],
    "O": [".#.", "#.#", "#.#", "#.#", "#.#", ".#."],
    "L": ["#..", "#..", "#..", "#..", "#..", "###"],
    "H": ["#.#", "#.#", "###", "#.#", "#.#", "#.#"],
    "A": [".#.", "#.#", "#.#", "###", "#.#", "#.#"],
}
G7 = {                                    # 7 linhas: altura das letras de "SET?" no JP
    "U": ["#.#", "#.#", "#.#", "#.#", "#.#", "#.#", "###"],
    "S": [".##", "#..", "#..", ".#.", "..#", "..#", "##."],
    "A": [".#.", "#.#", "#.#", "#.#", "###", "#.#", "#.#"],
    "R": ["##.", "#.#", "#.#", "##.", "#.#", "#.#", "#.#"],
    "?": ["##.", "..#", "..#", ".#.", ".#.", "...", ".#."],
}
G7E = {                                   # v2 do ESCOLHA: 7 linhas e O/H/A com 4 px (legibilidade no tamanho real)
    "E": ["###", "#..", "#..", "###", "#..", "#..", "###"],
    "S": [".##", "#..", "#..", ".#.", "..#", "..#", "##."],
    "C": [".##", "#..", "#..", "#..", "#..", "#..", ".##"],
    "O": [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "L": ["#..", "#..", "#..", "#..", "#..", "#..", "###"],
    "H": ["#..#", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
    "A": [".##.", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
}
ESCOLHA_V2 = False
V3 = False        # retomada 15/11: sombra na cor da sombra real do JP de cada disco + cantos da plaquinha suavizados como no JP
# (linhas das letras JP, linhas da plaquinha) — iguais nos dois discos (medido)
ZONAS = (((31, 37), (30, 38), "ESCOLHA"), ((71, 77), (70, 78), "ESCOLHA"), ((110, 117), (109, 118), "USAR?"), ((150, 157), (149, 158), "USAR?"))


def mascara(texto, G):
    cols = []
    h = len(next(iter(G.values())))
    for k, c in enumerate(texto):
        g = np.array([[ch == "#" for ch in row] for row in G[c]])
        if k:
            cols.append(np.zeros((h, 1), bool))
        cols.append(g)
    return np.concatenate(cols, 1)


def letras(a, y0, y1):
    """pixels de letra (claros e opacos) do rótulo nas linhas y0..y1, x 2..38"""
    z = a[y0:y1, :40].astype(int)
    m = (z[..., :3].min(2) > 150) & (z[..., 3] > 120)
    m[:, :2] = False
    return m


def main(disco, saida):
    J = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{disco}/jp/*__os_icon.gim.png"))[0]).convert("RGBA"))
    P = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d{disco}/pt/*__os_icon.gim.png"))[0]).convert("RGBA"))
    out = P.copy()
    rel = []
    for (t0, t1), (b0, b1), texto in ZONAS:
        mj = letras(J, t0, t1)
        ys, xs = np.where(mj)
        cx = (xs.min() + xs.max()) / 2
        # cor do contorno = cor da plaquinha JP em cada linha; sombra = escura e semitransparente (medidas no JP)
        cor_lin = {}
        for y in range(t0 - 1, t1 + 1):
            linha = J[y, :40].astype(int)
            fundo = (linha[:, 3] > 250) & (linha[:, :3].min(1) <= 150) & (linha[:, :3].max(1) > 120)
            if fundo.sum() >= 3:
                cor_lin[y] = np.median(linha[fundo], 0)
        ks = sorted(cor_lin)
        cor_de = lambda y: cor_lin[min(ks, key=lambda k: abs(k - y))]
        som = J[t1 + 1, :40].astype(int)
        som = som[som[:, 3] > 0]
        cor_sombra = np.median(som, 0) if len(som) else np.array([0, 0, 0, 57])
        if V3:
            # a sombra do JP é a ÚLTIMA linha não vazia da plaquinha (Disco 1: linha escura abaixo da borda suave;
            # Disco 2: a própria borda suave) — a v2 lia a linha t1+1, que no Disco 1 é a borda verde, não a sombra
            ult = max(y for y in range(b0, b1 + 3) if (J[y, 2:38, 3] > 0).sum() >= 6)
            som = J[ult, 2:38].astype(int)
            som = som[som[:, 3] > 0]
            cor_sombra = np.median(som, 0)
        G = (G7E if ESCOLHA_V2 else G6) if texto == "ESCOLHA" else G7
        m = mascara(texto, G)
        h, w = m.shape
        x0 = int(round(cx - (w - 1) / 2))
        let = np.zeros((40, 40), bool)
        let[t0 - t0:h, x0:x0 + w] = m                     # sistema local: linha 0 = t0 (com folga de 2 linhas em cima)
        let = np.roll(let, 2, 0)                          # linha 2 = t0
        cont = let.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                cont |= np.roll(np.roll(let, dy, 0), dx, 1)
        somb = np.roll(np.roll(cont, 1, 0), 1, 1) & ~cont
        canto = np.zeros_like(cont)
        if V3:
            # cantos convexos externos da plaquinha (sem letra encostada): no JP são semitransparentes
            viz4 = np.roll(let, 1, 0) | np.roll(let, -1, 0) | np.roll(let, 1, 1) | np.roll(let, -1, 1)
            fora_h = ~np.roll(cont, 1, 1) | ~np.roll(cont, -1, 1)
            fora_v = ~np.roll(cont, 1, 0) | ~np.roll(cont, -1, 0)
            canto = cont & ~let & ~viz4 & fora_h & fora_v
            ys_, xs_ = np.where(cont)
            extremos = np.zeros_like(cont)
            for yy_ in (ys_.min(), ys_.max()):
                for xx_ in (xs_.min(), xs_.max()):
                    extremos[yy_, xx_] = True
            canto &= extremos
        # limpa a área antiga (linhas das letras até a sombra) e redesenha; a linha de cima da plaquinha encosta no
        # círculo do ícone e é mantida (o contorno novo é composto por cima dela)
        out[t0:t0 + h + 2, :40] = 0
        for yy in range(40):
            y = t0 - 2 + yy
            if y < t0 - 1 or y > t0 + h + 1:
                continue
            for xx in range(40):
                if let[yy, xx]:
                    out[y, xx] = (255, 255, 255, 255)
                elif cont[yy, xx]:
                    out[y, xx] = np.round(cor_de(y)).astype(np.uint8)
                    if canto[yy, xx]:
                        out[y, xx, 3] = 110
                elif somb[yy, xx] and out[y, xx, 3] == 0:
                    out[y, xx] = np.round(cor_sombra).astype(np.uint8)
        rel.append(f"{texto}: x {x0}–{x0 + w - 1} ({w} px), linhas {t0}–{t0 + h - 1}; texto JP x {xs.min()}–{xs.max()}, linhas {t0}–{t1 - 1}")
    pal = np.unique(J.reshape(-1, 4), axis=0)
    print(Path(saida).name, "| cores:", len(np.unique(out.reshape(-1, 4), axis=0)), "| USOU!! (y ≥ 160) idêntico ao PT atual:",
          bool((out[160:] == P[160:]).all()))
    for r in rel:
        print("  ", r)
    Image.fromarray(out, "RGBA").save(saida)


if __name__ == "__main__":
    if "--v3" in sys.argv:
        V3 = ESCOLHA_V2 = True
        sys.argv.remove("--v3")
    if "--escolha-v2" in sys.argv:
        ESCOLHA_V2 = True
        sys.argv.remove("--escolha-v2")
    main(sys.argv[1], sys.argv[2])
