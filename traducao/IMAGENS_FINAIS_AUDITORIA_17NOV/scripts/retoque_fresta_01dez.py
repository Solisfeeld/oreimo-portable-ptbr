#!/usr/bin/env python3
"""Retoque pontual (01/12) de FRESTA entre os anéis de duas letras/palavras vizinhas fora do balão — o mesmo tratamento aprovado no CKUR_0016TC
(retoque_ckur_0016tc_01dez.py, parte 2): numa caixa explícita, aberturas de até 2 px na mesma linha, entre dois pixels de anel, que não são
branco nem letra (fundo, sombra ou anel semitransparente) → cor cheia do núcleo do anel (d79902/ff); repete até estabilizar. Nada fora da caixa muda.
Uso: build/venv/bin/python retoque_fresta_01dez.py NOME BASE.png x0,y0,x1,y1 SAÍDA.png   (caixa inclusiva; saída 0444, recusa sobrescrever)"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

NUCLEO = (0xd7, 0x99, 0x02, 0xff)
nome, src, caixa, dst = sys.argv[1], Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
x0, y0, x1, y1 = (int(v) for v in caixa.split(","))
a = np.array(Image.open(src).convert("RGBA")).astype(int); o = a.copy(); n = 0
for _ in range(3):
    c2 = o[..., :3].max(-1) - o[..., :3].min(-1)
    anel = (c2 >= 40) & (o[..., 3] >= 0xa0)
    nucleo = (o == NUCLEO).all(-1) | ((c2 >= 120) & (o[..., 3] >= 0xf0))
    livre = ~((o[..., :3].min(-1) >= 200) & (o[..., 3] >= 0xc0)) & ~((o[..., 3] >= 240) & (o[..., :3].max(-1) < 60)) & ~nucleo
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not livre[y, x]:
                continue
            esq = anel[y, x - 1] or (anel[y, x - 2] and livre[y, x - 1])
            dir_ = anel[y, x + 1] or (anel[y, x + 2] and livre[y, x + 1])
            if esq and dir_ and (o[y, x] != NUCLEO).any():
                o[y, x] = NUCLEO; n += 1
dst.parent.mkdir(parents=True, exist_ok=True); assert not dst.exists(), dst
Image.fromarray(o.astype(np.uint8), "RGBA").save(dst); dst.chmod(0o444)
mud = (o != a).any(-1); ys, xs = np.where(mud)
print(dst, nome, "fresta:", int(mud.sum()), "px | caixa x", (xs.min(), xs.max()) if len(xs) else "-", "y", (ys.min(), ys.max()) if len(ys) else "-",
      "| cores", len(np.unique(o.reshape(-1, 4), axis=0)))
