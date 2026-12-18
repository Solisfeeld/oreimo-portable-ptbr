#!/usr/bin/env python3
"""Retomada 16/11: mede a posição do letreiro (JP "Get!" × candidatas "Pegou!") nos cut-ins de amostra.
Para cada imagem: caixa da letra (miolo colorido), caixa letra+contorno branco, centro geométrico (meio da caixa) e
centro visual (centroide da massa da letra, e da letra+contorno), em px de 1×. Letra/contorno = pixels coloridos/brancos
que diferem da arte por baixo (mesma regra do caixa_get), na metade de baixo.

  medir_pos_pegou.py DISCO K IMG [IMG ...]      (DISCO 1 ou 2; IMG = png RGBA 128×128, ou JP)
"""
import json, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")


def mascaras(c, base, laranja):
    c = c.astype(int)
    pm = lambda x: x[..., :3] * x[..., 3:4] / 255.0
    d = np.abs(pm(c) - pm(base.astype(int))).max(-1)
    rgb = c[..., :3]
    if laranja:
        cor = (rgb[..., 0] - rgb[..., 2] > 80) & (rgb[..., 0] > 150)
    else:
        cor = (rgb[..., 1] - rgb[..., 0] > 80) & (rgb[..., 1] > 150)
    branco = rgb.min(2) > 235
    baixo = np.arange(128)[:, None] >= 60
    ok = (d > 40) & (c[..., 3] > 150) & baixo
    return ok & cor, ok & (cor | branco)


def medidas(m):
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return dict(caixa=[int(x0), int(y0), int(x1), int(y1)], centro_geo=[(x0 + x1) / 2, (y0 + y1) / 2],
                centro_vis=[float(xs.mean() + 0.5), float(ys.mean() + 0.5)], margem_esq=int(x0), margem_dir=int(128 - x1))


def main():
    disco, k = sys.argv[1], int(sys.argv[2])
    if disco == "2":
        import disco2_imagens as d2
        import ornamentos as o
        base = d2.sim_nao(k, d2.SIM_NAO[k])[0] if k in d2.SIM_NAO else o.grande(k)
        laranja = True
    else:
        import ornamentos as o
        base = o.novo(so_base=True) if k == 29 else o.grande(k)
        laranja = False
    base = np.array(base.convert("RGBA") if hasattr(base, "convert") else base)
    res = {}
    for arq in sys.argv[3:]:
        if arq == "JP":
            im = np.array(o._png(f"image_cutin__CUT_ORN{k:02d}.gim.png").convert("RGBA"))
        else:
            im = np.array(Image.open(arq).convert("RGBA"))
        letra, tudo = mascaras(im, base, laranja)
        res[arq] = dict(letra=medidas(letra), letra_contorno=medidas(tudo))
    print(json.dumps(res))


if __name__ == "__main__":
    main()
