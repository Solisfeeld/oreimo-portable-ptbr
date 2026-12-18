#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" v11 — H27a: 1× (Get! JP × v10 atual × v11 nova, 3 contextos); H27b: ampliado 3×;
H27c: letras sem efeitos P, e, g, o, u, ! (sua ref. reduzida ao mesmo tamanho × v10 × v11, 1× ampliado 10×)."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
import refazer_pegou as rp, ornamentos as orn, pegou_v9 as v9, pegou_v10 as v10, pegou_v11 as v11  # noqa: E402

CTX = [("D1", "CUT_ORN05", "verde/escuro"), ("D1", "CUT_ORN10", "verde/azul"), ("D2", "CUT_ORN113", "laranja/personagem")]
VERS = [("Get! JP original", None), ("ATUAL v10", N / "_intermediarias/pegou_v10/final"), ("NOVA v11", N / "_intermediarias/pegou_v11/ref5_c1.0")]
def img(p, d, k):
    if p is None: return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA")
    return Image.open(p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")

cel = []
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} · {ctx}", sobre(img(p, d, k))))
folha("H27a_Pegou_v11_nativo.png", "“Pegou!” v11 — resolução NATIVA 1× (avaliar primeiro)",
      ["Linha 1: Get! JP. Linha 2: atual (v10). Linha 3: nova (v11): todas as letras na medida da sua referência,",
       "sem compressão horizontal; centro visual igual ao do Get! de cada cut-in."],
      cel, 230, 128, ncol=3)
cel = []
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx} (3×)", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
folha("H27b_Pegou_v11_3x.png", "“Pegou!” — Get! JP × v10 × v11 nos 3 contextos (ampliado 3×)", "", cel, 400, 192, ncol=3)

# letras sem efeitos (D1 CUT_ORN05)
est = orn.estilo_get(5, None)
v9.GLIFOS.update(v9._extrai())
al, ox, oy, _ = v10.o_novo()
rp.FONTE_SEL, rp.ALARGA, rp.ALTURA = "nunito", (7, 7), 0.95
v10.O_V9, v10.O_NOVO = v9.GLIFOS["o"], (al, ox, oy)
rp.palavra = lambda e, c, g: v10.palavra_v10(0, c, g)
cl10, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0)
v11.O_NOVO, v11.COND, v11.MODO = (al, ox, oy), 1.0, "ref5"
cl11, _, _ = v11.camada_v11(est, 1.0, 24, 0.85, 2.0)
a = np.array(Image.open(v10.REF5).convert("RGB")).astype(np.float32)
nuc = ((a[..., 1] - a[..., 0] > 25) & (a[..., 1] - a[..., 2] > 35)).astype(np.uint8)
ref = np.where(cv2.dilate(nuc, np.ones((3, 3), np.uint8)) > 0, np.clip((235 - a[..., 2]) / 190, 0, 1), 0).astype(np.float32)
ys, xs = np.where(ref > 0.02); ref = ref[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
ys, xs = np.where(cl11 > 0.02); larg11 = xs.max() + 1 - xs.min()
refs = cv2.resize(ref, (larg11, int(round(ref.shape[0] * larg11 / ref.shape[1]))), interpolation=cv2.INTER_AREA)

def mz(x, z): x = np.pad(np.clip(x, 0, 1), 2); return Image.fromarray((x * 255).astype(np.uint8)).resize((x.shape[1] * z, x.shape[0] * z), Image.NEAREST).convert("RGB")
def letras(m):
    """caixas de P, e, g, o, u, ! (componentes da máscara, da esquerda para a direita; o ponto do ! junta-se à haste)"""
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.3).astype(np.uint8), 8)
    comps = sorted([i for i in range(1, n) if st[i, 4] > 4], key=lambda i: st[i, 0])
    cx = [(st[i, 0], st[i, 0] + st[i, 2], st[i, 1], st[i, 1] + st[i, 3]) for i in comps]
    out = []
    for c in cx:
        if out and c[0] < out[-1][1] - 1:      # sobrepõe na horizontal → mesma letra (ponto do !)
            o_ = out[-1]; out[-1] = (min(o_[0], c[0]), max(o_[1], c[1]), min(o_[2], c[2]), max(o_[3], c[3]))
        else:
            out.append(c)
    return dict(zip("Pegou!", out))
def corta(m, b, alt): x0, x1, y0, y1 = b; return m[alt[0]:alt[1], x0:x1]
L10, L11 = letras(cl10), letras(cl11)
# a ref tem e e g encostados: separa pela coluna de menor massa entre eles
Lr = letras(refs)
if len(Lr) < 6:
    n, lab, st, _ = cv2.connectedComponentsWithStats((refs > 0.3).astype(np.uint8), 8)
    comps = sorted([i for i in range(1, n) if st[i, 4] > 4], key=lambda i: st[i, 0])
    x0, x1 = st[comps[1], 0], st[comps[1], 0] + st[comps[1], 2]
    col = refs[:, x0:x1].sum(0); meio = x0 + int(np.argmin(col[len(col) // 3: 2 * len(col) // 3]) + len(col) // 3)
    caixas = [(st[comps[0], 0], st[comps[0], 0] + st[comps[0], 2])] + [(x0, meio), (meio, x1)] + \
             [(st[i, 0], st[i, 0] + st[i, 2]) for i in comps[2:5]]
    Lr = {ch: (a_, b_, 0, refs.shape[0]) for ch, (a_, b_) in zip("Pegou!", caixas)}
def faixa(m): ys = np.where(m.max(1) > 0.02)[0]; return max(0, ys.min() - 1), ys.max() + 2
cel = []
for ch in "Pegou!":
    cel.append((f"“{ch}” sua referência (10×)", mz(corta(refs, Lr[ch], faixa(refs)), 10)))
    cel.append((f"“{ch}” v10 atual (10×)", mz(corta(cl10, L10[ch], faixa(cl10)), 10)))
    cel.append((f"“{ch}” v11 nova (10×)", mz(corta(cl11, L11[ch], faixa(cl11)), 10)))
W = max(c[1].width for c in cel); H = max(c[1].height for c in cel)
folha("H27c_Pegou_v11_letras.png", "Letras sem efeitos: P, e, g, o, u, ! — referência × v10 × v11",
      ["Mesma escala vertical por linha (faixa da palavra inteira): dá para ver altura, linha de base e descendente.",
       "Col. 1: sua referência reduzida à largura da v11. Col. 2: v10. Col. 3: v11."], cel, W, H, ncol=3)
pal = [("sua referência reduzida (6×)", mz(refs, 6)), ("ATUAL v10 — palavra sem efeitos (6×)", mz(cl10[74:126], 6)),
       ("NOVA v11 — palavra sem efeitos (6×)", mz(cl11[78:124], 6))]
folha("H27d_Pegou_v11_palavra.png", "Palavra inteira sem efeitos: referência × v10 × v11", "", pal,
      max(c[1].width for c in pal), max(c[1].height for c in pal), ncol=1)
print("ok")
