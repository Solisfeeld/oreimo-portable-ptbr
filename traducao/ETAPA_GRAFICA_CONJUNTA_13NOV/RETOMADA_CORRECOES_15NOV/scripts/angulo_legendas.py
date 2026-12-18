#!/usr/bin/env python3
"""Retomada 17/11 — ÂNGULO REAL das legendas inglesas do menu principal (sg_title_select), por 4 métodos independentes,
nos estados selecionado (col. 1, letras brancas) e normal (col. 0, letras pretas), Discos 1 e 2; e o mesmo nas palavras PT.
Convenção: graus, POSITIVO = sobe para a direita (= `rotacao` do gerador).
  base   reta robusta pelos PÉS das letras (por coluna; rejeita o que fica abaixo da reta: descendentes p/g)
  topo   reta robusta pelo ALTO das colunas (rejeita o que fica acima: ascendentes/maiúsculas) — conferência
  perfil ângulo que torna mais nítido o perfil de linhas (variância da derivada da projeção horizontal), passo 0,1°
  hastes ângulo que torna mais nítido o perfil de COLUNAS (hastes verticais) — igual à base ⇒ rotação (não itálico)
  final  média de base e perfil (hastes: só conferência — enviesadas para 0° a 1×)
  angulo_legendas.py [CANDIDATA_D1.png CANDIDATA_D2.png]"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

N = Path(__file__).resolve().parent.parent; E = N.parent
F = "image_title__image_title__sg_title_select.gim.gz.png"
LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
PT = ["Continuar", "Novo jogo", "Instalar", "Extras", "Opções", "Conexão de dados"]
# legenda: (nome, retângulo na célula (x0, y0, x1, y1), modo) — "comp" = componentes inteiros dentro do retângulo;
# "faixa" = recorte por linhas (no Initial start o traço do は desce até o I)
LEG = [("Continue", (12, 25, 68, 44), "comp"), ("Initial start", (16, 33, 82, 46), "faixa"), ("Install", (8, 40, 48, 66), "comp"),
       ("Omake", (26, 25, 70, 47), "comp"), ("Option", (17, 33, 57, 47), "comp"), ("Data Integration", (21, 32, 108, 46), "comp")]


def tinta(c, col):
    c = c.astype(float); al = c[..., 3] / 255; lum = c[..., :3].mean(-1)
    if col == 1:
        return np.clip((lum * al - 40) / 190, 0, 1)
    return np.clip((200 - lum) / 160, 0, 1) * (al > 0.5)


def mascara(tex, li, col, rect=None, modo="comp"):
    c = tex[LINHAS[li][0]:LINHAS[li][1], COLS[col][0]:COLS[col][1]]
    v = tinta(c, col)
    if rect is None:
        return v
    x0, y0, x1, y1 = rect
    if col == 0:      # mesma legenda no estado normal: a célula 0 está deslocada em relação à 1 (o motor desenha a 1 6 px à esquerda)
        x0, x1 = x0 + 0, x1 + 0
    if modo == "faixa":
        m = np.zeros_like(v); m[y0:y1, x0:x1] = v[y0:y1, x0:x1]; return m
    nb, lab, st, _ = cv2.connectedComponentsWithStats((v > 0.5).astype(np.uint8), 8)
    keep = np.zeros(v.shape, bool)
    for i in range(1, nb):
        x, y, w, h, a = st[i]
        if x >= x0 and y >= y0 and x + w <= x1 and y + h <= y1 and a >= 2:
            keep |= cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    return v * keep


def reta_robusta(xs, ys, rejeita):
    """rejeita='abaixo' (base: tira descendentes) ou 'acima' (topo: tira ascendentes); devolve graus (+ = sobe p/ direita)"""
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    m = np.ones(len(xs), bool)
    for _ in range(8):
        p = np.polyfit(xs[m], ys[m], 1); r = ys - np.polyval(p, xs)
        s = max(0.6, 1.4826 * np.median(np.abs(r[m])))
        m = (r < 1.5 * s) if rejeita == "abaixo" else (r > -1.5 * s)
        m &= np.abs(r) < 3 * s
    return float(-np.degrees(np.arctan(p[0])))


def colunas(v, K=4):
    big = cv2.resize(v.astype(np.float32), (v.shape[1] * K, v.shape[0] * K), interpolation=cv2.INTER_LINEAR) > 0.5
    xs, yb, yt = [], [], []
    for x in range(big.shape[1]):
        c = np.nonzero(big[:, x])[0]
        if len(c):
            xs.append(x / K); yb.append(c.max() / K); yt.append(c.min() / K)
    return xs, yb, yt


def nitidez(v, eixo, angs, K=4):
    big = cv2.resize(v.astype(np.float32), (v.shape[1] * K, v.shape[0] * K), interpolation=cv2.INTER_LINEAR)
    big = cv2.copyMakeBorder(big, 60, 60, 60, 60, cv2.BORDER_CONSTANT, 0)
    h, w = big.shape; melhor = None
    for a in angs:
        M = cv2.getRotationMatrix2D((w / 2, h / 2), -a, 1.0)      # desfaz uma inclinação de a graus (+ = sobe p/ direita)
        r = cv2.warpAffine(big, M, (w, h), flags=cv2.INTER_LINEAR)
        prof = r.sum(1 - eixo)
        s = float((np.diff(prof) ** 2).sum())
        if melhor is None or s > melhor[0]: melhor = (s, a)
    return melhor[1]


def medir(v):
    xs, yb, yt = colunas(v)
    base = reta_robusta(xs, yb, "abaixo"); topo = reta_robusta(xs, yt, "acima")
    angs = np.arange(-20, 20.01, 0.1)
    perfil = nitidez(v, 0, angs); hastes = nitidez(v, 1, angs)
    # final = média de base e perfil (as hastes a 1× ficam enviesadas para 0° pela escada de pixels: ver LEIA-ME 17/11)
    return dict(base=base, topo=topo, perfil=perfil, hastes=hastes, final=(base + perfil) / 2)


def main():
    cand = sys.argv[1:3]
    linhas = ["disco\topção\tlegenda\testado\tbase\ttopo\tperfil\thastes\tfinal_EN\tPT_atual(v3/anterior)\tPT_candidata"]
    res = {}
    for d in (1, 2):
        jp = np.array(Image.open(E / f"_trabalho/png/d{d}/jp/{F}").convert("RGBA"))
        ptv = np.array(Image.open(E / f"_trabalho/png/d{d}/pt/{F}").convert("RGBA"))
        nv = np.array(Image.open(cand[d - 1]).convert("RGBA")) if cand else None
        for li, (en, rect, modo) in enumerate(LEG):
            for col in (1, 0):
                r = medir(mascara(jp, li, col, rect if col == 1 else (rect[0] - 6, rect[1], rect[2] - 6, rect[3]), modo))
                pa = medir(mascara(ptv, li, col))["final"]
                pn = medir(mascara(nv, li, col))["final"] if nv is not None else float("nan")
                res[(d, li, col)] = r
                linhas.append(f"D{d}\t{PT[li]}\t{en}\t{'selecionado' if col == 1 else 'normal'}\t{r['base']:+.1f}\t{r['topo']:+.1f}\t"
                              f"{r['perfil']:+.1f}\t{r['hastes']:+.1f}\t{r['final']:+.1f}\t{pa:+.1f}\t{pn:+.1f}")
    out = N / "_intermediarias/titulo_v5/angulos_legendas.tsv"; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
