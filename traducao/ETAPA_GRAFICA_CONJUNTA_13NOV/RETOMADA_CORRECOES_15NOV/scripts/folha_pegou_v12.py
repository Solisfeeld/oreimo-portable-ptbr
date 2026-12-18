#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" v12 (desenho-mestre único) — H28a: 1× (Get! JP × v10 × v11 × v12, 3 contextos);
H28b: ampliado 3×; H28c: palavra sem efeitos (ref. × v11 × mestre v12, mesma altura de letra); H28d: letras sem efeitos."""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
import pegou_v10 as v10  # noqa: E402

I = N / "_intermediarias"
CTX = [("D1", "CUT_ORN05", "verde/escuro"), ("D1", "CUT_ORN10", "verde/azul"), ("D2", "CUT_ORN113", "laranja/personagem")]
VERS = [("Get! JP", None), ("v10", I / "pegou_v10/final"), ("v11", I / "pegou_v11/ref5_c1.0"), ("NOVA v12", I / "pegou_v12/final")]
def img(p, d, k):
    if p is None: return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA")
    return Image.open(p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")

cel = []
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} · {ctx}", sobre(img(p, d, k))))
folha("H28a_Pegou_v12_nativo.png", "“Pegou!” v12 — resolução NATIVA 1× (avaliar primeiro)",
      ["Linhas: Get! JP · v10 · v11 · NOVA v12 (um único desenho-mestre: 118 × 44 px de letra nos três).",
       "v12: mesma faixa vertical do Get!; centro visual a ≤ 0,45 px do Get! (só translação de px inteiros)."],
      cel, 230, 128, ncol=3)
cel = []
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx} (3×)", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
folha("H28b_Pegou_v12_3x.png", "“Pegou!” — Get! JP × v10 × v11 × v12 nos 3 contextos (ampliado 3×)", "", cel, 400, 192, ncol=3)

# sem efeitos: camadas de letra (1×) da v11 (CUT_ORN05) e do mestre v12; referência reduzida à MESMA ALTURA de letra da v12
z = np.load(I / "pegou_v12/final/camadas_letra.npz")
def recorta(c): ys, xs = np.where(c > 0.02); return c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
m12 = recorta(z["k5"])
import refazer_pegou as rp, ornamentos as orn, pegou_v9 as v9, pegou_v11 as v11  # noqa: E402
est = orn.estilo_get(5, None)
v9.GLIFOS.update(v9._extrai()); al, ox, oy, _ = v10.o_novo()
v11.O_NOVO, v11.COND, v11.MODO = (al, ox, oy), 1.0, "ref5"; rp.ALARGA = (7, 7)
m11 = recorta(v11.camada_v11(est, 1.0, 24, 0.85, 2.0)[0])
a = np.array(Image.open(v10.REF5).convert("RGB")).astype(np.float32)
nuc = ((a[..., 1] - a[..., 0] > 25) & (a[..., 1] - a[..., 2] > 35)).astype(np.uint8)
ref = np.where(cv2.dilate(nuc, np.ones((3, 3), np.uint8)) > 0, np.clip((235 - a[..., 2]) / 190, 0, 1), 0).astype(np.float32)
ref = recorta(ref)
refH = cv2.resize(ref, (int(round(ref.shape[1] * m12.shape[0] / ref.shape[0])), m12.shape[0]), interpolation=cv2.INTER_AREA)
def dim(c): b = c >= 0.5; return f"{np.ptp(b.any(0).nonzero()[0]) + 1} × {np.ptp(b.any(1).nonzero()[0]) + 1}"
def mz(x, z_): x = np.pad(np.clip(x, 0, 1), 2); return Image.fromarray((x * 255).astype(np.uint8)).resize((x.shape[1] * z_, x.shape[0] * z_), Image.NEAREST).convert("RGB")
pal = [(f"sua referência na MESMA altura — {dim(refH)} px (não cabe: o quadro tem 128)", mz(refH, 5)),
       (f"v11 — {dim(m11)} px (proporção da ref., palavra pequena)", mz(m11, 5)),
       (f"NOVA v12 (mestre) — {dim(m12)} px: mesmas letras, mais estreitas (hastes quase mantidas)", mz(m12, 5))]
folha("H28c_Pegou_v12_palavra_sem_efeitos.png", "Palavra sem efeitos (1× ampliado 5×): referência × v11 × mestre v12", "", pal,
      max(c[1].width for c in pal), max(c[1].height for c in pal), ncol=1)

def letras(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.3).astype(np.uint8), 8)
    comps = sorted([i for i in range(1, n) if st[i, 4] > 4], key=lambda i: st[i, 0])
    out = []
    for i in comps:
        c = (st[i, 0], st[i, 0] + st[i, 2])
        if out and c[0] < out[-1][1] - 1: out[-1] = (min(out[-1][0], c[0]), max(out[-1][1], c[1]))
        else: out.append(c)
    if len(out) == 5:   # e e g encostados (referência): separa pela coluna de menor massa
        x0, x1 = out[1]; col = m[:, x0:x1].sum(0); meio = x0 + int(np.argmin(col[len(col) // 3: 2 * len(col) // 3]) + len(col) // 3)
        out = [out[0], (x0, meio), (meio, x1)] + out[2:]
    return dict(zip("Pegou!", out))
L = [letras(refH), letras(m11), letras(m12)]
# v11 tem altura menor: amplia para a mesma altura de letra só NESTA folha (comparar forma), indicado no rótulo
f11 = m12.shape[0] / m11.shape[0]
cel = []
for ch in "Pegou!":
    for nome, m, Lx, esc in (("sua ref. (44 px)", refH, L[0], 1), ("v11 (ampliada p/ 44 px)", m11, L[1], f11), ("v12 mestre (44 px)", m12, L[2], 1)):
        x0, x1 = Lx[ch]; r = m[:, x0:x1]
        if esc != 1: r = cv2.resize(r, (int(round(r.shape[1] * esc)), m12.shape[0]), interpolation=cv2.INTER_LINEAR)
        cel.append((f"“{ch}” {nome}", mz(r, 6)))
folha("H28d_Pegou_v12_letras.png", "Letras sem efeitos (mesma altura, 6×)",
      ["Col.: sua referência · v11 · v12. A v12 é a mesma letra, mais estreita:",
       "hastes quase iguais, miolos mais estreitos; alturas relativas da referência."], cel,
      max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=3)
print("ok")
