#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v3 (29/11): retoque tipográfico sobre a V2, na grade nativa, para o peso do 'WARNING!' do JP.
Diagnóstico (V2 × JP, linhas 40–45): a V2 NÃO tem mais tinta (escuridão 25,8 mil × 28,7 mil), mas espalha cada haste em núcleo + meio-tom
(102 px de meio-tom × 75; hastes lidas como 2 px), tem o topo fraco (linha 40) e a base pesada (linhas 45–46 mais escuras/opacas), '!' com 2 px
e a placa 1 coluna mais larga de cada lado.
v3: MESMAS posições, altura (linhas 40–45) e linha de base das letras da V2; hastes de 1 px no tom escuro do JP, meio-tom só nos cantos
(sem erosão automática: grade desenhada letra a letra); '!' de 1 px como o do JP; contorno (linhas 39/46/47, colunas 1/46) pela mesma regra
do JP (verde mais escuro junto ao traço, claro translúcido no resto), placa nas colunas 1–46 como o JP. Cores = amostras do JP.
Fora da caixa do texto (linhas 39–47 × colunas 0–47) = V2 = JP do D2, sem alteração (linha 38 incluída)."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V2 = IF / "candidatas/d2/ORN199_main_CUIDADO_v2_base_D2_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v3_peso_JP_29nov.png"
# letras desenhadas na grade nativa (linhas 40–45); x = coluna inicial = posição da letra na V2. '#' núcleo, '+'/':' meio-tom, '.' verde
LETRAS = [(3, ["." ":##:", ".#...", ".#...", ".#...", ".#...", ".:##:"]),           # C (haste x4)
          (10, ["#..#", "#..#", "#..#", "#..#", "#..#", ":##:"]),                    # U (hastes x10, x13)
          (16, ["#"] * 6),                                                          # I
          (19, ["###:", "#..#", "#..#", "#..#", "#..#", "###:"]),                    # D (hastes x19, x22)
          (24, ["..+:.", ".:##.", ".#.#.", ".#.#:", ".####", "#:..#"]),              # A (ápice x26–27, travessa na linha 44 como na V2)
          (31, ["###:", "#..#", "#..#", "#..#", "#..#", "###:"]),                    # D (hastes x31, x34)
          (37, [":##:", "#..#", "#..#", "#..#", "#..#", ":##:"]),                    # O (hastes x37, x40)
          (43, [":#", ":#", ":#", ":#", "..", ":#"])]                                # ! (haste x44, 1 px como o JP)
G = {y: ["."] * 44 for y in range(40, 46)}                                          # índice 0 = x2 … 43 = x45
for x0, linhas in LETRAS:
    for k, lin in enumerate(linhas):
        for i, c in enumerate(lin):
            G[40 + k][x0 + i - 2] = c
G = {y: "".join(v) for y, v in G.items()}
# cores amostradas do JP (moda de cada tom nas linhas 40–45 / contorno)
K, D, M, F = (17, 38, 0, 255), (46, 109, 1, 255), (58, 137, 1, 255), (90, 213, 1, 255)
COR = {"#": K, "+": D, ":": M, ".": F}
R39 = {"esc": (85, 176, 21, 234), "med": (107, 206, 37, 218), "cla": (147, 232, 86, 168)}
R46 = {"esc": (68, 159, 2, 253), "med": (107, 206, 37, 218), "cla": (139, 227, 79, 177)}
R47 = {"esc": (155, 231, 101, 155), "cla": (205, 242, 177, 79)}
v2 = np.array(Image.open(V2).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v2.copy()
assert all(len(s) == 44 for s in G.values()), {y: len(s) for y, s in G.items()}
n[39:48, 0:48] = 0                                                          # caixa do texto limpa (transparente) e redesenhada
for y, s in G.items():
    for i, c in enumerate(s):
        n[y, 2 + i] = COR[c]
def tom(c):
    return "esc" if c in "#+" else "med" if c == ":" else "cla"
for x in range(2, 46):
    n[39, x] = R39[tom(G[40][x - 2])]; t = tom(G[45][x - 2]); n[46, x] = R46[t]; n[47, x] = R47["esc" if t == "esc" else "cla"]
for y in range(39, 48):                                                     # bordas laterais da placa = colunas 1 e 46 do JP (mesma largura do JP)
    n[y, 1] = jp[y, 46]; n[y, 46] = jp[y, 46]
n[47, 1] = n[47, 46] = (0, 0, 0, 0)
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all() and (n[fora] == v2[fora]).all()
assert len({tuple(p) for p in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| px ≠ V2:", int((n != v2).any(-1).sum()), "| fora da caixa = JP:", bool((n[fora] == jp[fora]).all()))
