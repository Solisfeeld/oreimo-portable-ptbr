#!/usr/bin/env python3
"""ORN149 PODRE — classificação e correção LOCALIZADA dos canais vermelhos entre letras (03/12). Módulo; não grava nada sozinho.

Contexto: o render (podre_refino_vortice_02dez.espacos_confinados, aprovado em 02/12) reduz o contorno vermelho, dentro dos vãos entre
letras, a um filete de ~1 px; o resto do vão mostra os fios do vórtice. Onde o vão é estreito e o fio do vórtice passa numa faixa
transparente, sobra alfa baixo no meio do canal.

Régua = ROTTEN original (EN), medida na mesma geometria (largura do canal w = d1 + d2, distâncias do centro do px à letra mais próxima e
à 2ª mais próxima, máscaras 8×): w < 3 px → alfa mínimo 191 (nenhum < 128); 3 ≤ w < 4 → mínimo 104; w ≥ 4 → fios transparentes
aparecem naturalmente (mínimo 31 a 4–5 px; 0 acima).

Classes (px fora das letras, alfa < 191, com a 2ª letra a ≤ 4 px):
  antisserrilhado   — cobertura de letra > 0,02 (borda da própria letra)                                      → preserva
  quantizacao       — |alfa final − alfa calculado pelo render| > 16                                             → corrige p/ o calculado
  boca_do_canal     — o componente de alfa < 128 (8-conexo: os fios correm na diagonal) alcança a saída do canal (w ≥ 4,5 ou 2ª letra > 4 px) → preserva (fio do vórtice)
  fio_largo         — w ≥ 4                                                                                         → preserva (fio do vórtice)
  transicao_contorno— alfa ≥ mínimo do ROTTEN para a largura − MARGEM (24)                                          → preserva
  descontinuidade   — filete presente (h > 0), componente fechado, abaixo da faixa                                  → corrige
  furo              — sem filete (h = 0), componente fechado, w < 4, abaixo da faixa                                 → corrige
Correção: média ponderada por alfa dos vizinhos 8-conexos de contorno vermelho puro (R ≥ 200, G e B ≤ 16, alfa ≥ 128) que não são
letra nem defeito (se não houver: (239,0,0,255)),
levada à cor mais próxima já existente na paleta da imagem (sem cor nova). Um px por vez, lista explícita no JSON."""
import numpy as np
from scipy import ndimage as ndi

K = 8
EN_MIN = ((3.0, 191), (4.0, 104))
MARGEM = 24          # defeito só se o alfa fica MAIS de 24 abaixo do mínimo do ROTTEN para a largura (evita "corrigir" 190 × 191)


def cov(m):
    return m.reshape(128, K, 128, K).mean((1, 3))


def larguras(L):
    ds = np.sort(np.stack([ndi.distance_transform_edt(~m) / K for m in L.values()]), 0); c = np.arange(128) * K + K // 2
    return ds[0][np.ix_(c, c)], ds[1][np.ix_(c, c)]


def minimo_rotten(w):
    for lim, a in EN_MIN:
        if w < lim:
            return a
    return 0


def classifica(img, L, h, cl, alfa_alvo):
    a = img[..., 3].astype(int); d1, d2 = larguras(L); w = d1 + d2
    let = np.logical_or.reduce([cov(m) >= 0.5 for m in L.values()])
    low = (a < 128) & ~let; lab, n = ndi.label(low, structure=np.ones((3, 3)))   # 8-conexo: os fios do vórtice correm na diagonal
    saida = (w >= 4.5) | (d2 > 4); aberto = np.zeros(n + 1, bool)
    if n:
        aberto[1:] = ndi.maximum(saida.astype(int), lab, range(1, n + 1)).astype(bool)
    cand = (~let) & (a < 191) & (d2 <= 4) & (d1 > 0.3); res = []
    for y, x in np.argwhere(cand):
        y, x = int(y), int(x); ww = float(w[y, x]); comp = int(lab[y, x])
        if cl[y, x] > 0.02:
            c = "antisserrilhado"
        elif abs(a[y, x] - alfa_alvo[y, x]) > 16:
            c = "quantizacao"
        elif comp and aberto[comp]:
            c = "boca_do_canal"
        elif ww >= 4:
            c = "fio_largo"
        elif a[y, x] >= minimo_rotten(ww) - MARGEM:
            c = "transicao_contorno"
        elif h[y, x] > 0:
            c = "descontinuidade"
        else:
            c = "furo"
        res.append(dict(y=y, x=x, rgba=img[y, x].astype(int).tolist(), classe=c, largura_px=round(ww, 2), d1=round(float(d1[y, x]), 2),
                        d2=round(float(d2[y, x]), 2), filete_h=round(float(h[y, x]), 2), alfa_calculado=round(float(alfa_alvo[y, x]), 1),
                        minimo_rotten_para_a_largura=minimo_rotten(ww), componente_aberto=bool(comp and aberto[comp])))
    return res


CORRIGE = {"descontinuidade", "furo", "quantizacao"}


def corrige(img, itens, alfa_alvo, L):
    o = img.copy(); let = np.logical_or.reduce([cov(m) >= 0.5 for m in L.values()])
    defeito = np.zeros(img.shape[:2], bool)
    for it in itens:
        if it["classe"] in CORRIGE:
            defeito[it["y"], it["x"]] = True
    pal = np.unique(img[img[..., 3] > 0].reshape(-1, 4), axis=0).astype(float); feitos = []
    for it in itens:
        if it["classe"] not in CORRIGE:
            continue
        y, x = it["y"], it["x"]
        if it["classe"] == "quantizacao":
            alvo = np.array([*img[y, x, :3], alfa_alvo[y, x]], float)
        else:
            v = []
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if (dy or dx) and 0 <= yy < 128 and 0 <= xx < 128 and not let[yy, xx] and not defeito[yy, xx]:
                        p = img[yy, xx].astype(float)
                        if p[3] >= 128 and p[0] >= 200 and max(p[1], p[2]) <= 16:     # contorno vermelho puro (sem a rampa rosada das letras)
                            v.append(p)
            v = np.array(v) if v else np.array([[239, 0, 0, 255.0]])
            wt = v[:, 3:4] / 255; alvo = np.concatenate([(v[:, :3] * wt).sum(0) / wt.sum(), [v[:, 3].mean()]])
        c = pal[np.argmin(((pal - alvo) ** 2).sum(1))].astype(np.uint8)
        feitos.append(dict(y=y, x=x, classe=it["classe"], antes=img[y, x].astype(int).tolist(), depois=c.astype(int).tolist(),
                           alvo=[round(float(t), 1) for t in alvo]))
        o[y, x] = c
    return o, feitos


def resumo(itens):
    r = {}
    for it in itens:
        r[it["classe"]] = r.get(it["classe"], 0) + 1
    return r
