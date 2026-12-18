#!/usr/bin/env python3
"""Retomada 16/11 — v12: mede o letreiro PIXEL A PIXEL na imagem final (PNG), igual para JP e candidatas.
Pixel de LETRA (preenchimento) = cor mais próxima do degradê da letra naquela linha (perfil medido do "Get!" sobre a arte de
fundo) do que do contorno branco e da arte, na metade de baixo. Saída: caixa, largura, altura, centro visual
(x = média do meio da caixa com o centroide; y = centroide) e o recorte da máscara (para conferir geometria idêntica).

  medir_png_letreiro.py DISCO K SAIDA.json ROTULO=PNG [ROTULO=PNG ...]   (PNG = JP → textura original)
"""
import json, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import cv2

disco, k, saida = sys.argv[1], int(sys.argv[2]), sys.argv[3]
if disco == "2":
    import disco2_imagens as d2
    import ornamentos as o
    base = d2.sim_nao(k, d2.SIM_NAO[k])[0] if k in d2.SIM_NAO else o.grande(k)
    arte = None
else:
    import ornamentos as o
    arte = o.novo(so_base=True) if k == 29 else None
    base = arte if arte is not None else o.grande(k)
est = o.estilo_get(k, arte)
B = o._pm(base) / 255


def mascara(img):
    C = o._pm(img) / 255
    m = np.zeros((128, 128), bool)
    for y in range(60, 128):
        G, al = est["miolo_par"](y)
        Gc, _ = est["contorno_par"](y)
        fill = np.asarray(G)[None, :] + (1 - al) * B[y, :, :3]          # letra opaca sobre a arte (pré-multiplicado)
        d_f = np.abs(C[y, :, :3] - fill).max(-1)
        d_c = np.abs(C[y, :, :3] - np.asarray(Gc)[None, :]).max(-1)
        d_b = np.abs(C[y, :, :3] - B[y, :, :3]).max(-1)
        m[y] = (d_f < d_c) & (d_f < d_b) & (d_f < 0.22)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_CROSS, (3, 3))).astype(bool)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    keep = [i for i in range(1, n) if st[i, 4] >= 6]
    return np.isin(lab, keep)


res = {}
for arg in sys.argv[4:]:
    rot, arq = arg.split("=", 1)
    if arq == "JP":
        nome = f"image_cutin__CUT_ORN{k:02d}.gim.png"
        img = o._png(nome)
    else:
        img = Image.open(arq).convert("RGBA")
    m = mascara(img)
    ys, xs = np.where(m)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max() + 1), int(ys.min()), int(ys.max() + 1)
    res[rot] = dict(x0=x0, x1=x1, y0=y0, y1=y1, larg=x1 - x0, alt=y1 - y0,
                    cvx=round(((x0 + x1) / 2 + xs.mean() + 0.5) / 2, 2), massa_x=round(float(xs.mean() + 0.5), 2), cvy=round(float(ys.mean() + 0.5), 2),
                    margens=[x0, 128 - x1], recorte=m[y0:y1, x0:x1].astype(int).tolist())
    if rot == "JP":
        em = est["miolo"]; ys2, xs2 = np.where(em)
        res[rot]["estilo"] = [int(xs2.min()), int(xs2.max() + 1), int(ys2.min()), int(ys2.max() + 1)]
json.dump(res, open(saida, "w"))
for rot, v in res.items():
    print(f"{k:>3} {rot:<6} x {v['x0']}–{v['x1']} (larg {v['larg']}, margens {v['margens'][0]}/{v['margens'][1]})  y {v['y0']}–{v['y1']} "
          f"(alt {v['alt']})  massa x {v['massa_x']}  centro visual x {v['cvx']} y {v['cvy']}" + (f"  [máscara do estilo: {v['estilo']}]" if 'estilo' in v else ""))
