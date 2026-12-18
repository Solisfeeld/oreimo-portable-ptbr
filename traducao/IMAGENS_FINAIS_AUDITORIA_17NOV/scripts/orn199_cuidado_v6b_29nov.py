#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v6b (29/11): V4 (escolhida pelo Mike como base) + espaçamento + contorno verde mais fino.
Letras = V4 pixel a pixel (só deslocadas em bloco; nenhum glifo redesenhado, comprimido ou redimensionado).
ESPAÇAMENTO (critério óptico): pares haste-reta × haste-reta parecem apertados com 1 coluna verde — U–I e A–D; pares com diagonal/curva (D–A, D–O)
já têm ar. Há 2 px livres até o limite do lettering original (contorno do JP nas colunas 1 e 46): o bloco C-U anda 1 px à esquerda, o bloco D-O-! 1 px à
direita, I-D-A ficam → U–I e A–D ganham 1 coluna verde (cópia da coluna livre entre I e D); palavra centrada (eixo 23,5). (A 1ª tentativa, v6, pôs o
acréscimo em D–A e A–D e isolou o A — descartada antes de apresentar; arquivo mantido.)
CONTORNO: mesmo desenho e cores da V4, só mais fino/translúcido como o do JP: linha 47 alfa ×0,7 (máx. ≈ 158 como o JP), linha 39 alfa ×0,85,
colunas externas: x1 alfa ×0,5, x46 alfa ×0,6, x0 e x47 transparentes (limites do JP). Transições suaves preservadas (só escala de alfa).
Fora da caixa do texto (linhas 39–47 × colunas 0–47) = JP do D2."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V4 = IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v6b_espaco_contorno_29nov.png"
v4 = np.array(Image.open(V4).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v4.copy()
Y = slice(39, 48); NEUTRA = 17                                            # coluna verde livre entre I e D
cols = list(range(1, 15)) + [NEUTRA] + list(range(15, 30)) + [NEUTRA] + list(range(30, 47))   # +1 em U–I e em A–D
assert len(cols) == 48
box = v4[Y][:, cols].copy()                                               # nova caixa 0..47 a partir das colunas da V4
def esc(arr, f):
    a = arr[..., 3].astype(float) * f; arr[..., 3] = np.round(a).astype(np.uint8)
esc(box[47 - 39], 0.7); esc(box[39 - 39], 0.85)
esc(box[:, 1], 0.5); esc(box[:, 46], 0.6); box[:, 0] = 0; box[:, 47] = 0
box[box[..., 3] == 0] = 0
n[Y, 0:48] = box
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
L = lambda a: 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
tr4 = ((v4[40:46, :, 3] >= 200) & (L(v4[40:46].astype(float)) < 85))[:, :48]; tr6 = ((n[40:46, :, 3] >= 200) & (L(n[40:46].astype(float)) < 85))[:, :48]
assert tr4.sum() == tr6.sum(), "quantidade de traço mudou"
assert tr6[:, :2].sum() == 0 and tr6[:, 46:48].sum() == 0, "traço fora dos limites do lettering"
assert len({tuple(p) for p in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); c = np.where(tr6[:, :48].any(0))[0]
print(OUT.name, hashlib.md5(b).hexdigest(), "| traço px", int(tr6.sum()), "(V4", int(tr4.sum()), ") | colunas de traço", c.min(), "–", c.max(), "| eixo", (c.min() + c.max()) / 2,
      "| cores", len({tuple(p) for p in n.reshape(-1, 4)}))
