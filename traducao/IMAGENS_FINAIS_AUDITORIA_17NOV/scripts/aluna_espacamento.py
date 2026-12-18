#!/usr/bin/env python3
"""TESTE (pedido do Mike, 18/11): espaçamento entre as letras das MARCAS D'ÁGUA dos ORN102 (FUNDA / MENTAL) e ORN103
(ENSINO / MÉDIO) — vão real de 2 px e de 1 px entre as letras, aproveitando o espaço ganho para AUMENTAR a fonte.
Nada é promovido: grava em candidatas/d2/records/aluna_en/espacamento/.

Medido na versão aprovada (B, 2 px de margem): o vão real (colunas sem tinta) entre as letras das marcas é de 2,5 a 6 px
(mediana ≈ 5,3); no texto branco principal já é de 0,5 a 2 px (mediana ≈ 1,4) — por isso o teste é nas marcas.
  * mesma fonte, desenho e peso da marca aprovada (Saira wdth 74, peso 701); letras posicionadas uma a uma pela TINTA REAL
    (renderização de cada letra; o getbbox da fonte dá a caixa de avanço, não a tinta) com vão fixo de 2 ou 1 px;
  * UM tamanho por teste, comum aos dois cards: o maior em que a palavra mais larga das quatro cabe com a margem aprovada
    (2 px de cada lado); cada palavra centrada em x = 64;
  * vertical: a mesma regra da versão aprovada (bloco centrado na altura da marca do EN, VAO_MARCA px até o acento de MÉDIO);
  * opacidade min(f, spray/2); texto principal, spray e brilho = as camadas da versão aprovada (sem alteração).
  build/venv/bin/python aluna_espacamento.py
"""
import json

import numpy as np
from PIL import Image, ImageDraw

import aluna_en as M

N = M.SAI; S = N / "margens"; E = N / "espacamento"
WD, WG, CAP_B, TR_B = 74.0, 701.0, 27.73, 1.83        # marca aprovada (versão B)
MARGEM = 2.0
PALAVRAS = {102: ("FUNDA", "MENTAL"), 103: ("ENSINO", "MÉDIO")}
K = M.K
_cache = {}


def glifo(ch, cap):
    """tinta real de uma letra: (máscara alta-res, x0 e x1 da tinta relativos à caneta, em px de alta-res)"""
    key = (ch, round(cap, 4))
    if key not in _cache:
        f = M.fonte(WD, WG, cap, K)
        W = int(cap * K * 3); H = int(cap * K * 2.2); x_pen = int(cap * K * 0.5); base = int(cap * K * 1.6)
        im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).text((x_pen, base), ch, font=f, anchor="ls", fill=255)
        a = np.array(im); cols = np.where(a.max(0) > 0)[0]
        _cache[key] = (a, cols.min() - x_pen, cols.max() + 1 - x_pen, x_pen, base)
    return _cache[key]


def layout(txt, cap, gap):
    """[(ch, x0 da tinta em px da textura, relativo ao início)], largura total da tinta"""
    out = []; x = 0.0
    for ch in txt:
        _, t0, t1, _, _ = glifo(ch, cap); w = (t1 - t0) / K
        out.append((ch, x)); x += w + gap
    return out, x - gap


def vaos_reais(txt, cap, gap):
    """vão medido nas colunas sem tinta da palavra rasterizada em alta-res (confere o layout)"""
    m = desenha([(txt, 0.0)], cap, gap, tela=False)
    c = (m > 0).any(0); xs = np.where(c)[0]; c = c[xs.min():xs.max() + 1]; g = []; i = 0
    while i < len(c):
        if not c[i]:
            j = i
            while j < len(c) and not c[j]:
                j += 1
            g.append((j - i) / K); i = j
        else:
            i += 1
    return g


def desenha(itens, cap, gap, tela=True):
    """itens = [(palavra, topo)] -> cobertura 128×128 (palavras centradas em x = 64)"""
    H = 128 * K if tela else int(cap * K * 2.4); W = 128 * K if tela else int(cap * K * 12)
    acc = np.zeros((H, W), np.float32)
    for txt, yt in itens:
        lay, larg = layout(txt, cap, gap)
        x_ini = (64.0 - larg / 2) if tela else 1.0
        for ch, x in lay:
            a, t0, t1, x_pen, base = glifo(ch, cap)
            dx = int(round((x_ini + x) * K)) - (x_pen + t0)
            dy = (int(round((yt + cap) * K)) if tela else int(cap * K * 1.8)) - base
            ys0, xs0 = max(0, -dy), max(0, -dx); yd0, xd0 = max(0, dy), max(0, dx)
            h = min(a.shape[0] - ys0, H - yd0); w = min(a.shape[1] - xs0, W - xd0)
            if h > 0 and w > 0:
                acc[yd0:yd0 + h, xd0:xd0 + w] = np.maximum(acc[yd0:yd0 + h, xd0:xd0 + w], a[ys0:ys0 + h, xs0:xs0 + w] / 255.0)
    return M.reduz(acc) if tela else acc


def main():
    E.mkdir(exist_ok=True)
    for p in E.glob("*"):                     # saídas do 1º teste (texto principal; régua errada) — descartadas
        p.unlink()
    val = json.load(open(N / "validacao_EN.json"))
    mh = val["103"]["marca_EN"]; centro_en = mh["topo"] + mh["versal_px"] / 2
    D = {k: M.decompor(k) for k in (102, 103)}
    todas = PALAVRAS[102] + PALAVRAS[103]
    lim = 128 - 2 * MARGEM - 0.25
    med_b = json.load(open(S / "medidas_margens.json"))["B"]
    res = dict(aprovada_B=dict(versal_px=CAP_B, espaco_track=TR_B, vaos_reais={t: vaos_reais_atual(t) for t in todas},
                               entre_linhas_px=med_b["entrelinha_base1_topo2_px"]))
    for g in (2.0, 1.0):
        lo, hi = CAP_B, CAP_B * 1.8
        for _ in range(26):
            c = (lo + hi) / 2
            if max(layout(t, c, g)[1] for t in todas) <= lim:
                lo = c
            else:
                hi = c
        cap = lo
        a, t0, t1, x_pen, base = glifo("É", cap); ys = np.where(a.max(1) > 0)[0]
        acento = (base - int(round(cap * K)) - ys.min()) / K
        bloco = cap + M.VAO_MARCA + acento + cap
        y1 = centro_en - bloco / 2; y2 = y1 + cap + M.VAO_MARCA + acento
        r = dict(versal_px=round(cap, 2), aumento_pct=round(100 * (cap / CAP_B - 1), 1), vao_letras_px=g, topos=[round(y1, 2), round(y2, 2)],
                 entre_linhas_px=round(y2 - (y1 + cap), 2), acento_px=round(acento, 1),
                 haste_px=round((glifo("I", cap)[2] - glifo("I", cap)[1]) / K, 2))
        for k in (102, 103):
            mw = desenha(list(zip(PALAVRAS[k], (y1, y2))), cap, g)
            tc = np.load(N / f"camada_texto_{k}.npy"); d = D[k]; F = np.load(N / f"spray_EN{k}.npy")
            out = M.compor(d, F, val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255, mw, tc, val[str(k)]["brilho"], vazada=True)
            out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
            q = M.p8(out)
            Image.fromarray(q, "RGBA").save(E / f"ORN{k}_marca_vao{int(g)}px_ornament.png")
            np.save(E / f"camada_marca_{k}_vao{int(g)}px.npy", mw)
            xs = np.where((mw > 0.004).any(0))[0]
            r[str(k)] = dict(palavras={t: dict(largura=round(layout(t, cap, g)[1], 2), vaos_reais=vaos_reais(t, cap, g)) for t in PALAVRAS[k]},
                             colunas_com_tinta=[int(xs.min()), int(xs.max())], margens=[int(xs.min()), int(127 - xs.max())],
                             cores=int(len(np.unique(q.reshape(-1, 4), axis=0))))
        res[f"vao_{int(g)}px"] = r
    json.dump(res, open(E / "medidas_espacamento.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(res, ensure_ascii=False, indent=1))


def vaos_reais_atual(t):
    a, l, r, base = M.tinta(t, WD, WG, CAP_B, TR_B, k=K); c = (a[base - int(CAP_B * K):base] > 0).any(0)[l:r]; g = []; i = 0
    while i < len(c):
        if not c[i]:
            j = i
            while j < len(c) and not c[j]:
                j += 1
            g.append((j - i) / K); i = j
        else:
            i += 1
    return g


if __name__ == "__main__":
    main()
