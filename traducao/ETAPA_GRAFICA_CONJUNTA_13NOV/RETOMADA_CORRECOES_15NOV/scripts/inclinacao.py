#!/usr/bin/env python3
"""Inclinação de um bloco de texto pela nitidez da projeção horizontal: gira a máscara (a 4×) de −25° a +25° em passos de
0,25° e escolhe o ângulo que maximiza a variância do perfil de linhas (as linhas de texto ficam "em pé" na projeção).
Positivo = sobe para a direita."""
import cv2
import numpy as np


def inclinacao(mask, faixa=25, passo=0.25):
    m = cv2.resize(mask.astype(np.float32), (mask.shape[1] * 4, mask.shape[0] * 4), interpolation=cv2.INTER_LINEAR)
    h, w = m.shape
    D = int(np.hypot(h, w)) + 4
    pad = np.zeros((D, D), np.float32); y0, x0 = (D - h) // 2, (D - w) // 2; pad[y0:y0 + h, x0:x0 + w] = m
    best = (-1, 0.0)
    for a in np.arange(-faixa, faixa + 1e-6, passo):
        M = cv2.getRotationMatrix2D((D / 2, D / 2), -a, 1.0)
        r = cv2.warpAffine(pad, M, (D, D), flags=cv2.INTER_LINEAR)
        v = float(np.var(r.sum(1)))
        if v > best[0]: best = (v, float(a))
    return best[1]


def girar(mask, a):
    h, w = mask.shape
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -a, 1.0)
    return cv2.warpAffine(mask.astype(np.float32), M, (w, h), flags=cv2.INTER_LINEAR)


def por_linha(mask, iter=3):
    """JP com 2 linhas (kana + legenda): separa as linhas na faixa vazia (no referencial desgirado) e mede cada uma.
    Devolve (ang_kana, ang_legenda, mascara_kana, mascara_legenda)."""
    m = mask.astype(bool)
    a = inclinacao(m)
    cima, baixo = m, None
    for _ in range(iter):
        r = girar(m, a) > 0.5
        prof = r.sum(1); ys = np.nonzero(prof)[0]
        if len(ys) < 6: break
        lo, hi = ys.min() + 4, ys.max() - 3
        corte = lo + int(np.argmin(prof[lo:hi])) if hi > lo else (ys.min() + ys.max()) // 2
        # volta o corte ao referencial da textura: pixel pertence a "cima" se, desgirado, fica acima do corte
        h, w = m.shape
        yy, xx = np.mgrid[0:h, 0:w]
        rad = np.radians(-a); cx, cy = w / 2, h / 2
        yr = (xx - cx) * np.sin(-rad) + (yy - cy) * np.cos(rad) + cy
        cima = m & (yr < corte); baixo = m & (yr >= corte)
        a_c = inclinacao(cima) if cima.sum() > 20 else a
        a_b = inclinacao(baixo) if baixo is not None and baixo.sum() > 20 else a
        a = a_c
    return a_c, a_b, cima, baixo


def pes_das_letras(mask, min_area=6):
    """inclinação pela reta dos pés das letras (cada componente = 1 ponto: centro x, pé y), ajuste robusto que rejeita
    descendentes e acentos soltos. Positivo = sobe para a direita."""
    n, lab, st, cen = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
    pts = [(st[i, 0] + st[i, 2] / 2, st[i, 1] + st[i, 3]) for i in range(1, n) if st[i, 4] >= min_area and st[i, 3] >= 4]
    if len(pts) < 3:
        return None, len(pts)
    x = np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts], float)
    m = np.ones(len(x), bool)
    for _ in range(4):
        p = np.polyfit(x[m], y[m], 1); r = y - np.polyval(p, x)
        m = np.abs(r) <= max(1.2, 1.5 * np.std(r[m]))
        if m.sum() < 3: break
    p = np.polyfit(x[m], y[m], 1)
    return float(-np.degrees(np.arctan(p[0]))), int(m.sum())
