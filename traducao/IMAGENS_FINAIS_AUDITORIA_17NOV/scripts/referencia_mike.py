#!/usr/bin/env python3
"""Rodada 17/11-B — referências visuais enviadas pelo Mike (capturas de tela, RGB, em escala arbitrária).
Funções comuns: registrar a referência na textura real (escala + deslocamento, por correlação das bordas fora do texto) e
reamostrar trechos da referência para a grade da textura. As referências ficam copiadas em ../referencias_mike/.
"""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent
REF = OUT / "referencias_mike"


def sobre(rgba, cor):
    a = rgba.astype(float); al = a[..., 3:] / 255
    return a[..., :3] * al + np.array(cor, float) * (1 - al)


def bordas(g):
    g = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 1.0)
    return np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1))


def registrar(ref_rgb, tex_rgba, fundo, escalas, mascara_tex=None):
    """acha s, tx, ty com ref ≈ textura·s + t (textura composta sobre `fundo`, a cor de fundo da captura).
    mascara_tex: True = pixels da textura que valem (fora do texto que mudou)."""
    R = bordas(ref_rgb.astype(float).mean(-1))
    T0 = sobre(tex_rgba, fundo).mean(-1)
    melhor = None
    for s in escalas:
        w, h = int(round(tex_rgba.shape[1] * s)), int(round(tex_rgba.shape[0] * s))
        T = bordas(cv2.resize(T0.astype(np.float32), (w, h), interpolation=cv2.INTER_LINEAR))
        M = None
        if mascara_tex is not None:
            M = cv2.resize(mascara_tex.astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST)
            T = T * M
        # a textura pode ser maior que a referência (recorte): desliza a referência sobre a textura
        if h <= R.shape[0] and w <= R.shape[1]:
            res = cv2.matchTemplate(R, T, cv2.TM_CCORR_NORMED, mask=M) if M is not None else cv2.matchTemplate(R, T, cv2.TM_CCORR_NORMED)
            _, v, _, loc = cv2.minMaxLoc(res); tx, ty = loc
        else:
            Rm = R
            res = cv2.matchTemplate(T, Rm, cv2.TM_CCORR_NORMED)
            _, v, _, loc = cv2.minMaxLoc(res); tx, ty = -loc[0], -loc[1]
        if melhor is None or v > melhor[0]:
            melhor = (float(v), float(s), float(tx), float(ty))
    return melhor


def para_textura(ref_rgb, s, tx, ty, shape):
    """reamostra a referência na grade da textura: pixel (x, y) da textura = ref(s·x + tx, s·y + ty), média da área"""
    H, W = shape
    M = np.array([[s, 0, tx + (s - 1) / 2], [0, s, ty + (s - 1) / 2]], np.float32)       # centro de pixel
    if s > 1:      # pré-filtro (área) antes de reduzir
        k = s
        blur = cv2.GaussianBlur(ref_rgb.astype(np.float32), (0, 0), max(0.01, 0.42 * k))
    else:
        blur = ref_rgb.astype(np.float32)
    return cv2.warpAffine(blur, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
