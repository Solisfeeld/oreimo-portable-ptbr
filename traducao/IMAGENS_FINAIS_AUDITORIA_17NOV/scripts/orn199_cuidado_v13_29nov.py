#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — v13 (29/11): V12 centralizada. Bloco inteiro do lettering (linhas 39–47, letras + contorno) deslocado 1 px à
ESQUERDA, sem nenhuma outra mudança (cópia de pixels; sem interpolação; sem deslocamento vertical).
Medição: eixo do triângulo = coluna 24,0 (todas as linhas opacas; ápice x24; base opaca x4–44); 'WARNING!': letras 23,5, contorno 24,0,
centróide do preto 23,54. V12 (35 px de letras, largura ímpar): extensão das letras 24,0 mas centróide do preto 24,62 (lado direito pesado:
D, O, '!') → aparência deslocada à direita. Com 35 px não há centro exato; das duas posições na grade nativa, −1 px dá centróide 23,62
(≈ WARNING! 23,54; 0,38 do eixo do triângulo) contra 24,62 (0,62) → escolhida −1 px. Fora da caixa do texto = JP."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V12 = IF / "candidatas/d2/ORN199_main_CUIDADO_v12_A_pe_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v13_centralizada_29nov.png"
v12 = np.array(Image.open(V12).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA")); n = v12.copy()
Y = slice(39, 48); DX = -1
assert (v12[Y, 0, 3] == 0).all(), "coluna 0 não está vazia"
n[Y, 0:47] = v12[Y, 1:48]; n[Y, 47] = 0
assert np.array_equal(n[Y, 0:47], v12[Y, 1:48])                             # deslocamento puro
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
assert {tuple(c) for c in n.reshape(-1, 4)} <= {tuple(c) for c in v12.reshape(-1, 4)} | {(0, 0, 0, 0)}
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| deslocamento", DX, "px")
