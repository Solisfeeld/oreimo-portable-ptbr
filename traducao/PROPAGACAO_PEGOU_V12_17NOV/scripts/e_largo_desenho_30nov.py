#!/usr/bin/env python3
"""'e' 1 px mais largo (30/11, pedido do Mike): a partir do 'e' da versão POLIDA (anterior ao Γ), no mestre de alta resolução (16 px por px
de 1×), depois da transformação de proporção. Só a FAIXA DE COLUNAS DO OLHO do 'e' é esticada (interpolação suave, sem duplicar coluna),
ganhando exatamente 16 px de alta resolução = 1 px a 1×: hastes verticais e curvas laterais do 'e' ficam intactas; crescem só o olho, a barra
e os trechos horizontais dos traços superior/inferior. Tudo à esquerda da faixa (o P e a metade esquerda do 'e') fica nas mesmas colunas do
mestre e tudo à direita (metade direita do 'e', g, o, u, !) anda +16 — o gerador depois trava a posição pela DIREITA da palavra, então
g, o, u, ! ficam exatamente onde estavam e o P anda 1 px para a esquerda (desenho idêntico; espaços P–e e e–g preservados)."""
import cv2
import numpy as np
from scipy import ndimage as ndi

HR = 16


def alarga_e(img2):
    b = (img2 > 0).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    comp = sorted([i for i in range(1, n) if st[i, 4] > 200], key=lambda i: st[i, 0]); ie = comp[1]
    x0, y0, w, h = st[ie, 0], st[ie, 1], st[ie, 2], st[ie, 3]
    e = lab[y0:y0 + h, x0:x0 + w] == ie
    furos = ndi.binary_fill_holes(e) & ~e
    lf, nf = ndi.label(furos); olho = None
    for i in range(1, nf + 1):
        ys, xs = np.where(lf == i)
        if olho is None or ys.min() < olho[0]: olho = (ys.min(), xs.min(), xs.max() + 1)
    z0, z1 = x0 + int(olho[1]), x0 + int(olho[2])                       # colunas do olho (mestre)
    faixa = img2[:, z0:z1].astype(np.float32)
    esticada = (cv2.resize(faixa, (z1 - z0 + HR, img2.shape[0]), interpolation=cv2.INTER_LINEAR) >= 0.5).astype(img2.dtype)
    out = np.concatenate([img2[:, :z0], esticada, img2[:, z1:]], 1)
    return out, dict(caixa_e_hr=[int(x0), int(y0), int(w), int(h)], faixa_esticada_hr=[int(z0), int(z1)], ganho_hr=HR,
                     largura_e_1x_antes=round(w / HR, 2), largura_e_1x_depois=round((w + HR) / HR, 2))
