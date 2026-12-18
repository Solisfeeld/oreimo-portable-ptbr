#!/usr/bin/env python3
"""ORN199 D2 'CUIDADO!' — candidata v8b (29/11): glifos da V4 na altura do 'WARNING!' + contorno verde COMPOSTO sobre a união das letras.
ALTURA: 'WARNING!' e V4/V7 ocupam nominalmente as linhas 40–45, mas na linha 40 o JP tem 21 px de núcleo e a V4 só 4 (meio-tom) → a V4 lê 5 px.
  v8: cada letra da V4 recebe o topo real na linha 40 (mesmo tom de núcleo da V4); hastes, contraformas, base (linha 45) e peso = V4.
COMPOSIÇÃO: (1) glifos = colunas de traço da V4 (L<85) com suas contraformas internas, recortados SEM os meios-tons externos;
  (2) postos na grade com exatamente 1 px entre letras vizinhas (borda compartilhada), palavra centrada no eixo do 'WARNING!';
  (3) contorno gerado UMA vez sobre a união das máscaras: anel de distância 1 (borda) + anel de distância 2 abaixo/aos lados (brilho
  translúcido), cores e alfa tirados do próprio 'WARNING!' do JP por classe (linha 39 / miolo / linha 46 / linha 47 / laterais) e pelo
  nº de pixels de letra vizinhos. Nenhuma borda por letra; nada somado.
Fora da caixa do texto (linhas 39–47 × colunas 0–47) = JP do D2 (vão, linha 38, intacto)."""
import hashlib
from collections import defaultdict
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
V4 = IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"; JPP = R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"
OUT = IF / "candidatas/d2/ORN199_main_CUIDADO_v8b_altura_contorno_29nov.png"
v4 = np.array(Image.open(V4).convert("RGBA")); jp = np.array(Image.open(JPP).convert("RGBA"))
Lf = lambda a: 0.299 * a[..., 0].astype(float) + 0.587 * a[..., 1] + 0.114 * a[..., 2]
K4 = tuple(int(c) for c in v4[41, 4])                                       # tom de núcleo da V4 (haste do C)
# --- 1. glifos da V4 (colunas de traço) + topo na linha 40
GL = [("C", 4, 7), ("U", 10, 13), ("I", 16, 16), ("D", 19, 22), ("A", 25, 28), ("D", 31, 34), ("O", 37, 40), ("!", 44, 44)]
TOPO = {  # (letra, coluna relativa): tom na linha 40 — só o que forma o topo real da letra
    0: {0: "m", 1: "K", 2: "K", 3: "d"}, 1: {0: "K", 3: "K"}, 2: {0: "K"}, 3: {0: "K", 1: "K", 2: "K", 3: "m"},
    4: {1: "K", 2: "k"}, 5: {0: "K", 1: "K", 2: "K", 3: "m"}, 6: {0: "m", 1: "K", 2: "K", 3: "m"}, 7: {0: "K"}}
TOM = {"K": K4, "k": tuple(int(c) for c in v4[45, 4]), "d": tuple(int(c) for c in v4[45, 13]), "m": tuple(int(c) for c in v4[41, 9])}
glifos = []
for i, (nome, a, b) in enumerate(GL):
    s = v4[40:46, a:b + 1].copy()
    for c, t in TOPO[i].items(): s[0, c] = TOM[t]
    if i == 0: s[1, 1] = TOM["m"]                                             # C: o topo antigo (linha 41) vira canto interno
    glifos.append((nome, s))
# --- 2. posição: 1 px entre letras, centrado no eixo do 'WARNING!' (23,5)
larg = sum(s.shape[1] for _, s in glifos) + (len(glifos) - 1); x0 = int(round(23.5 - (larg - 1) / 2 - 0.01))
n = jp.copy(); n[39:48, 0:48] = 0
mask = np.zeros(n.shape[:2], bool); x = x0; pos = []
for nome, s in glifos:
    w = s.shape[1]; n[40:46, x:x + w] = s; pos.append((nome, x, x + w - 1))
    m = (s[..., 3] >= 200) & (Lf(s) < 85); mask[40:46, x:x + w] |= m; x += w + 1
# contraformas/meios-tons internos dos glifos (já copiados) não são contorno
interno = np.zeros_like(mask)
for nome, a, b in pos: interno[40:46, a:b + 1] = True
# --- 3. contorno sobre a união das máscaras, com cores do JP por classe (a 1ª montagem 'v8' misturava classes — descartada, arquivo mantido)
def classe(msk, y, x):
    d1 = msk[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2].any(); n8 = int(min(msk[max(y - 1, 0):y + 2, max(x - 1, 0):x + 2].sum(), 4))
    if 40 <= y <= 45:
        if d1:
            esq = msk[max(y - 1, 0):y + 2, max(x - 1, 0):x].any(); dir_ = msk[max(y - 1, 0):y + 2, x + 1:x + 2].any()
            return ("entre" if (esq and dir_) else "lado", n8)
        return ("longe", 0) if msk[40:46, max(x - 2, 0):x + 3].any() else None
    if y in (39, 46):
        viz = msk[40 if y == 39 else 45, max(x - 1, 0):x + 2]; nome = "topo" if y == 39 else "base"
        if viz.any(): return (nome, int(viz.sum()))
        return (nome + "_longe", 0) if msk[40 if y == 39 else 45, max(x - 2, 0):x + 3].any() else None
    if y == 47:
        return ("brilho", int(msk[45, max(x - 1, 0):x + 2].sum())) if msk[45, max(x - 2, 0):x + 3].any() else None
    return None
jm = (jp[..., 3] >= 200) & (Lf(jp) < 85); jm[:40] = False; jm[46:] = False; jm[:, 48:] = False
amostra = defaultdict(list)
for y in range(39, 48):
    for xx in range(0, 48):
        if jm[y, xx]: continue
        k = classe(jm, y, xx)
        if k: amostra[k].append(jp[y, xx].astype(float)); amostra[(k[0], None)].append(jp[y, xx].astype(float))
cor = {k: tuple(int(round(c)) for c in np.mean(v, 0)) for k, v in amostra.items()}
usados = defaultdict(int)
for y in range(39, 48):
    for xx in range(0, 48):
        if mask[y, xx] or (interno[y, xx] and 40 <= y <= 45): continue
        k = classe(mask, y, xx)
        if not k: continue
        c = cor.get(k) or cor[(k[0], None)]
        n[y, xx] = c; usados[k[0]] += 1
fora = np.ones(n.shape[:2], bool); fora[39:48, 0:48] = False; assert (n[fora] == jp[fora]).all()
assert len({tuple(p) for p in n.reshape(-1, 4)}) <= 256
if OUT.exists():
    assert np.array_equal(np.array(Image.open(OUT).convert("RGBA")), n), "já existe com outro conteúdo"
else:
    Image.fromarray(n, "RGBA").save(OUT); OUT.chmod(0o444)
b = OUT.read_bytes(); print(OUT.name, hashlib.md5(b).hexdigest(), "| largura da palavra", larg, "px, x", x0, "–", x0 + larg - 1, "| posições", pos)
print("cores JP por classe:", {f"{k[0]}{k[1]}": v for k, v in sorted(cor.items(), key=str)}); print("px de contorno por classe:", dict(usados))
