#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v9 (29/11): glifos da V4 INTACTOS (via V7 = V4 + acabamento de contorno escolhido) com o contorno entre letras
reduzido a 1 coluna compartilhada. A v8b (topos acrescentados, meios-tons externos cortados → letras em bloco) foi REJEITADA.
Método: cada letra = colunas da V7 do seu traço (L<85) + 1 coluna de borda de cada lado (o antisserrilhado/contorno da própria letra), em
TODAS as linhas da caixa (39–47: contorno superior, letra, contorno inferior e brilho). As letras são postas lado a lado de modo que a coluna
de borda direita de uma COINCIDA com a coluna de borda esquerda da seguinte → 1 coluna de contorno compartilhada entre traços vizinhos.
Na coluna compartilhada, cada pixel = MÉDIA dos dois pixels de borda (cor e alfa) — nunca soma, sem opacidade acumulada — aproximada à cor mais
próxima da paleta da própria imagem (limite de 256 cores do GIM).
Pontas: borda externa do C e do '!' + a coluna de brilho da V7 além delas. Altura, linha de base, desenho, contraformas, tons e
antisserrilhado = V4 (nenhum pixel de letra alterado). Palavra centrada no eixo do 'WARNING!' (23,5).
Fora da caixa do texto (linhas 39–47 × colunas 0–47) = JP do D2."""
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V7 = IF / "candidatas/d2/ORN199_main_CUIDADO_v7_contorno_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v9_espaco_compartilhado_29nov.png"
v7 = np.array(Image.open(V7).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA"))
Lf = lambda a: 0.299 * a[..., 0].astype(float) + 0.587 * a[..., 1] + 0.114 * a[..., 2]
tr = (v7[40:46, :48, 3] >= 200) & (Lf(v7[40:46, :48]) < 85); occ = tr.any(0)
grupos = []; x = 0
while x < 48:
    if occ[x]:
        a = x
        while x + 1 < 48 and occ[x + 1]: x += 1
        grupos.append((a, x))
    x += 1
assert len(grupos) == 8, grupos                                             # C U I D A D O !
Y = slice(39, 48)
spr = [v7[Y, a - 1:b + 2].astype(float) for a, b in grupos]                 # traço + 1 coluna de borda de cada lado, linhas 39–47
larg_traco = sum(b - a + 1 for a, b in grupos) + (len(grupos) - 1)          # 1 coluna compartilhada entre letras
x0 = int(round(23.5 - (larg_traco - 1) / 2))                                # 1ª coluna de traço
caixa = np.zeros((9, 48, 4)); peso = np.zeros((9, 48))
x = x0 - 1                                                                  # coluna de borda esquerda do C
pos = []
for (a, b), s in zip(grupos, spr):
    w = s.shape[1]; caixa[:, x:x + w] += s; peso[:, x:x + w] += 1; pos.append((x + 1, x + w - 2)); x += w - 1
caixa[peso > 0] /= peso[peso > 0][:, None]                                  # média onde as bordas coincidem (nunca soma)
esq, dir_ = pos[0][0] - 2, pos[-1][1] + 2                                   # colunas de brilho além das bordas externas (como na V7)
caixa[:, esq] = v7[Y, grupos[0][0] - 2]; caixa[:, dir_] = v7[Y, grupos[-1][1] + 2]
n = jp.copy(); box = np.round(caixa).astype(np.uint8); box[box[..., 3] == 0] = 0; n[Y, 0:48] = box
# paleta: os pixels médios das colunas compartilhadas são aproximados à cor mais próxima já existente na imagem (limite de 256 cores do GIM)
comp = np.zeros(n.shape[:2], bool)
for k in range(1, len(pos)): comp[39:48, pos[k][0] - 1] = True
pal = np.array(sorted({tuple(c) for c in n[~comp].reshape(-1, 4)}), float)
for y, xx in zip(*np.where(comp)):
    c = n[y, xx].astype(float)
    if c[3] == 0: continue
    d = ((pal[:, :3] - c[:3]) ** 2).sum(1) * (c[3] / 255) + (pal[:, 3] - c[3]) ** 2
    n[y, xx] = pal[int(np.argmin(d))]
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
# conferência: cada letra idêntica à V4/V7 nas suas colunas de traço
for (a, b), (p, q) in zip(grupos, pos):
    assert np.array_equal(n[40:46, p:q + 1], v7[40:46, a:b + 1]), "letra alterada"
assert len({tuple(c) for c in n.reshape(-1, 4)}) <= 256, len({tuple(c) for c in n.reshape(-1, 4)})
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes()
print(OUT.name, hashlib.md5(b).hexdigest(), "| traço x", pos[0][0], "–", pos[-1][1], "=", pos[-1][1] - pos[0][0] + 1, "px | contorno x", esq, "–", dir_, "| letras", pos,
      "| cores", len({tuple(c) for c in n.reshape(-1, 4)}))
