#!/usr/bin/env python3
"""'u' aberto 1 px (30/11, pedido do Mike), mesma lógica do 'e' (e_largo_desenho_30nov): no mestre de alta resolução (16×), só a FAIXA DE
COLUNAS DO MIOLO do 'u' (vão entre as hastes, medido na linha do meio da altura do 'u') é esticada (interpolação suave, sem duplicar coluna)
em exatamente 16 px = 1 px a 1×. Hastes, curvas laterais, altura e linha de base do 'u' intactas; crescem o miolo e o trecho horizontal da base.
Tudo à esquerda da faixa (P, e, g, o e a haste esquerda do 'u') fica nas mesmas colunas do mestre; tudo à direita (haste direita do 'u' e '!')
anda +16."""
import cv2
import numpy as np

HR = 16


def alarga_u(img2):
    b = (img2 > 0).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    comp = sorted([i for i in range(1, n) if st[i, 4] > 200], key=lambda i: st[i, 0]); iu = comp[4]     # P, e, g, o, u, ! (ponto/haste)
    x0, y0, w, h = st[iu, 0], st[iu, 1], st[iu, 2], st[iu, 3]
    u = lab[y0:y0 + h, x0:x0 + w] == iu
    lin = u[h // 2]; xs = np.where(lin)[0]
    gaps = [(xs[i] + 1, xs[i + 1]) for i in range(len(xs) - 1) if xs[i + 1] - xs[i] > 1]
    a, b_ = max(gaps, key=lambda g: g[1] - g[0])                         # vão entre as hastes (maior intervalo vazio na linha do meio)
    z0, z1 = x0 + int(a), x0 + int(b_)
    faixa = img2[:, z0:z1].astype(np.float32)
    esticada = (cv2.resize(faixa, (z1 - z0 + HR, img2.shape[0]), interpolation=cv2.INTER_LINEAR) >= 0.5).astype(img2.dtype)
    out = np.concatenate([img2[:, :z0], esticada, img2[:, z1:]], 1)
    return out, dict(caixa_u_hr=[int(x0), int(y0), int(w), int(h)], faixa_esticada_hr=[int(z0), int(z1)], ganho_hr=HR,
                     largura_u_1x_antes=round(w / HR, 2), largura_u_1x_depois=round((w + HR) / HR, 2), miolo_1x_antes=round((z1 - z0) / HR, 2))
