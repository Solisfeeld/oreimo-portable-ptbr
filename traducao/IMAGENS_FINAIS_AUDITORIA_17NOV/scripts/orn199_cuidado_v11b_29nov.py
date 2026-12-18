#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v11b (29/11): V10 com o 'A' substituído pelo 'A' do 'WARNING!' original (pedido do Mike: ápice pontiagudo).
O 'A' do JP ocupa 5 colunas (x10–14 do JP; ápice de 1 px na coluna central, pernas diagonais, travessa na linha 44). O 'A' da V4/V9/V10 tem
4 colunas — largura par não admite ápice de 1 px centrado (topo achatado/arredondado). Para usar os PRÓPRIOS pixels do 'A' do JP (linhas 40–45)
sem deformar nada e mantendo 1 px de contorno compartilhado com os dois D, o bloco D-O-! (com seus contornos) anda 1 px à direita; as letras
dele não mudam. Contorno compartilhado D/A (coluna 24) intocado; contorno A/D = a mesma coluna compartilhada da V10, agora na coluna 30.
Único pixel do 'A' que não é do JP: (25,40) — no JP era antisserrilhado do 'W' vizinho; recebe o espelho do lado direito do 'A' (x14).
Linhas de contorno 39/46/47 sobre o 'A' = as da V10 (coluna central repetida). Palavra 34 → 35 px. Fora da caixa do texto = JP."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V10 = IF / "candidatas/d2/ORN199_main_CUIDADO_v10_A_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v11b_A_JP_29nov.png"
v10 = np.array(Image.open(V10).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v10.copy()
Y = slice(39, 48)
n[Y, 30:48] = v10[Y, 29:47]                                                # bloco D-O-! (+ coluna compartilhada A/D e contornos) → +1 px
n[Y, 25:30] = v10[Y, [25, 26, 26, 27, 28]]                                 # contorno (linhas 39, 46, 47) sobre o 'A' de 5 colunas
n[40:46, 25:30] = jp[40:46, 10:15]                                         # 'A' do WARNING! original, pixels próprios
n[40, 25] = jp[40, 14]                                                     # canto sup. esq.: o pixel do JP (x10) era antisserrilhado do 'W' → espelho do lado direito do próprio 'A' (x14)
# paleta (limite 256 cores do GIM): cores do 'A' do JP que não couberem são aproximadas à mais próxima da imagem
cores = {tuple(c) for c in n.reshape(-1, 4)}
if len(cores) > 256:
    base = np.array(sorted({tuple(c) for c in v10.reshape(-1, 4)}), float)
    for y in range(40, 46):
        for x in range(25, 30):
            c = n[y, x].astype(float); d = ((base - c) ** 2).sum(1); n[y, x] = base[int(np.argmin(d))]
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
assert np.array_equal(n[Y, 0:25], v10[Y, 0:25]), "lado esquerdo mudou"                      # C U I D + contorno D/A intocados
assert np.array_equal(n[Y, 31:47], v10[Y, 30:46]), "bloco D-O-! mudou"                        # só deslocado
assert len({tuple(c) for c in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| A do JP (exceto o canto do W):", int((n[40:46, 25:30] != jp[40:46, 10:15]).any(-1).sum()), "px ≠",
                           "| cores", len({tuple(c) for c in n.reshape(-1, 4)}))

# (a 1ª montagem 'v11' — com o resíduo do 'W' no canto — foi descartada antes de apresentar; arquivo mantido)
