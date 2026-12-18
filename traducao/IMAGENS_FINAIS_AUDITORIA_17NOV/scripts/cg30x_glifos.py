#!/usr/bin/env python3
"""Tipografia das faixas CG30x (20/11) — extração das máscaras dos glifos do EN/JP.
Modelo medido: o texto é uma camada BRANCA com alfa w(x,y) e uma SOMBRA PRETA com alfa s = K·w(x−1, y−1), K = 0,465 (erro médio 0,005);
cor final C = B·(1−s)(1−w) + 255·w, com B = fundo (faixa). Logo cada texto se resume à máscara w; recompondo w sobre outra faixa
reproduz o mesmo antisserrilhado e a mesma sombra.
Extração de w (por pixel, em ordem de varredura, com s já conhecido do pixel (x−1, y−1)): mínimos quadrados nos 3 canais com B = fundo
limpo (candidatas/_fundos_limpos_CG30x). Fontes:
  * "Changing Perspective" — os 4 arquivos com faixa uniforme (CG302A, CG305A, CG307A, CG310A) juntos (12 equações por pixel);
  * "Another Story if route" (CG302A), "an intermission" (CG307A) e os nomes + "View" do EN (CG304A–CG311A, faixas coloridas; o
    CG303A cinza é pulado: com faixa cinza, branco e faixa ficam quase colineares).
Saída: candidatas/_testes_CG30x/mascaras.npz (máscara de cada texto + origem) e glifos.json (caixas por caractere).
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

K = 0.465
TEXTOS = [  # (chave, arquivos, versão, texto, caixa y0, y1, x0, x1)
    ("CP", ("CG302A", "CG305A", "CG307A", "CG310A"), "jp", "Changing Perspective", 214, 233, 100, 262),
    ("AS", ("CG302A",), "jp", "Another Story if route", 230, 250, 318, 478),
    ("AI", ("CG307A",), "jp", "an intermission", 230, 250, 318, 478),
    ("KI", ("CG304A",), "en", "Kirino View", 230, 250, 318, 478),
    ("KU", ("CG305A",), "en", "Kuroneko View", 230, 250, 318, 478),
    ("SA", ("CG306A",), "en", "Saori View", 230, 250, 318, 478),
    ("MA", ("CG308A",), "en", "Manami View", 230, 250, 318, 478),
    ("AY", ("CG309A",), "en", "Ayase View", 230, 250, 318, 478),
    ("KA", ("CG310A",), "en", "Kanako View", 230, 250, 318, 478),
    ("SE", ("CG311A",), "en", "Sena View", 230, 250, 318, 478),
]


def limpo(n):
    return np.array(Image.open(C.SAI / f"{n}_fundo_limpo.png").convert("RGBA")).astype(float)


def extrair(arqs, versao, y0, y1, x0, x1):
    obs = [(C.jp(n) if versao == "jp" else C.en(n)).astype(float) for n in arqs]; bgs = [limpo(n) for n in arqs]
    H, W = y1 - y0, x1 - x0; w = np.zeros((H + 1, W + 1)); res = np.zeros((H, W))
    for i in range(H):
        for j in range(W):
            y, x = y0 + i, x0 + j; s = K * w[i - 1, j - 1] if i and j else 0.0
            # C = B(1-s)(1-w) + 255 w  →  C − B(1−s) = w·(255 − B(1−s))
            num = 0.0; den = 0.0; ys = []
            for o, b in zip(obs, bgs):
                bb = b[y, x, :3] * (1 - s); d = 255 - bb; num += float(((o[y, x, :3] - bb) * d).sum()); den += float((d * d).sum())
            ww = min(1.0, max(0.0, num / den)) if den > 1 else 0.0
            w[i, j] = ww
            res[i, j] = max(float(np.abs(b[y, x, :3] * (1 - s) * (1 - ww) + 255 * ww - o[y, x, :3]).max()) for o, b in zip(obs, bgs))
    return w[:H, :W], res


def extrair_en(n, y0, y1, x0, x1):
    """EN: a sombra do EN é outra (mais longa); separa só a camada BRANCA: C = B·u + 255·w (u = tudo o que escurece/deixa passar o
    fundo, incluindo a sombra do EN), 3 canais, 2 incógnitas — exige faixa colorida"""
    o = C.en(n).astype(float); b = limpo(n); H, W = y1 - y0, x1 - x0; w = np.zeros((H, W)); res = np.zeros((H, W))
    for i in range(H):
        for j in range(W):
            y, x = y0 + i, x0 + j; M = np.c_[b[y, x, :3], np.full(3, 255.0)]; sol, *_ = np.linalg.lstsq(M, o[y, x, :3], rcond=None)
            u, ww = sol; ww = min(1.0, max(0.0, ww)); w[i, j] = ww; res[i, j] = float(np.abs(M @ sol - o[y, x, :3]).max())
    return w, res


def segmentar(w, texto, lim=0.30):
    """colunas com tinta (w > lim) → trechos; pareia com os caracteres (sem espaços); trechos colados são divididos pelo vale"""
    chars = [c for c in texto if c != " "]
    col = (w > lim).any(0); runs = []; i = 0
    while i < len(col):
        if col[i]:
            s = i
            while i < len(col) and col[i]:
                i += 1
            runs.append([s, i - 1])
        else:
            i += 1
    return runs, chars


def main():
    out = {}; info = {}
    for chave, arqs, ver, texto, y0, y1, x0, x1 in TEXTOS:
        w, res = extrair(arqs, ver, y0, y1, x0, x1) if ver == "jp" else extrair_en(arqs[0], y0, y1, x0, x1)
        runs, chars = segmentar(w, texto)
        out[chave] = w; info[chave] = dict(texto=texto, arquivos=arqs, versao=ver, origem=[y0, x0], residuo_max=round(float(res.max()), 1),
                                           residuo_medio=round(float(res.mean()), 2), trechos=runs, n_trechos=len(runs), n_chars=len(chars))
        print(chave, texto, "| resíduo méd/máx", info[chave]["residuo_medio"], info[chave]["residuo_max"], "| trechos", len(runs), "chars", len(chars))
    np.savez(C.TST / "mascaras.npz", **out); json.dump(info, open(C.TST / "mascaras.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
