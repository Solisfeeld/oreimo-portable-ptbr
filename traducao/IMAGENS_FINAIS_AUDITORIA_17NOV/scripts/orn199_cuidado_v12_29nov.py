#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v12 (29/11): v11b + os 2 pixels verticais do pé direito do 'A' do 'WARNING!' original.
No JP, o pé direito do 'A' se prolonga na coluna 15 (linhas 44–45: verde-escuro L77 e núcleo L10) e encosta na haste do 'R' (coluna 16).
Na v11b o 'A' foi copiado só das colunas 10–14 do JP → esses 2 px faltaram. v12: (30,44) e (30,45) recebem exatamente os pixels JP (15,44) e
(15,45) → o pé do 'A' encosta na haste do 'D' (coluna 31) nessas 2 linhas, como no original com o 'R'. Nenhum outro pixel muda (o 'D' intacto;
nas linhas 40–43 a coluna 30 continua o contorno compartilhado de 1 px). Fora da caixa do texto = JP."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V11 = IF / "candidatas/d2/ORN199_main_CUIDADO_v11b_A_JP_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v12_A_pe_29nov.png"
v11 = np.array(Image.open(V11).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v11.copy()
n[44, 30] = jp[44, 15]; n[45, 30] = jp[45, 15]
cores = {tuple(c) for c in n.reshape(-1, 4)}
if len(cores) > 256:                                                       # limite do GIM: aproxima à cor mais próxima já presente
    base = np.array(sorted({tuple(c) for c in v11.reshape(-1, 4)}), float)
    for y in (44, 45):
        c = n[y, 30].astype(float); n[y, 30] = base[int(np.argmin(((base - c) ** 2).sum(1)))]
dif = (n != v11).any(-1); assert set(zip(*np.where(dif))) <= {(44, 30), (45, 30)}
assert len({tuple(c) for c in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| px alterados:", int(dif.sum()), "| (30,44)", tuple(n[44, 30]), "JP", tuple(jp[44, 15]),
                           "| (30,45)", tuple(n[45, 30]), "JP", tuple(jp[45, 15]), "| cores", len({tuple(c) for c in n.reshape(-1, 4)}))
