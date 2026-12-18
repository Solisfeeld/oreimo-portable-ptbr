#!/usr/bin/env python3
"""Retomada 17/11 — menu principal v3 (Continuar, Instalar, Extras): folhas de comparação.
  V1_titulo_v3_D{d}_1x : as 3 linhas da textura (todos os estados) a 1×: JP · PT anterior · v2a REJEITADA · v3
  V2_titulo_v3_D{d}_4x : cada estado, as 4 versões, 4×
  V3_titulo_legendas_8x: legenda inglesa (Continue/Install/Omake) × PT anterior × v3, estado selecionado, 8× (D1)
  V4_titulo_diferencas : diferença de pixels anterior → v3, por categoria (letra / contorno / mancha), por estado (D1 e D2)
  V5_titulo_jogo_D{d}  : PPSSPP — JP (T1) · PT anterior (T1) · v3 (T2), cada opção selecionada e no normal, 1× e 3×"""
import glob
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
N = Path(__file__).resolve().parent.parent; E = N.parent
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
import medir_legendas as ml  # noqa: E402
F = "image_title__image_title__sg_title_select.gim.gz.png"
LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
OPC = {0: "Continuar", 2: "Instalar", 3: "Extras"}
EST = {0: (0, 1, 2, 3), 2: (0, 1, 2), 3: (0, 1, 2)}
NE = {0: "normal (sem mancha)", 1: "selecionado (mancha)", 2: "confirmação (mancha)", 3: "desativado (sem mancha)"}


def V(d):
    return [("JP original", E / f"_trabalho/png/d{d}/jp/{F}"), ("PT anterior (entregue/F14)", E / f"_trabalho/png/d{d}/pt/{F}"),
            ("v2a REJEITADA (reta)", N / f"_intermediarias/titulo_v2/d{d}_titulo_v2a_REJEITADA.png"),
            ("NOVA v3 (restaurada+refino)", N / f"recursos/d{d}_sg_title_select_v3.png")]


def sobre(im, cor=(90, 90, 105)):
    b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


def carregar(p):
    return Image.open(p).convert("RGBA")


for d in (1, 2):
    vs = [(r, carregar(p)) for r, p in V(d)]
    cel = []
    for li in OPC:
        for r, im in vs:
            cel.append((f"{OPC[li]} — {r}", sobre(im.crop((0, LINHAS[li][0], 470, LINHAS[li][1])))))
    folha(f"V1_titulo_v3_D{d}_1x.png", f"Disco {d} — menu principal, textura 1× (estados: normal · selecionado · confirmação · desativado)",
          ["v3 = PT anterior restaurado (mesma fonte, corpo 18, mesmas letras, mesma inclinação) + pares de letras aproximados,",
           "contorno branco do JP (nítido, sem anel cinza) e a mesma posição na tela em todos os estados. v2a = rejeitada (reta)."],
          cel, 470, 63, ncol=4)
    cel = []
    for li in OPC:
        for ci in EST[li]:
            for r, im in vs:
                c = im.crop((COLS[ci][0], LINHAS[li][0], COLS[ci][1], LINHAS[li][1]))
                cel.append((f"{OPC[li]} {NE[ci]} — {r}", sobre(c).resize(((COLS[ci][1] - COLS[ci][0]) * 4, (LINHAS[li][1] - LINHAS[li][0]) * 4), Image.NEAREST)))
    folha(f"V2_titulo_v3_D{d}_4x.png", f"Disco {d} — cada estado ampliado 4×: JP · PT anterior · v2a rejeitada · v3", "",
          cel, 122 * 4, 63 * 4, ncol=4)

# legendas inglesas × PT (estado selecionado, 8×), D1 — régua de espessura e espaçamento
jp = np.array(carregar(V(1)[0][1])); ant = np.array(carregar(V(1)[1][1])); nv = np.array(carregar(V(1)[3][1]))
cel = []
for li, en in ((0, "Continue"), (2, "Install"), (3, "Omake")):
    m = ml.legenda(jp, en); a = ml.angulo(m)
    for rot, img, mm, ang in ((f"EN “{en}” (legenda do JP)", jp, m, a), (f"PT anterior “{OPC[li]}”", ant, ml.palavra_pt(ant, li), None),
                              (f"v3 “{OPC[li]}”", nv, ml.palavra_pt(nv, li), None)):
        ys, xs = np.nonzero(mm > 0.05)
        c = img[LINHAS[li][0]:LINHAS[li][1], COLS[1][0]:COLS[1][1]]
        y0, y1, x0, x1 = max(0, ys.min() - 3), ys.max() + 4, max(0, xs.min() - 3), xs.max() + 4
        im = sobre(Image.fromarray(c[y0:y1, x0:x1].copy(), "RGBA"), (60, 60, 60))
        if rot.startswith("EN"):           # só a legenda: o resto (kana) apagado
            k = (cv2.dilate((mm[y0:y1, x0:x1] > 0.05).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0)
            arr = np.array(im); arr[~k] = (0, 0, 0); im = Image.fromarray(arr)
        cel.append((rot + " — 8×", im.resize((im.width * 8, im.height * 8), Image.NEAREST)))
W = max(c[1].width for c in cel); H = max(c[1].height for c in cel)
cel = [(r, (lambda b: (b.paste(i, (0, 0)), b)[1])(Image.new("RGB", (W, H), (255, 255, 255)))) for r, i in cel]
folha("V3_titulo_legendas_8x.png", "Disco 1 — legenda inglesa × PT anterior × v3 (estado selecionado, 8×, sem desgirar)",
      ["Peso: haste/altura-x — EN 0,33–0,38 · PT anterior 0,38–0,39 (mantido, já equivalente). Vãos ópticos: EN 0,53–0,60 px",
       "(≈0,60–0,68 na escala do PT) · anterior 1,5–2,0 px · v3 ≈0,8–1,3 px, nenhum par encostado (passo de 1 px inteiro)."],
      cel, W, H, ncol=3)

# diferenças por categoria
cel = []; txt = []
for d in (1, 2):
    a0 = np.array(carregar(V(d)[1][1])).astype(int); a1 = np.array(carregar(V(d)[3][1])).astype(int)
    for li in OPC:
        for ci in EST[li]:
            Y0, Y1 = LINHAS[li]; X0, X1 = COLS[ci]
            p, q = a0[Y0:Y1, X0:X1], a1[Y0:Y1, X0:X1]
            dif = (p != q).any(-1)

            def letra(c):
                al = c[..., 3] > 100; lum = c[..., :3].mean(-1); sat = c[..., :3].max(-1) - c[..., :3].min(-1)
                return {0: al & (lum < 110), 1: al & (lum > 170) & (sat < 40), 2: al & (sat > 60), 3: al & (lum > 140) & (lum < 225) & (sat < 25)}[ci]
            if ci in (1, 2):    # sobre a mancha: qualquer tinta de letra (inclusive a suavização fraca), +2 px
                tinta = lambda c: (c[..., 3] > 0) & ((c[..., :3].mean(-1) > 12) | ((c[..., :3].max(-1) - c[..., :3].min(-1)) > 12))
                L = cv2.dilate((tinta(p) | tinta(q)).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
            else:
                L = cv2.dilate((letra(p) | letra(q)).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
            if ci in (0, 3):
                cont = ~L & ((p[..., 3] > 0) | (q[..., 3] > 0))
                mancha = np.zeros_like(L)
            else:
                cont = np.zeros_like(L); mancha = ~L
            vis = np.full(dif.shape + (3,), 235, np.uint8)
            vis[dif & L] = (220, 30, 30); vis[dif & cont] = (30, 90, 230); vis[dif & mancha] = (250, 170, 0)
            vis[~dif & (q[..., 3] > 0)] = (150, 150, 150)
            txt.append(f"D{d} {OPC[li]} est.{ci}: letra {int((dif & L).sum())} · contorno {int((dif & cont).sum())} · mancha {int((dif & mancha).sum())}")
            if d == 1:
                cel.append((f"D1 {OPC[li]} {NE[ci]}", Image.fromarray(vis).resize(((X1 - X0) * 4, (Y1 - Y0) * 4), Image.NEAREST)))
folha("V4_titulo_diferencas.png", "Diferença de pixels PT anterior → v3 (Disco 1; 4×)",
      ["vermelho = letras (espaçamento/posição) · azul = contorno branco · laranja = mancha (deve ser 0) · cinza = igual",
       "Contagens D1/D2 em comparacoes/V4_titulo_diferencas.txt"], cel, 122 * 4, 63 * 4, ncol=4)
(N / "comparacoes/V4_titulo_diferencas.txt").write_text("\n".join(txt) + "\n")
print("\n".join(txt))

# no jogo
for d in (1, 2):
    caps = [("JP (T1)", X / f"T1_titulo_d{d}_jp/sh"), ("PT anterior (T1)", X / f"T1_titulo_d{d}_pt/sh"), ("v3 (T2)", X / f"T2_titulo_v3_d{d}/sh")]
    caps = [(r, p) for r, p in caps if p.exists() and any(p.iterdir())]
    if len(caps) < 3: continue
    passos = [("p0_inicial", "Novo jogo sel.; Continuar/Instalar/Extras no normal" + (" (Continuar DESATIVADO)" if d == 2 else "")),
              ("p1_right" if d == 1 else None, "Continuar selecionado"), ("p6_right", "Instalar selecionado"), ("p4_down", "Extras selecionado")]
    cel = []
    for pas, desc in passos:
        if pas is None: continue
        for r, p in caps:
            f = sorted(glob.glob(str(p / f"{pas}_00.png")))
            if not f: continue
            im = Image.open(f[0]).convert("RGB").crop((130, 128, 480, 255))
            cel.append((f"{r} — {desc} (1×)", im))
        for r, p in caps:
            f = sorted(glob.glob(str(p / f"{pas}_00.png")))
            if not f: continue
            im = Image.open(f[0]).convert("RGB").crop((130, 128, 480, 255))
            cel.append((f"{r} — 3×", im.resize((1050, 381), Image.NEAREST)))
    folha(f"V5_titulo_jogo_D{d}.png", f"Disco {d} — PPSSPP: JP · PT anterior · v3 (quadros equivalentes)", "",
          [(r, i if i.width == 1050 else (lambda b: (b.paste(i, (0, 0)), b)[1])(Image.new("RGB", (1050, 381), "white"))) for r, i in cel],
          1050, 381, ncol=3)
print("ok")
