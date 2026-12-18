#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v5 (29/11): V2 com (1) letras mais pretas e (2) contorno verde fino e compacto como o do 'WARNING!' do JP.
A V4 (hastes afinadas) foi REJEITADA pelo Mike: o desenho, a espessura, a altura e as proporções dos glifos da V2 ficam INTACTOS — nenhum
pixel muda de 'traço' para 'fundo' ou vice-versa; só os tons.
(1) Traço (linhas 40–45): núcleo (L<30) → preto do JP (7,14,1); verde-escuro (30≤L<55) → escuro do JP (17,38,0); verde-escuro claro (55≤L<85)
    → (24,53,0) — um nível mais preto; meio-tom (85≤L<120, o antisserrilhado) fica.
(2) Contorno: linhas 39 e 46 opacas só junto a traço (como no JP: verde (85,176,21)/(68,159,2)), translúcidas no resto (alfa 168/177 do JP);
    linha 47 translúcida como a do JP; margens laterais 1 px mais compactas (col 2 e 45 = borda translúcida; 0, 1, 46, 47 transparentes).
Fora da caixa do texto (linhas 39–47 × colunas 0–47) = V2 = JP do D2 (linha 38, vão, intacta)."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V2 = IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v5_contorno_29nov.png"
v2 = np.array(Image.open(V2).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v2.copy()
L = 0.299 * v2[..., 0] + 0.587 * v2[..., 1] + 0.114 * v2[..., 2]; op = v2[..., 3] >= 200
traco = op & (L < 85)                                                     # pixels de traço da V2 (a forma não muda)
for y in range(40, 46):
    for x in range(2, 46):
        if op[y, x]:
            if L[y, x] < 30: n[y, x] = (7, 14, 1, 255)
            elif L[y, x] < 55: n[y, x] = (17, 38, 0, 255)
            elif L[y, x] < 85: n[y, x] = (24, 53, 0, 255)
def perto(y, x):                                                          # há traço na linha vizinha (mesma coluna ou diagonal)?
    yy = 40 if y == 39 else 45
    return traco[yy, max(x - 1, 0):x + 2].any()
for x in range(3, 45):
    n[39, x] = (85, 176, 21, 234) if traco[40, x] else (107, 206, 37, 218) if perto(39, x) else (147, 232, 86, 168)
    n[46, x] = (68, 159, 2, 253) if traco[45, x] else (107, 206, 37, 218) if perto(46, x) else (139, 227, 79, 177)
    n[47, x] = (155, 231, 101, 155) if traco[45, x] else (205, 242, 177, 79)
for y in range(39, 48):                                                   # margens laterais compactas
    n[y, 2] = n[y, 45] = (172, 235, 127, 128) if 40 <= y <= 45 else (0, 0, 0, 0)
    for x in (0, 1, 46, 47): n[y, x] = (0, 0, 0, 0)
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
L2 = 0.299 * n[..., 0] + 0.587 * n[..., 1] + 0.114 * n[..., 2]
assert ((n[..., 3] >= 200) & (L2 < 85))[40:46, 3:45].sum() == traco[40:46, 3:45].sum(), "forma do traço mudou"
assert len({tuple(p) for p in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| px ≠ V2:", int((n != v2).any(-1).sum()), "| fora da caixa = JP:", bool((n[fora] == jp[fora]).all()))
