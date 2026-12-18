#!/usr/bin/env python3
"""Folhas do contorno de Autossalvar / Pular / Auto: JP | melhor PT anterior | PT atual | nova PT, com medidas por lado.

    build/venv/bin/python ferramentas/folha_avisos.py <pasta_saida> <melhor_anterior.png> <pt_atual.png>

Gera: avisos_quatro_versoes.png (6×), avisos_contorno_pixels.png (16×: cima, baixo, esquerda, direita), avisos_cor_por_linha.png (degradê)
e avisos_medidas.txt.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CELULAS = ((0, 18), (18, 36), (36, 56))
BG = (72, 92, 120, 255)
FONTE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def sobre_fundo(a, caixa=None):
    M = 12                                    # margem: a janela da borda esquerda passa de x = 0
    b = Image.new("RGBA", (a.shape[1] + 2 * M, a.shape[0] + 2 * M), BG)
    b.alpha_composite(Image.fromarray(a, "RGBA"), (M, M))
    b = b.convert("RGB")
    return b.crop(tuple(v + M for v in caixa))


def linha_rel(H):
    rel = np.zeros(H, int)
    for ya, yb in CELULAS:
        rel[ya:yb] = np.arange(yb - ya)
    return rel


def letra(a):
    return (a[..., 1] > 110) & (a[..., 3] > 200)


def medir(a):
    """Por lado: px sólidos (alfa ≥ 225), alcance total, vermelho médio e alfa médio a partir da borda das letras."""
    a = a.astype(float)
    H, W = a.shape[:2]
    rel, L, res = linha_rel(H), letra(a), {}
    for nome, dx, dy in (("cima", 0, -1), ("baixo", 0, 1), ("esquerda", -1, 0), ("direita", 1, 0)):
        solidos, totais, cores = [], [], []
        for y, x in zip(*np.where(L)):
            nx, ny = x + dx, y + dy
            if not (0 <= ny < H and 0 <= nx < W) or L[ny, nx]:
                continue
            s = t = 0
            c = []
            while 0 <= ny < H and 0 <= nx < W and rel[ny] == rel[y] + dy * (t + 1) and a[ny, nx, 3] > 0 and not L[ny, nx]:
                t += 1
                s += a[ny, nx, 3] >= 225
                c.append(a[ny, nx])
                nx, ny = nx + dx, ny + dy
            if 0 <= ny < H and 0 <= nx < W and L[ny, nx]:
                continue                                               # fechou noutra letra: é miolo, não borda externa
            solidos.append(s)
            totais.append(t)
            cores += c
        c = np.array(cores) if cores else np.zeros((1, 4))
        res[nome] = (np.mean(solidos), np.mean(totais), (c[:, 0] * c[:, 3]).sum() / max(c[:, 3].sum(), 1), c[:, 3].mean())
    return res


def cor_por_linha(a):
    """Cor média da borda em cada linha da célula, pesada pelo alfa (só pixels fora das letras)."""
    H = a.shape[0]
    rel, L, s = linha_rel(H), letra(a), np.full((18, 3), np.nan)
    af = a.astype(float)
    for r in range(18):
        m = (rel[:, None] == r) & ~L & (af[..., 3] > 60)
        if m.any():
            p = af[m][:, 3:] / 255
            s[r] = (af[m][:, :3] * p).sum(0) / p.sum()
    return s


def caixa_linha(a, ya, yb):
    ys, xs = np.where(letra(a)[ya:yb])
    return xs.min(), ys.min() + ya, xs.max(), ys.max() + ya


def main():
    saida = Path(sys.argv[1])
    saida.mkdir(parents=True, exist_ok=True)
    versoes = [("JP original", ROOT / "build/imagens/jp/image_main__sg_systex.gim.png"),
               ("Melhor PT anterior (31/10, 15h)", Path(sys.argv[2])),
               ("PT atual (ISO 48eec897)", Path(sys.argv[3])),
               ("Nova PT", ROOT / "build/imagens/pt_ui/sg_systex.gim.png")]
    arr = [(n, np.array(Image.open(p).convert("RGBA"))) for n, p in versoes]

    k = 6
    o = Image.new("RGB", (4 * (84 * k + 10) + 10, 56 * k + 34), (25, 25, 25))
    d = ImageDraw.Draw(o)
    for i, (n, a) in enumerate(arr):
        x = 10 + i * (84 * k + 10)
        d.text((x, 6), n, fill=(255, 255, 120), font=FONTE)
        o.paste(sobre_fundo(a, (0, 0, 84, 56)).resize((84 * k, 56 * k), Image.NEAREST), (x, 28))
    o.save(saida / "avisos_quatro_versoes.png")

    k = 14
    regioes = [("Superior", lambda c: (c[0] - 2, c[1] - 4, c[0] + 22, c[1] + 4)), ("Inferior", lambda c: (c[0] - 2, c[3] - 3, c[0] + 22, c[3] + 5)),
               ("Esquerda", lambda c: (c[0] - 6, c[1] + 1, c[0] + 8, c[1] + 11)), ("Direita", lambda c: (c[2] - 7, c[1] + 1, c[2] + 7, c[1] + 11))]
    larg = 24 * k
    o = Image.new("RGB", (4 * (larg + 12) + 90, 2 * (8 * k + 12) + 2 * (10 * k + 12) + 30), (25, 25, 25))
    d = ImageDraw.Draw(o)
    for i, (n, _a) in enumerate(arr):
        d.text((90 + i * (larg + 12), 6), n, fill=(255, 255, 120), font=FONTE)
    y = 28
    for nome, caixa in regioes:
        d.text((8, y + 4), nome, fill=(255, 255, 255), font=FONTE)
        h = 0
        for i, (_n, a) in enumerate(arr):
            c = sobre_fundo(a, caixa(caixa_linha(a, 36, 56)))
            c = c.resize((c.width * k, c.height * k), Image.NEAREST)
            o.paste(c, (90 + i * (larg + 12), y))
            h = c.height
        y += h + 12
    o.save(saida / "avisos_contorno_pixels.png")

    k = 22
    o = Image.new("RGB", (4 * 210 + 70, 18 * k + 34), (25, 25, 25))
    d = ImageDraw.Draw(o)
    for r in range(18):
        d.text((8, 30 + r * k), f"linha {r:2d}", fill=(200, 200, 200), font=FONTE)
    for i, (n, a) in enumerate(arr):
        x = 70 + i * 210
        d.text((x, 6), n.split(" (")[0], fill=(255, 255, 120), font=FONTE)
        for r, c in enumerate(cor_por_linha(a)):
            if np.isnan(c[0]):
                d.text((x + 60, 30 + r * k), "sem borda", fill=(120, 120, 120), font=FONTE)
            else:
                d.rectangle((x, 28 + r * k, x + 190, 28 + (r + 1) * k - 1), fill=tuple(int(v) for v in c))
    o.save(saida / "avisos_cor_por_linha.png")

    linhas = ["Medidas do contorno por lado, a partir da borda das letras (sólido = alfa ≥ 225)", ""]
    for n, a in arr:
        linhas.append(n)
        for lado, (s, t, r, al) in medir(a).items():
            linhas.append(f"  {lado:9s} sólido {s:4.2f} px | alcance {t:4.2f} px | vermelho médio {r:5.1f} | alfa médio {al:5.1f}")
        cx = []
        for ya, yb in CELULAS:
            ys, xs = np.where(a[ya:yb, :, 3] > 0)
            lx0, ly0, lx1, ly1 = caixa_linha(a, ya, yb)
            cx.append(f"letras x {lx0}–{lx1} y {ly0}–{ly1}, tinta x {xs.min()}–{xs.max()} y {ys.min() + ya}–{ys.max() + ya}")
        linhas += ["  " + c for c in cx] + [""]
    (saida / "avisos_medidas.txt").write_text("\n".join(linhas), encoding="utf-8")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
