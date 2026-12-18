#!/usr/bin/env python3
"""Retomada 17/11 — menu principal NO JOGO (capturas reais do PPSSPP): JP (T1) · PT anterior (T1) · v3 (T2).
  W1_menu_jogo_D{d}_1x  : tela inteira 1× (480×272) com cada opção selecionada
  W2_menu_jogo_D{d}_zoom: cada opção, no normal e selecionada, 3×
  W3_menu_posicoes.txt  : centro da palavra na TELA, normal × selecionada (a palavra anda ao selecionar?)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path(__file__).resolve().parent.parent
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
import os
CAND = os.environ.get("CAND", "v3:T2_titulo_v3_d{d}:W")          # rótulo:execução:prefixo das folhas
_c = CAND.split(":")
_m = os.environ.get("MEIO", "PT anterior:T1_titulo_d{d}_pt").split(":")      # coluna do meio (padrão: PT anterior)
VERS = [("JP original", "T1_titulo_d{d}_jp"), (_m[0], _m[1]), (f"candidata {_c[0]}", _c[1])]
PREF = _c[2]
# canto na tela da célula do estado normal (casar_titulo.py); o selecionado é desenhado 6 px à esquerda
CANTO = {"Continuar": (344, 144), "Novo jogo": (239, 130), "Instalar": (359, 178), "Extras": (140, 194), "Opções": (245, 197),
         "Conexão de dados": (133, 147)}
SEL = {1: {"Novo jogo": "p0_inicial", "Continuar": "p1_right", "Conexão de dados": "p3_left", "Extras": "p4_down", "Opções": "p5_right",
           "Instalar": "p6_right"},
       2: {"Novo jogo": "p0_inicial", "Conexão de dados": "p3_left", "Extras": "p4_down", "Opções": "p5_right", "Instalar": "p6_right"}}
NORMAL = {"Novo jogo": "p1_right", "Continuar": "p0_inicial", "Conexão de dados": "p0_inicial", "Extras": "p0_inicial",
          "Opções": "p0_inicial", "Instalar": "p0_inicial"}
MUDOU = {"Continuar", "Instalar", "Extras"}


def cap(d, ver, passo):
    """quadro ESTÁVEL do estado: o de menor diferença para os outros (alguns quadros são capturados no meio do desenho)"""
    fs = sorted((X / ver.format(d=d) / "sh").glob(f"{passo}_*.png"))
    a = [np.array(Image.open(f).convert("RGB")).astype(int) for f in fs]
    k = int(np.argmin([sum(int((np.abs(x - y).max(-1) > 8).sum()) for y in a) for x in a]))
    return Image.fromarray(a[k].astype(np.uint8))


def regiao(op):
    x, y = CANTO[op]
    return (x - 8, y - 2, min(480, x + 120), min(272, y + 56))


def centro(im, op, selecionado):
    a = np.array(im.crop(regiao(op))).astype(int)
    lum = a.mean(-1)
    if selecionado:
        # letras claras dentro da mancha: claras com preto por perto
        import cv2
        preto = cv2.dilate((lum < 40).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        m = (lum > 170) & preto
    else:
        m = lum < 90
    # só o maior aglomerado (a palavra)
    import cv2
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m.astype(np.uint8), np.ones((3, 9), np.uint8)), 8)
    if n < 2: return None
    k = 1 + np.argmax(st[1:, 4]); ys, xs = np.nonzero((lab == k) & m)
    x0, y0 = regiao(op)[:2]
    return (x0 + (xs.min() + xs.max() + 1) / 2, y0 + (ys.min() + ys.max() + 1) / 2, xs.max() + 1 - xs.min())


txt = []
for d in (1, 2):
    cel = []
    for op, passo in SEL[d].items():
        for r, v in VERS:
            cel.append((f"D{d} {r} — {op} selecionado", cap(d, v, passo)))
    folha(f"{PREF}1_menu_jogo_D{d}_1x.png", f"Disco {d} — menu principal no PPSSPP, tela inteira 1× (cada opção selecionada)",
          [("Continuar não é selecionável no Disco 2 (sem save do Disco 1): aparece DESATIVADO (cinza) em todas as telas. " if d == 2 else "")
           + ("v3 muda só Continuar, Instalar e Extras; Novo jogo, Opções e Conexão = PT anterior." if _c[0] == "v3" else
            (f"{_c[0]}: kerning da v5 e inclinação pelas linhas vermelhas do Mike (Extras = v5)." if _c[0] == "v6" else
             f"{_c[0]}: as 6 opções com espaçamento óptico revisto e a inclinação da legenda inglesa de cada botão."))], cel, 480, 272, ncol=3)
    cel = []
    for op in CANTO:
        normal = "p3_left" if (d == 2 and op == "Novo jogo") else NORMAL[op]   # D2: → não sai de Novo jogo (Continuar desativado)
        estados = [("normal", normal)] + ([("selecionado", SEL[d][op])] if op in SEL[d] else [])
        if d == 2 and op == "Continuar": estados = [("desativado", "p0_inicial")]
        for nome_e, passo in estados:
            for r, v in VERS:
                im = cap(d, v, passo).crop(regiao(op))
                cel.append((f"{op} {nome_e} — {r} (4×)", im.resize((im.width * 4, im.height * 4), Image.NEAREST)))
    folha(f"{PREF}2_menu_jogo_D{d}_zoom.png", f"Disco {d} — cada opção no jogo, ampliada 4× (quadros reais e estáveis do PPSSPP)", "",
          cel, 128 * 4, 58 * 4, ncol=3)
    for op in ([] if True else CANTO):    # medição por imagem descartada (a máscara pegava o fundo); W3 = cálculo exato
        if op not in SEL[d]: continue
        for r, v in VERS:
            a = centro(cap(d, v, NORMAL[op]), op, False); b = centro(cap(d, v, SEL[d][op]), op, True)
            if a and b:
                txt.append(f"D{d} {op:17s} {r:13s} normal ({a[0]:6.1f},{a[1]:5.1f}) larg {a[2]:3d} → selecionado ({b[0]:6.1f},{b[1]:5.1f}) larg {b[2]:3d}"
                           f"  deslocamento ({b[0] - a[0]:+.1f}, {b[1] - a[1]:+.1f})" + ("" if op in MUDOU or r != "candidata v3" else "  [= anterior]"))
print("ok")
