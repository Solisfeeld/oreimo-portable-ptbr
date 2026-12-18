#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v7 (29/11): letras E espaçamento da V4 (escolhida pelo Mike) + contorno verde mais fino, no nível do JP.
ESPAÇAMENTO — testado e NÃO aplicado: até o limite do lettering original (contorno do JP nas colunas 1 e 46) há só 2 px livres; com eles só 2 dos 7
pares ganham +1 px e o ritmo quebra (v6: +1 em D–A e A–D → A isolado; v6b: +1 em U–I e A–D, critério óptico haste-reta → 'CU I DA DO!').
Espaçar por igual exigiria +5–6 px (passar do limite ou comprimir letras — vetado). Conforme o pedido ('se não conseguir melhorar a V4,
preserve-a'), o espaçamento da V4 fica. Arquivos v6/v6b mantidos como evidência.
CONTORNO: mesmas cores e transições da V4; só a opacidade das faixas externas é reduzida até a SOMA de opacidade do contorno do JP na mesma faixa
(fator = min(1, JP/V4) por faixa: linha 39, linha 46, linha 47, par de colunas da esquerda (1–2) e da direita (45–46)). Nenhum pixel de traço muda.
Fora da caixa do texto (linhas 39–47 × colunas 0–47) = JP do D2."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V4 = IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v7_contorno_29nov.png"
v4 = np.array(Image.open(V4).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v4.copy()
FAIXAS = {"linha 39": (np.s_[39, 0:48]), "linha 46": (np.s_[46, 0:48]), "linha 47": (np.s_[47, 0:48]),
          "colunas 1–2": (np.s_[40:46, 1:3]), "colunas 45–46": (np.s_[40:46, 45:47])}
rel = {}
for nome, s in FAIXAS.items():
    a4 = v4[s][..., 3].astype(float).sum(); aj = jp[s][..., 3].astype(float).sum(); f = min(1.0, aj / a4) if a4 else 1.0
    blk = n[s].copy(); blk[..., 3] = np.round(blk[..., 3].astype(float) * f).astype(np.uint8); n[s] = blk
    rel[nome] = (round(a4 / 255, 1), round(aj / 255, 1), round(f, 3))
cx = n[39:48, 0:48]; cx[cx[..., 3] == 0] = 0                          # só na caixa do texto
L = lambda a: 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
tr = lambda a: ((a[40:46, :48, 3] >= 200) & (L(a[40:46, :48].astype(float)) < 85))
assert (tr(n) == tr(v4)).all(), "traço mudou"
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
assert len({tuple(p) for p in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| cores", len({tuple(p) for p in n.reshape(-1, 4)}))
for k, v in rel.items(): print(f"  {k}: opacidade V4 {v[0]} · JP {v[1]} · fator {v[2]}")
