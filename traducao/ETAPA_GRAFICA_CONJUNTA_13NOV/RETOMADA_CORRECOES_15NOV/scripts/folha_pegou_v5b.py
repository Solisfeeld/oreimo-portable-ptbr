#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" combinada × combinada CORRIGIDA ("e" e "!"). H21a: palavra nos 3 contextos (3×) + 1×;
H21b: "e" isolado (JP 1×, máscara final antes/depois, com efeitos) 12×; H21c: "!" isolado, mesmo esquema."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
import pegou_v5_mascara as pm, pegou_v5 as pv, refazer_pegou as rp  # noqa: E402
I = N / "_intermediarias/pegou_v5"
CTX = [("D1", "CUT_ORN05", "verde / escuro"), ("D1", "CUT_ORN10", "verde / azul"), ("D2", "CUT_ORN113", "laranja / personagem")]
VERS = [("JP “Get!”", None), ("combinada anterior", "combinada"), ("combinada CORRIGIDA", "combinada2")]
def img(p, d, k): return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA") if p is None else Image.open(I / p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")
cel = []
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx}", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx} — 1×", sobre(img(p, d, k))))
folha("H21a_Pegou_combinada_corrigida.png", "“Pegou!” — combinada × combinada CORRIGIDA (“e” e “!”), 3 contextos (3×) e resolução nativa (1×)",
      ["Só o “e” e o “!” mudam (camada das letras idêntica fora deles: 0 pixels); P, g, o, u, posição, degradê, contorno e sombra iguais.",
       "“e”: desenho do “e” japonês redesenhado na mesma caixa (17×29), horizontais afinados (contraste ≈ 2:1 como no JP), fenda limpa, sem pixels soltos.",
       "“!”: o “!” japonês em escala igual nos dois eixos (proporção 11:44 → 10×40), mesma altura e borda esquerda (+3 px à direita)."],
      cel, 384, 192, ncol=3)
# máscaras finais (1×) antes/depois
pm.preparar_combinada()
rp.GANCHO_LETRA = None; cl_a, est, _ = pm.mascara()
rp.GANCHO_LETRA = pv.gancho_e_exclamacao; cl_b, _, _ = pm.mascara()
jp = pv._jp_glifos()
def mz(a, z=12, lim=None):
    a = np.pad(np.clip(a, 0, 1), 2); im = Image.fromarray((a * 255).astype(np.uint8)).resize((a.shape[1] * z, a.shape[0] * z), Image.NEAREST)
    return im.convert("RGB")
def efeito(p, x0, x1): return sobre(img(p, "D1", "CUT_ORN05")).crop((x0, 74, x1, 126)).resize(((x1 - x0) * 8, 52 * 8), Image.NEAREST)
cel = [("“e” JP (máscara 1×, 30×31)", mz(jp["e"].astype(float), 10)),
       ("“e” combinada anterior (1×, 17×29)", mz(cl_a[86:119, 30:51], 10)),
       ("“e” CORRIGIDA (1×, 17×29)", mz(cl_b[86:119, 30:51], 10)),
       ("“e” JP com efeitos (CUT_ORN05)", sobre(img(None, "D1", "CUT_ORN05")).crop((48, 86, 84, 124)).resize((36 * 8, 38 * 8), Image.NEAREST)),
       ("“e” anterior com efeitos", efeito("combinada", 28, 53)), ("“e” CORRIGIDA com efeitos", efeito("combinada2", 28, 53))]
folha("H21b_Pegou_e_isolado.png", "“e” isolado — pixel a pixel (máscara sem efeitos 10×; com efeitos 8×)",
      ["Anterior: fenda com pixels fracos ligando a barra à perna; começo da perna como bloquinho solto; horizontais ≈ hastes (contraste perdido).",
       "Corrigida: fenda de uma linha limpa, perna nascendo em gota como no JP, horizontais 3 px × hastes 5–6 px (≈ 2:1)."],
      cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=3)
cel = [("“!” JP (máscara 1×, 11×44)", mz(jp["!"].astype(float), 8)),
       ("“!” combinada anterior (1×, 6×40)", mz(cl_a[75:119, 103:120], 8)),
       ("“!” CORRIGIDA (1×, 10×40)", mz(cl_b[75:119, 103:120], 8)),
       ("“!” JP com efeitos", sobre(img(None, "D1", "CUT_ORN05")).crop((100, 74, 124, 126)).resize((24 * 8, 52 * 8), Image.NEAREST)),
       ("“!” anterior com efeitos", efeito("combinada", 100, 124)), ("“!” CORRIGIDO com efeitos", efeito("combinada2", 100, 124))]
folha("H21c_Pegou_exclamacao_isolada.png", "“!” isolado — haste, afunilamento, vão e ponto (máscara 8×; com efeitos 8×)",
      "Anterior: comprimido com a palavra (proporção 0,15). Corrigido: proporção do JP (0,25), topo arredondado, afunilamento até a ponta, vão de 1 linha, ponto redondo 10×10.",
      cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=3)
