#!/usr/bin/env python3
"""Novo "e" do 'Pegou!' (30/11, pedido do Mike: refazer só o "e", do zero, no espírito do "e" do GET! JP).
Desenhado no MESTRE de alta resolução (16 px por px de 1×), depois da transformação de proporção — o gerador tira daí a letra a 1×, a camada a
4× e o contorno, então contorno/faixa/sombra/antisserrilhado do novo "e" saem do MESMO processo das outras letras (P, g, o, u, ! intactos).
Estrutura medida no GET! JP (1×, de cima para baixo): traço superior, olho, barra cheia, fenda aberta à direita, bolso inferior à esquerda
(onde o GET! mostra a sombra em "Γ"), terminal subindo à direita do bolso, traço inferior. Proporções do GET! (altura) adaptadas à largura
condensada da nossa fonte:
* silhueta externa = a do "o" da mesma palavra (mesma fonte, mesma curvatura), ajustada à caixa do "e" atual (posição, altura, linha de
  base e largura preservadas);
* olho: cápsula (extremos arredondados) centrada, largura e altura em px de 1× (OLHO_*);
* barra: entre o olho e a fenda;
* fenda: faixa horizontal da borda esquerda do bolso até FORA da letra (abre à direita);
* bolso: retângulo de cantos inferiores arredondados à esquerda, sob a fenda;
* terminal: o que sobra à direita do bolso (sobe até a fenda), com o canto superior esquerdo levemente arredondado.
Todas as medidas abaixo em px de 1×, relativas ao canto superior esquerdo da caixa do "e" (y para baixo)."""
import cv2
import numpy as np
from scipy import ndimage as ndi

HR = 16
TOPO = 4.0                     # fim do traço superior (= início do olho)
# 2ª rodada interna (30/11): na 1ª (olho 7,3–11,3; bolso 7,0–12,4 × até 22,0) o contorno de 2 px cobria quase todo o bolso e sobrava 1 px
# de fundo no meio (ponto solto); bolso e olho alargados para a sombra formar o "Γ" como no GET! (proporção haste/bolso/terminal do GET!)
OLHO_X0, OLHO_X1, OLHO_Y1 = 7.0, 11.6, 11.6
BARRA_Y1 = 15.0                # fim da barra (= início da fenda)
FENDA_Y1 = 16.5                # fim da fenda (= topo do bolso / do terminal)
BOLSO_X0, BOLSO_X1, BOLSO_Y1 = 6.7, 12.9, 22.3
R_BOLSO = 2.0                  # raio dos cantos inferiores do bolso
R_TERM = 0.9                   # raio do canto superior esquerdo do terminal


def componentes(img):
    b = (img > 0).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(b, 8)
    comp = sorted([i for i in range(1, n) if st[i, 4] > 200], key=lambda i: st[i, 0])
    return lab, st, comp


def capsula(H, W, x0, x1, y0, y1):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = (x1 - x0) / 2; cx = (x0 + x1) / 2
    yc = np.clip(yy, y0 + r, y1 - r)
    return (xx - cx) ** 2 + (yy - yc) ** 2 <= r * r


def ret_arred(H, W, x0, x1, y0, y1, r_inf=0.0, r_sup_esq=0.0):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    m = (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
    for cx, cy, r, sx, sy in ((x0 + r_inf, y1 - r_inf, r_inf, -1, 1), (x1 - r_inf, y1 - r_inf, r_inf, 1, 1)):
        if r > 0:
            canto = (sx * (xx - cx) > 0) & (sy * (yy - cy) > 0)
            m &= ~(canto & ((xx - cx) ** 2 + (yy - cy) ** 2 > r * r))
    return m


def novo_e(img2):
    lab, st, comp = componentes(img2)
    ie, io_ = comp[1], comp[3]                       # P, e, g, o, u, !
    x0, y0, w, h = st[ie, 0], st[ie, 1], st[ie, 2], st[ie, 3]
    ox, oy, ow, oh = st[io_, 0], st[io_, 1], st[io_, 2], st[io_, 3]
    o = (lab[oy:oy + oh, ox:ox + ow] == io_).astype(np.float32)
    o = ndi.binary_fill_holes(o > 0).astype(np.float32)                 # silhueta externa do "o" (sem o miolo)
    sil = cv2.resize(o, (w, h), interpolation=cv2.INTER_AREA) > 0.5
    s = lambda v: v * HR
    furos = capsula(h, w, s(OLHO_X0), s(OLHO_X1), s(TOPO), s(OLHO_Y1))
    furos |= ret_arred(h, w, s(BOLSO_X0), w + HR, s(BARRA_Y1), s(FENDA_Y1))                       # fenda (abre à direita)
    furos |= ret_arred(h, w, s(BOLSO_X0), s(BOLSO_X1), s(FENDA_Y1) - 1, s(BOLSO_Y1), r_inf=s(R_BOLSO))  # bolso
    # canto superior esquerdo do terminal arredondado (tira um quarto de círculo do terminal)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cx, cy, r = s(BOLSO_X1) + s(R_TERM), s(FENDA_Y1) + s(R_TERM), s(R_TERM)
    furos |= (xx >= s(BOLSO_X1)) & (xx < cx) & (yy >= s(FENDA_Y1)) & (yy < cy) & ((xx - cx) ** 2 + (yy - cy) ** 2 > r * r)
    novo = sil & ~furos
    out = img2.copy()
    out[y0:y0 + h, x0:x0 + w] = np.where(lab[y0:y0 + h, x0:x0 + w] == ie, 0, out[y0:y0 + h, x0:x0 + w])
    out[y0:y0 + h, x0:x0 + w] = np.maximum(out[y0:y0 + h, x0:x0 + w], novo.astype(out.dtype))
    return out, dict(caixa_e_hr=[int(x0), int(y0), int(w), int(h)], caixa_o_hr=[int(ox), int(oy), int(ow), int(oh)])
