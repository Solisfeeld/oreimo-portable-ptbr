#!/usr/bin/env python3
"""Retoque pontual (01/12, pedido do Mike) do CKUR_0016TC (D2, reservado) sobre a candidata mais recente (anel contínuo + faixa branca):
 1. acima do 1º "d" de "entendido" (x 326–334, y 49–55): resíduo da ponta de um espinho do balão JP isolado dentro do branco do contorno do
    texto → branco (RGB fefefe) com o alfa médio dos vizinhos brancos não residuais;
 2. entre "É" e "um" (x 142–146, y 50–70): fresta de 1 px quase transparente entre o anel do "É" e o do "u" (fundo aparecendo como fio
    entre dois anéis) → cor cheia do anel (núcleo do JP, d79902/ff) só onde a fresta é limitada por anel dos DOIS lados; o canto
    semitransparente do anel do "u" e o recuo do "É" entre os braços (abertura ≤ 2 px entre anéis, sem branco nem letra) → idem.
Nada mais muda (tipografia, espaçamento, posição, contorno branco, sombra, arte). Saída: candidatas/d2/retoque_01dez/CKUR_0016TC_v3.png (0444).
Uso: build/venv/bin/python retoque_ckur_0016tc_01dez.py"""
from pathlib import Path
import numpy as np
from PIL import Image

IF = Path(__file__).resolve().parents[1]
SRC = IF / "candidatas/d2/faixa_branca_01dez/CKUR_0016TC_v2.png"; OUT = IF / "candidatas/d2/retoque_01dez"; DST = OUT / "CKUR_0016TC_v3.png"
NUCLEO = (0xd7, 0x99, 0x02, 0xff)
a = np.array(Image.open(SRC).convert("RGBA")).astype(int); o = a.copy()
croma = a[..., :3].max(-1) - a[..., :3].min(-1)

# 1. resíduo amarelo acima do "d"
x0, x1, y0, y1 = 326, 334, 49, 56
res = np.zeros(croma.shape, bool); res[y0:y1, x0:x1] = croma[y0:y1, x0:x1] >= 20
branco = (a[..., :3].min(-1) >= 245) & ~res
for y, x in zip(*np.where(res)):
    viz = [a[yy, xx, 3] for yy in range(y - 1, y + 2) for xx in range(x - 1, x + 2) if branco[yy, xx]]
    o[y, x] = (0xfe, 0xfe, 0xfe, int(round(np.mean(viz))))
n1 = int(res.sum())

# 2. fresta entre os anéis do "É" e do "u": aberturas de até 2 px na mesma linha, entre dois pixels de anel, que não são branco nem letra
#    (fundo, sombra ou anel semitransparente/escurecido) → núcleo; repete até estabilizar (fecha também o recuo do "É" entre os braços)
x0, x1, y0, y1 = 142, 147, 50, 71; n2 = 0                     # só a fresta entre "É" e "u" (fora disso: borda do balão e acento, intactos)
for _ in range(3):
    c2 = o[..., :3].max(-1) - o[..., :3].min(-1)
    anel = (c2 >= 40) & (o[..., 3] >= 0xa0)
    nucleo = (o == NUCLEO).all(-1) | ((c2 >= 120) & (o[..., 3] >= 0xf0))
    livre = ~((o[..., :3].min(-1) >= 200) & (o[..., 3] >= 0xc0)) & ~((o[..., 3] >= 240) & (o[..., :3].max(-1) < 60)) & ~nucleo
    for y in range(y0, y1):
        for x in range(x0, x1):
            if not livre[y, x]:
                continue
            esq = anel[y, x - 1] or (anel[y, x - 2] and livre[y, x - 1])
            dir_ = anel[y, x + 1] or (anel[y, x + 2] and livre[y, x + 1])
            if esq and dir_ and (o[y, x] != NUCLEO).any():
                o[y, x] = NUCLEO; n2 += 1
OUT.mkdir(exist_ok=True); assert not DST.exists(), DST
Image.fromarray(o.astype(np.uint8), "RGBA").save(DST); DST.chmod(0o444)
mud = (o != a).any(-1); ys, xs = np.where(mud)
print(DST, "resíduo:", n1, "px | fresta:", n2, "px | total", int(mud.sum()), "| caixa x", xs.min(), xs.max(), "y", ys.min(), ys.max(),
      "| cores", len(np.unique(o.reshape(-1, 4), axis=0)))
