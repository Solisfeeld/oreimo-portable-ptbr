#!/usr/bin/env python3
"""Retomada 16/11 — menu principal: o motor gira, escala ou desloca os rótulos? (só leitura)
Para cada célula da textura sg_title_select (estado 0 = sem mancha; e o estado selecionado da opção marcada), procura na
captura do PPSSPP a melhor posição por correlação (cv2.matchTemplate, RGB composto sobre o fundo da própria captura não é
possível → usa a máscara de tinta escura do estado 0 e a máscara branca do estado 1), varrendo ângulo −15…+15° (passo 0,5)
e escala 0,90…1,10. Se o melhor casamento for ângulo 0, escala 1, com correlação alta, o motor só COPIA a célula: a
inclinação vista no jogo é a que está desenhada na textura.
  casar_titulo.py TEXTURA.png CAPTURA.png [estado_sel opção_sel]"""
import sys
import cv2
import numpy as np
from PIL import Image

LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
NOMES = ["Continuar", "Novo jogo", "Instalar", "Extras", "Opções", "Conexão"]


def tinta(rgb, estado):
    lum = rgb.mean(-1)
    return (lum < (215 if estado == 3 else 110)).astype(np.float32)   # desativado: letras cinza (192)


def casar(tex, cap, li, ci):
    ya, yb = LINHAS[li]; xa, xb = COLS[ci]
    c = tex[ya:yb, xa:xb].astype(float); al = c[..., 3:] / 255
    rgb = c[..., :3] * al + 255 * (1 - al)          # célula composta sobre branco (fundo do menu)
    t0 = tinta(rgb, ci)                              # tinta escura: letras (estado 0) ou mancha menos letras (1, 2)
    alvo = tinta(cap.astype(float), ci)
    melhor = (-1,)
    for esc in (0.95, 1.0, 1.05):
        for ang in np.arange(-15, 15.01, 0.5):
            h, w = t0.shape
            M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, esc)
            t = cv2.warpAffine(t0, M, (w, h))
            r = cv2.matchTemplate(alvo, t, cv2.TM_CCORR_NORMED)
            _, v, _, p = cv2.minMaxLoc(r)
            if v > melhor[0]: melhor = (v, ang, esc, p)
    return melhor


def main():
    tex = np.array(Image.open(sys.argv[1]).convert("RGBA"))
    cap = np.array(Image.open(sys.argv[2]).convert("RGB"))
    ci = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    alvos = [int(sys.argv[4])] if len(sys.argv) > 4 else range(6)
    for li in alvos:
        v, ang, esc, p = casar(tex, cap, li, ci)
        print(f"{NOMES[li]:10s} estado{ci}  corr={v:.3f}  ângulo={ang:+.1f}°  escala={esc:.2f}  canto=({p[0]},{p[1]})")


if __name__ == "__main__":
    main()
