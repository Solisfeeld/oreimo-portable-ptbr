#!/usr/bin/env python3
"""Retoque pontual (01/12) de pixels explícitos de um balão: cada pixel recebe a cor e a opacidade do BRANCO vizinho (valor mais frequente entre
os 8 vizinhos brancos RGB ≥ 245 que não estão na lista). Nada mais muda.
Uso: build/venv/bin/python retoque_pixels_01dez.py BASE.png "x,y;x,y;..." SAÍDA.png   (saída 0444; recusa sobrescrever)"""
import sys
from collections import Counter
from pathlib import Path
import numpy as np
from PIL import Image
src, lista, dst = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
pts = [tuple(int(v) for v in p.split(",")) for p in lista.split(";")]
a = np.array(Image.open(src).convert("RGBA")); o = a.copy(); alvo = set(pts)
for x, y in pts:
    viz = [tuple(a[yy, xx]) for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2) if (xx, yy) not in alvo and a[yy, xx, :3].min() >= 245]
    assert viz, (x, y); o[y, x] = Counter(viz).most_common(1)[0][0]
    print((x, y), "%02x%02x%02x/%02x" % tuple(a[y, x]), "->", "%02x%02x%02x/%02x" % tuple(o[y, x]))
dst.parent.mkdir(parents=True, exist_ok=True); assert not dst.exists(), dst
Image.fromarray(o, "RGBA").save(dst); dst.chmod(0o444); print(dst, "alterados", int((o != a).any(-1).sum()), "cores", len(np.unique(o.reshape(-1, 4), axis=0)))
