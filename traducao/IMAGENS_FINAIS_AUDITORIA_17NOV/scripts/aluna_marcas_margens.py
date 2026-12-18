#!/usr/bin/env python3
"""ORN102 / ORN103 — marcas d'água com margens controladas (pedido do Mike, 18/11): versão A = 3 px, B = 2 px, C = 1 px de cada lado.
Regra: UM tamanho de fonte por versão, comum aos dois cards (FUNDA, MENTAL, ENSINO, MÉDIO). Base = a marca ENSINO / MÉDIO
aprovada (Saira, wdth 74, peso 701, espaço 2,0 a 30,24 px de versal). O tamanho é o maior em que a palavra mais larga das
quatro (MENTAL) cabe em 128 − 2 × margem; as outras usam o mesmo tamanho, centradas em x = 64. Espaço entre letras e
traço escalam com o tamanho (mesmo desenho, mesmo peso). Vertical: a mesma regra da composição aprovada (bloco de duas
linhas centrado na altura da marca do EN, VAO_MARCA px entre a 1ª linha e o acento de MÉDIO; FUNDA / MENTAL nos mesmos
topos de ENSINO / MÉDIO). Opacidade: min(f, spray/2) nos dois. Texto principal, spray e brilho: camadas já gravadas.
Não sobrescreve nada: grava em candidatas/d2/records/aluna_en/margens/.
  build/venv/bin/python aluna_marcas_margens.py
"""
import json

import numpy as np
from PIL import Image

import aluna_en as M

N = M.SAI; S = N / "margens"
WD, WG, TR0, CAP0 = 74.0, 701.0, 2.0, 30.24          # marca ENSINO / MÉDIO aprovada
PALAVRAS = {102: ("FUNDA", "MENTAL"), 103: ("ENSINO", "MÉDIO")}
MARGENS = {"A": 3.0, "B": 2.0, "C": 1.0}


def largura(t, cap):
    _, l, r, _ = M.tinta(t, WD, WG, cap, TR0 * cap / CAP0, k=8); return (r - l) / 8


def main():
    S.mkdir(exist_ok=True)
    val = json.load(open(N / "validacao_EN.json"))
    mh = val["103"]["marca_EN"]; centro_en = mh["topo"] + mh["versal_px"] / 2
    D = {k: M.decompor(k) for k in (102, 103)}
    todas = PALAVRAS[102] + PALAVRAS[103]
    res = {}
    for ver, mg in MARGENS.items():
        lim = 128 - 2 * mg
        lo, hi = 15.0, CAP0
        for _ in range(30):
            c = (lo + hi) / 2
            if max(largura(t, c) for t in todas) <= lim:
                lo = c
            else:
                hi = c
        cap = lo; tr = TR0 * cap / CAP0
        a, l, r, base = M.tinta("É", WD, WG, cap, 0); ys = np.where(a.max(1) > 0)[0]
        acento = (base - int(round(cap * M.K)) - ys.min()) / M.K
        bloco = cap + M.VAO_MARCA + acento + cap
        y1 = centro_en - bloco / 2; y2 = y1 + cap + M.VAO_MARCA + acento
        res[ver] = dict(margem_pedida_px=mg, versal_px=round(cap, 2), espaco_entre_letras=round(tr, 2), wdth=WD, peso=WG,
                        topos=[round(y1, 2), round(y2, 2)], entrelinha_base1_topo2_px=round(y2 - (y1 + cap), 2), acento_px=round(acento, 1))
        for k in (102, 103):
            d = D[k]; mw = np.zeros((128, 128), np.float32); geo = []
            for t, yt in zip(PALAVRAS[k], (y1, y2)):
                w = largura(t, cap)
                mw = np.maximum(mw, M.marca(t, [cap, 64.0 - w / 2, yt, tr, WD, 1.0, WG], k=M.K))
                geo.append(dict(palavra=t, x=[round(64 - w / 2, 2), round(64 + w / 2, 2)], largura=round(w, 2), topo=round(yt, 2), base=round(yt + cap, 2)))
            F = np.load(N / f"spray_EN{k}.npy"); tc = np.load(N / f"camada_texto_{k}.npy")
            f = val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255
            out = M.compor(d, F, f, mw, tc, val[str(k)]["brilho"], vazada=True)
            out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
            q = M.p8(out)
            Image.fromarray(q, "RGBA").save(S / f"ORN{k}_{ver}_margem{int(mg)}px_ornament.png")
            np.save(S / f"camada_marca_{k}_{ver}.npy", mw)
            xs = np.where((mw > 0.004).any(0))[0]
            res[ver][str(k)] = dict(palavras=geo, colunas_com_tinta=[int(xs.min()), int(xs.max())],
                                    margem_efetiva_px=dict(esquerda=int(xs.min()), direita=int(127 - xs.max())),
                                    haste_px=round(M.tinta("I", WD, WG, cap, 0, k=8)[2] / 8 - M.tinta("I", WD, WG, cap, 0, k=8)[1] / 8, 2),
                                    cores=int(len(np.unique(q.reshape(-1, 4), axis=0))))
    json.dump(res, open(S / "medidas_margens.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
