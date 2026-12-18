#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" v9 (lettering do desenho do Mike no Figma) — H25a: 1× nativo (JP × v4 × v9); H25b: 3× com o desenho
do Figma; H25c: letras sem efeitos (Figma × v4 × v9, 6×); H25d: u, e, g, ! e o do v9 × Figma, lado a lado (8×)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
import refazer_pegou as rp, ornamentos as o, pegou_v9 as pv  # noqa: E402
CTX = [("D1", "CUT_ORN05", "verde/escuro"), ("D1", "CUT_ORN10", "verde/azul"), ("D2", "CUT_ORN113", "laranja/personagem")]
VERS = [("JP Get!", None), ("v4 preservada", "V4"), ("NOVA v9 (desenho do Figma)", N / "_intermediarias/pegou_v9/figma_a95")]
def img(p, d, k):
    if p is None: return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA")
    if p == "V4": return Image.open(N / "recursos/pegou_v4" / d.lower() / f"{k}.png").convert("RGBA")
    return Image.open(p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")
figma = Image.open(E / "_trabalho/pegou_v5/ref4_figma_mike.png").convert("RGB").crop((0, 20, 400, 150))
cel = []
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot.split(' (')[0]} · {ctx}", sobre(img(p, d, k))))
folha("H25a_Pegou_v9_nativo.png", "“Pegou!” v9 — resolução NATIVA do PSP (1×): JP × v4 × NOVA (avaliar primeiro)",
      ["NOVA: P, e, g, u e ! = os contornos do SEU desenho do Figma; “o” construído a partir do seu “u” (mesmas hastes, curva e miolo);",
       "espaçamento do seu desenho; área +7 px/lado e altura 95 % do “Get!” → compressão 86 % (letras já estreitas por desenho). Efeitos do jogo."],
      cel, 230, 128, ncol=3)
cel = [("seu desenho no Figma (só referência)", figma)]
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx}", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
folha("H25b_Pegou_v9_3x.png", "“Pegou!” v9 — seu desenho × JP × v4 × NOVA nos 3 contextos (3×)", "", cel, 400, 192, ncol=3)
est = o.estilo_get(5, None)
rp.FONTE_SEL, rp.ALARGA, rp.ALTURA = "nunito", (0, 0), 1.0
cl_v4, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0)
pal_orig = rp.palavra; rp.palavra = pv.palavra_figma; rp.ALARGA, rp.ALTURA = (7, 7), 0.95
cl_v9, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0); rp.palavra = pal_orig
G = pv._extrai()
def mz(a, z): a = np.pad(np.clip(a, 0, 1), 2); return Image.fromarray((a * 255).astype(np.uint8)).resize((a.shape[1] * z, a.shape[0] * z), Image.NEAREST).convert("RGB")
a = np.array(figma.convert("RGB")).astype(float)
cel = [("seu desenho — preenchimento verde (extraído, 2×)", mz(np.clip((235 - a[..., 2]) / 190, 0, 1) * ((a[..., 1] - a[..., 0]) > 10), 2)),
       ("v4 — letras sem efeitos (6×)", mz(cl_v4[70:126], 6)), ("NOVA v9 — letras sem efeitos (6×)", mz(cl_v9[70:126], 6))]
folha("H25c_Pegou_v9_letras.png", "“Pegou!” — desenho das letras sem contorno nem sombra", "Em 1× (CUT_ORN05) e ampliado; o seu desenho como referência.", cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=1)
# detalhe: cada letra do v9 (1× do jogo, 10×) ao lado da letra do seu desenho (fonte, 2×)
m = cl_v9 > 0.3
import cv2
n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
comps = sorted([i for i in range(1, n) if st[i, 4] > 8], key=lambda i: st[i, 0])
nomes = ["P", "e", "g", "o", "u", "!", "!"]
cel = []
for nome in ("u", "e", "g", "o", "!"):
    idx = [c for c, nm in zip(comps, nomes) if nm == nome]
    x0 = min(st[i, 0] for i in idx); y0 = min(st[i, 1] for i in idx); x1 = max(st[i, 0] + st[i, 2] for i in idx); y1 = max(st[i, 1] + st[i, 3] for i in idx)
    cel.append((f"“{nome}” v9 no jogo (1×, ampliado 10×)", mz(cl_v9[y0 - 1:y1 + 1, x0 - 1:x1 + 1], 10)))
    src = G["u" if nome == "o" else nome][0]
    cel.append((f"“{nome}” do seu desenho" + (" (o “o” vem deste “u”)" if nome == "o" else ""), mz(src, 4)))
folha("H25d_Pegou_v9_u_e_g_o_exclamacao.png", "“u”, “e”, “g”, “o” e “!”: no jogo (1×, 10×) × no seu desenho (4×)", "", cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=2)
