#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" v13 — H29a: 1× (Get! JP × v12 × v13, 3 contextos); H29b: ampliado 3×;
H29c: palavra sem efeitos v12 × v13 (1× ampliado 6×), para ver a distribuição entre as letras."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
I = N / "_intermediarias"
CTX = [("D1", "CUT_ORN05", "verde/escuro"), ("D1", "CUT_ORN10", "verde/azul"), ("D2", "CUT_ORN113", "laranja/personagem")]
VERS = [("Get! JP", None), ("v12 atual", I / "pegou_v12/final"), ("NOVA v13", I / "pegou_v13/final")]
def img(p, d, k):
    if p is None: return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA")
    return Image.open(p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")
cel = [(f"{r} · {c}", sobre(img(p, d, k))) for r, p in VERS for d, k, c in CTX]
folha("H29a_Pegou_v13_nativo.png", "“Pegou!” v13 — resolução NATIVA 1× (avaliar primeiro)",
      ["Linhas: Get! JP · v12 · NOVA v13 (115 × 44 px de letra nos três; espaçamento pelo contorno das letras).",
       "Posição: massa da letra (sem contorno e sem sombra) = massa do Get!, a ≤ 0,1 px medido na imagem."], cel, 230, 128, ncol=3)
cel = [(f"{r} — {c} (3×)", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)) for r, p in VERS for d, k, c in CTX]
folha("H29b_Pegou_v13_3x.png", "“Pegou!” — Get! JP × v12 × v13 nos 3 contextos (ampliado 3×)", "", cel, 400, 192, ncol=3)
def rec(c): ys, xs = np.where(c > 0.02); return c[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def mz(x, z): x = np.pad(np.clip(x, 0, 1), 2); return Image.fromarray((x * 255).astype(np.uint8)).resize((x.shape[1] * z, x.shape[0] * z), Image.NEAREST).convert("RGB")
a = rec(np.load(I / "pegou_v12/final/camadas_letra.npz")["k5"]); b = rec(np.load(I / "pegou_v13/final/camadas_letra.npz")["k5"])
cel = [("v12 — 118 × 44 px (vãos entre caixas)", mz(a, 6)), ("NOVA v13 — 115 × 44 px (vãos pelo contorno, letras quase iguais)", mz(b, 6))]
folha("H29c_Pegou_v13_sem_efeitos.png", "Palavra sem efeitos: v12 × v13 (1× ampliado 6×)", "", cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=1)
print("ok")
