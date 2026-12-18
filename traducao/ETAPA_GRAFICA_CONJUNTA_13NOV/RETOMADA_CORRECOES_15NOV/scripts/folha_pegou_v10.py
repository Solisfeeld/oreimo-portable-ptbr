#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" v10 (só o "o" refeito pela ref5 do Mike) — H26a: 1× (ref nova × v9 atual × v10 corrigida, 3 contextos);
H26b: ampliado 3×; H26c: e, g, o, u, ! sem efeitos (ref nova × v9 × v10, ampliados)."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
import refazer_pegou as rp, ornamentos as orn, pegou_v9 as v9, pegou_v10 as v10  # noqa: E402

CTX = [("D1", "CUT_ORN05", "verde/escuro"), ("D1", "CUT_ORN10", "verde/azul"), ("D2", "CUT_ORN113", "laranja/personagem")]
VERS = [("ATUAL v9", N / "_intermediarias/pegou_v9/figma_a95"), ("CORRIGIDA v10 (novo “o”)", N / "_intermediarias/pegou_v10/final")]
REF = Image.open(v10.REF5).convert("RGB")
def img(p, d, k): return Image.open(p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")
def caixa(im, w, h, cor=(60, 60, 70)):
    c = Image.new("RGB", (w, h), cor); c.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return c

# H26a — 1×
cel = [("REFERÊNCIA NOVA (sua, 1×)", caixa(REF, 230, 128)), ("", caixa(Image.new("RGB", (1, 1), (60, 60, 70)), 230, 128)),
       ("", caixa(Image.new("RGB", (1, 1), (60, 60, 70)), 230, 128))]
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot.split(' (')[0]} · {ctx}", sobre(img(p, d, k))))
folha("H26a_Pegou_v10_nativo.png", "“Pegou!” v10 (novo “o”) — resolução NATIVA 1×",
      ["Linha 1: sua referência nova. Linha 2: candidata atual (v9). Linha 3: corrigida (v10).",
       "Fora do “o”, a v10 é idêntica à v9 pixel a pixel (P, e, g, u, !, efeitos, fundo)."],
      cel, 230, 128, ncol=3)

# H26b — 3×
cel = [("REFERÊNCIA NOVA (2×)", caixa(REF.resize((420, 148), Image.NEAREST), 420, 192))]
cel += [("", caixa(Image.new("RGB", (1, 1)), 420, 192, (40, 40, 48)))] * 2
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx} (3×)", caixa(sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST), 420, 192)))
folha("H26b_Pegou_v10_3x.png", "“Pegou!” — referência nova × v9 × v10 nos 3 contextos (ampliado)", "", cel, 420, 192, ncol=3)

# H26c — letras sem efeitos
est = orn.estilo_get(5, None)
rp.FONTE_SEL, rp.ALARGA, rp.ALTURA = "nunito", (7, 7), 0.95
v9.GLIFOS.update(v9._extrai())
rp.palavra = v9.palavra_figma
cl9, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0)
al, ox, oy, _ = v10.o_novo()
v10.O_V9, v10.O_NOVO = v9.GLIFOS["o"], (al, ox, oy)
rp.palavra = lambda e, c, g: v10.palavra_v10(v10.ESPACO_V9, c, g)
cl10, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0)

a = np.array(REF).astype(np.float32)
nuc = ((a[..., 1] - a[..., 0] > 25) & (a[..., 1] - a[..., 2] > 35)).astype(np.uint8)
zona = cv2.dilate(nuc, np.ones((3, 3), np.uint8)) > 0
ref_al = np.where(zona, np.clip((235 - a[..., 2]) / 190, 0, 1), 0)

def mz(x, z): x = np.pad(np.clip(x, 0, 1), 2); return Image.fromarray((x * 255).astype(np.uint8)).resize((x.shape[1] * z, x.shape[0] * z), Image.NEAREST).convert("RGB")
def letras(m, nomes):
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.3).astype(np.uint8), 8)
    comps = sorted([i for i in range(1, n) if st[i, 4] > 8], key=lambda i: st[i, 0])
    out = {}
    for c, nm in zip(comps, nomes):
        x0, y0, w, h = st[c, :4]
        b = out.get(nm)
        out[nm] = (x0, y0, x0 + w, y0 + h) if b is None else (min(b[0], x0), min(b[1], y0), max(b[2], x0 + w), max(b[3], y0 + h))
    return out
L9 = letras(cl9, ["P", "e", "g", "o", "u", "!", "!"]); L10 = letras(cl10, ["P", "e", "g", "o", "u", "!", "!"])
LR = letras(ref_al, ["P", "eg", "o", "u", "!", "!"])
cel = []
# palavra inteira primeiro (1×, ampliada 6×), depois letra a letra
cel += [("v9 atual — palavra sem efeitos (6×)", mz(cl9[70:126, 0:128], 6)), ("v10 corrigida — palavra sem efeitos (6×)", mz(cl10[70:126, 0:128], 6))]
folha_pal = cel
cel = []
for nome in ("e", "g", "o", "u", "!"):
    rn = "eg" if nome in ("e", "g") else nome
    x0, y0, x1, y1 = LR[rn]
    r = ref_al[y0 - 1:y1 + 1, x0 - 1:x1 + 1]
    if rn == "eg":   # e e g se tocam na ref: separa pela coluna de menor massa
        col = r[: r.shape[0] // 2].sum(0); meio = int(np.argmin(col[len(col) // 3: 2 * len(col) // 3]) + len(col) // 3)
        r = r[:, :meio + 1] if nome == "e" else r[:, meio:]
    cel.append((f"“{nome}” ref. nova (5×)", mz(r, 5)))
    for rot, Lx, cl in (("v9", L9, cl9), ("v10", L10, cl10)):
        x0, y0, x1, y1 = Lx[nome]
        cel.append((f"“{nome}” {rot} no jogo (1× → 10×)", mz(cl[y0 - 1:y1 + 1, x0 - 1:x1 + 1], 10)))
W = max(c[1].width for c in cel + folha_pal); Hh = max(c[1].height for c in cel)
folha("H26c_Pegou_v10_letras.png", "Letras sem efeitos: e, g, o, u, !",
      ["Col. 1: sua referência nova (5×). Col. 2: v9 atual no jogo (1× → 10×).", "Col. 3: v10 corrigida (1× → 10×). Só o “o” muda."],
      cel, max(c[1].width for c in cel), Hh, ncol=3)
folha("H26d_Pegou_v10_palavra_sem_efeitos.png", "“Pegou!” — palavra inteira sem efeitos: v9 × v10 (1× ampliado 6×)", "", folha_pal,
      max(c[1].width for c in folha_pal), max(c[1].height for c in folha_pal), ncol=1)
print("ok")
