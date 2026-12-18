#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v10 (29/11): V9 com ajuste LOCAL do lado direito do 'A' (pedido do Mike: o 'A' estava estranho à direita).
Defeito: perna esquerda reta na coluna 25 (um passo do ápice, colunas 26–27); perna direita na coluna 27 (colada ao ápice) nas linhas 42–43
e só nas linhas 44–45 saltando para a coluna 28 → lado direito torto. Correção: a perna direita passa à coluna 28 nas linhas 42–45, espelhando
a esquerda com os MESMOS tons já presentes na letra (sem cores novas); a coluna 27 vira contraforma como a 26; travessa (linha 44) espelhada.
Ápice, perna esquerda, colunas de contorno compartilhadas (24 e 29), as outras letras e tudo fora do texto = V9."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V9 = IF / "candidatas/d2/ORN199_main_CUIDADO_v9_espaco_compartilhado_29nov.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v10_A_29nov.png"
v9 = np.array(Image.open(V9).convert("RGBA")); n = v9.copy()
# espelho da perna esquerda (coluna 25) e da contraforma (coluna 26) para as colunas 28 e 27
MUDA = {(28, 41): (25, 41),                     # antisserrilhado do ombro direito = o do esquerdo
        (27, 42): (26, 42), (28, 42): (25, 42),  # linha 42: contraforma | perna
        (27, 43): (26, 43), (28, 43): (25, 43),  # linha 43
        (27, 44): (26, 44), (28, 44): (25, 44),  # linha 44: travessa espelhada
        (27, 45): (26, 45), (28, 45): (25, 45)}  # linha 45: pé
for (x, y), (sx, sy) in MUDA.items():
    n[y, x] = v9[sy, sx]
dif = (n != v9).any(-1); ys, xs = np.where(dif)
assert set(zip(xs.tolist(), ys.tolist())) <= set(MUDA), "mudou fora da lista"
assert len({tuple(c) for c in n.reshape(-1, 4)}) <= len({tuple(c) for c in v9.reshape(-1, 4)}), "cor nova"
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| px alterados vs V9:", int(dif.sum()), sorted(zip(xs.tolist(), ys.tolist())))
