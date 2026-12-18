#!/usr/bin/env python3
"""Retomada 15/11 — pedido novo do Mike: traduzir SÓ o emblema de comando de RPG dos Records 153 e 154 do DISCO 2
(たたかう / ぼうぎょ), o que aparece acima do "Pegou!" em _GSEN_0024A. Cópia isolada.

  build/venv/bin/python emblema_d2.py PASTA_SAIDA [--lutar ATACAR]

Recursos (só no Disco 2; o Disco 1 não tem estes Records): para cada emblema, 3 texturas —
  image_ornament/ORN15x.gim (128×128, Lista O.R.E.), image_main/ORN15x.gim (64×48, ícone pequeno da escolha) e
  image_cutin/CUT_ORN15x.gim (128×128, cut-in com "Pegou!"; cópia também em script/_GSEN_0024A).
NÃO mexe em: ORN155 (ひっさつわざ, a 3ª janela do mesmo conjunto) nem em nenhum outro ícone/selo de Record.
Arte JP medida: moldura branca arredondada com sombra; interior TRANSPARENTE; texto branco em fonte de pixel com
módulo de 2 px (14 px de altura, y 57–70), centrado em x 63,5; sombra preta do texto = máscara dilatada 1 px,
deslocada 1 px para baixo, desfoque σ 2,5, intensidade 1,14 (ajuste com erro 0,0007).
PT: letras de pixel 4×7 (T com 5) no mesmo módulo de 2 px e na mesma altura, brancas, com a mesma sombra; a moldura e
todo o resto são os pixels do JP (só a área do texto, x 20–107 / y 50–79, é limpa e refeita).
Texto: たたかう = LUTAR e ぼうぎょ = DEFENDER — os nomes que estes Records JÁ têm no texto do jogo (envpsp do Disco 2,
tokens 2765 e 2768) e nas falas de _GSEN_0024A ("tipo LUTAR, DEFENDER……"); na mesma cena, "ATACAR" traduz outra
palavra (こうげき, @669). --lutar ATACAR gera a alternativa com a preferência inicial do Mike.
"""
import argparse
import contextlib
import io
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(E / "scripts"))
G = {"L": ["#...", "#...", "#...", "#...", "#...", "#...", "####"], "U": ["#..#", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
     "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."], "A": [".##.", "#..#", "#..#", "####", "#..#", "#..#", "#..#"],
     "R": ["###.", "#..#", "#..#", "###.", "#.#.", "#..#", "#..#"], "D": ["###.", "#..#", "#..#", "#..#", "#..#", "#..#", "###."],
     "E": ["####", "#...", "#...", "###.", "#...", "#...", "####"], "F": ["####", "#...", "#...", "###.", "#...", "#...", "#..."],
     "N": ["#..#", "##.#", "##.#", "#.##", "#.##", "#..#", "#..#"], "C": [".###", "#...", "#...", "#...", "#...", "#...", ".###"]}


LINHAS = 8          # v2 (pedido do Mike, 15/11): 8 linhas × 2 px = 16 px de altura (v1: 7 linhas = 14 px, a altura do kana JP,
                    # mas com menos massa visual); a linha extra repete uma linha de haste reta (índice 5) de cada letra


def glifo(c):
    g = list(G[c])
    if LINHAS == 8:
        g = g[:5] + [g[5]] + g[5:]
    return g


def mascara(texto):
    cols = []
    for i, c in enumerate(texto):
        g = np.array([[ch == "#" for ch in row] for row in glifo(c)])
        if i:
            cols.append(np.zeros((LINHAS, 1), bool))
        cols.append(g)
    return np.kron(np.concatenate(cols, 1), np.ones((2, 2), bool)).astype(bool)      # módulo de 2 px


def emblema(jp, texto):
    a = np.array(jp)
    m = mascara(texto)
    h, w = m.shape
    x0, y0 = int(round(63.5 - (w - 1) / 2)), 63 - h // 2          # centro vertical do texto JP (y 57–70 → 63,5)
    assert x0 >= 22 and x0 + w <= 106, (texto, x0, w)
    a[50:80, 20:108] = (255, 255, 255, 0)                         # área do texto JP e da sombra dele: interior transparente
    let = np.zeros(a.shape[:2], bool)
    let[y0:y0 + h, x0:x0 + w] = m
    s = cv2.dilate(let.astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
    s = np.clip(1.14 * cv2.GaussianBlur(np.roll(s, 1, 0), (0, 0), 2.5), 0, 1)
    s[:44] = 0; s[84:] = 0; s[:, :14] = 0; s[:, 114:] = 0          # a sombra do texto não sai da janela
    al = a[..., 3].astype(np.float32) / 255
    preto = a[..., :3].max(-1) < 40
    novo = 1 - (1 - np.where(preto | (a[..., 3] == 0), al, 0)) * (1 - s)
    upd = (s > 0.002) & (preto | (a[..., 3] == 0))
    a[upd, :3] = 0
    a[upd, 3] = np.round(novo[upd] * 255).astype(np.uint8)
    a[a[..., 3] == 0] = (255, 255, 255, 0)
    a[let] = (255, 255, 255, 255)
    return Image.fromarray(a, "RGBA"), (x0, x0 + w - 1)


def na_paleta(im, jp):
    o = np.array(im).astype(float); pal = np.unique(np.array(jp).reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    un, inv = np.unique(o.reshape(-1, 4), axis=0, return_inverse=True)
    r = pal[((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)][inv.ravel()].reshape(o.shape).astype(np.uint8)
    return Image.fromarray(r, "RGBA")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--lutar", default="LUTAR")
    a = ap.parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        import disco2_imagens  # noqa: F401  (ornamentos passa a ler o JP do Disco 2)
        import ornamentos as o
        import refazer_pegou as rp
    rp.FONTE_SEL = "nunito"          # o "Pegou!" do cut-in segue a candidata v4 (Nunito Black, composição da v2)
    from textura_jp import textura
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    suf = "" if a.lutar == "LUTAR" else f"_alt_{a.lutar}"
    for k, texto in ((153, a.lutar), (154, "DEFENDER")):
        if k == 154 and suf:
            continue
        jp = textura(2, f"image_ornament/ORN{k}.gim")
        g, cx = emblema(jp, texto)
        g = na_paleta(g, jp)
        g.save(sai / f"d2_ORN{k}_ornament_v2{suf}.png")
        p = o.pequeno(k, g, base=k)
        p = na_paleta(p, textura(2, f"image_main/ORN{k}.gim"))
        p.save(sai / f"d2_ORN{k}_main_v2{suf}.png")
        est = o.estilo_get(k)
        cl, cf, _ = rp.camada(est, 1.0, 24, 0.85, 1.0)
        P = o._compor_get(est, cl, cf, o._pm(g) / 255)
        c = Image.fromarray(o._de_pm(P * 255), "RGBA").quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        c.save(sai / f"d2_CUT_ORN{k}_v2{suf}.png")
        dj = np.abs(np.array(g).astype(int) - np.array(jp).astype(int)).max(-1) > 0
        ys, xs = np.where(dj)
        print(f"ORN{k} '{texto}': letras x {cx[0]}–{cx[1]}, altura {LINHAS * 2} px | pixels diferentes do JP só em x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()} | "
              f"cores {len(np.unique(np.array(g).reshape(-1, 4), axis=0))} / pequeno {len(np.unique(np.array(p).reshape(-1, 4), axis=0))} / cut-in {len(np.unique(np.array(c).reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
