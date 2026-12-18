#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v4 (29/11): RETOQUE PONTUAL sobre a V2, na grade nativa, para o peso do 'WARNING!' do JP.
Diagnóstico (V2 × JP): a V2 não tem mais tinta no total, mas várias hastes são PARES escuros (núcleo + verde-escuro: U esquerda, as duas do O,
'!'), os topos de C/D/D têm 2 linhas escuras (40–41) e a sombra sob as letras (linha 46) é mais escura e opaca que a do JP → leitura mais grossa.
No JP cada haste = 1 px escuro com vizinho verde-médio. Retoque (lista explícita, sem erosão automática): o parceiro escuro de cada haste dupla
sobe UM nível (→ verde-médio do JP) e o núcleo fica no escuro do JP; topos duplos: a 2ª linha sobe um nível; miolo do A clareado; linha 46 nos
tons/opacidade do JP; colunas 0 e 47 (alfa ≤ 11) transparentes como no JP. Altura (linhas 40–45), posição, linha de base, espaços entre letras
e contraformas (C, D, A, O) preservados. Fora da caixa do texto = V2 = JP do D2.
(A v3 — letras redesenhadas finas e chapadas — foi DESCARTADA na avaliação interna: virou outra fonte, sem a textura do JP.)"""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V2 = IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"
K, D, M = (17, 38, 0, 255), (46, 109, 1, 255), (58, 137, 1, 255)          # tons do JP: núcleo, verde-escuro, verde-médio
ED = {  # (x, y): cor — cada entrada é um retoque deliberado
    # U: haste esquerda era par (x9 k/d + x10 k) → núcleo x10, x9 verde-médio
    **{(9, y): M for y in (41, 42, 43, 44)}, **{(10, y): K for y in (41, 42, 43, 44)},
    # O: hastes x37 e x40 eram pares com x36/x41 → núcleo nas hastes, parceiros verde-médio; cantos de baixo suavizados
    (36, 42): M, (36, 43): M, (36, 44): M, (37, 42): K, (37, 43): K,
    (41, 42): M, (41, 43): M, (41, 44): M, (40, 42): K, (40, 43): K, (37, 45): D, (40, 45): D,
    # '!': par x43/x44 → núcleo x44 (linhas 40–43 e ponto na 45), x43 verde-médio
    **{(44, y): K for y in (40, 41, 42, 43)}, **{(43, y): M for y in (40, 41, 42, 43, 45)},
    # C: topo duplo (linhas 40 e 41) → 2ª linha um nível acima
    (6, 41): M, (7, 41): M,
    # D (x19–22): topo duplo → 2ª linha clareada; parceiro externo da haste direita
    (20, 41): M, (21, 41): D, (23, 42): M, (23, 43): M,
    # A: miolo e parceiros escuros
    (26, 42): M, (28, 43): M, (24, 45): M,
    # D (x31–34): topo duplo e parceiros
    (30, 41): M, (32, 41): M, (33, 44): M,
}
JP46 = {"m": (68, 159, 2, 253), "g": (107, 206, 37, 218)}                    # sombra sob as letras no tom/opacidade do JP
v2 = np.array(Image.open(V2).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v2.copy()
for (x, y), c in ED.items():
    assert 39 <= y <= 47 and 0 <= x <= 47; n[y, x] = c
L = lambda p: 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]
for x in range(2, 46):
    p = v2[46, x]
    if p[3] >= 200 and L(p) < 120: n[46, x] = JP46["m"]
    elif p[3] >= 200 and L(p) < 165: n[46, x] = JP46["g"]
for y in range(39, 48):
    n[y, 0] = n[y, 47] = (0, 0, 0, 0)
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
assert len({tuple(p) for p in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| px ≠ V2:", int((n != v2).any(-1).sum()), "| retoques listados:", len(ED), "| fora da caixa = JP:", bool((n[fora] == jp[fora]).all()))
