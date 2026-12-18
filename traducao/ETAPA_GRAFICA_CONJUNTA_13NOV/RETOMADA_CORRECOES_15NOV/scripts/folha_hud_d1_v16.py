#!/usr/bin/env python3
"""Retomada 16/11: v15 × v16 ("bloco" com o mesmo tratamento de "vidas") — HUD do Disco 1.
  H13a: "bloco" e "vidas" medidos (12×), linhas visíveis marcadas, v15 e v16; H13b: HUD inteiro v15 × v16 (6×, vidas 0/2/3);
  H13c: 1× nativo e 2×."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; B2 = R / "d1_bd_blno_v2.png"; Z14 = R / "d1_bd_zano_v14.png"
AZUL = np.array([1, 99, 180.]); VERM = np.array([228, 54, 103.])


def recorte(arq, x0, y0, x1, y1, fundo, z=12):
    a = np.array(Image.open(arq).convert("RGB")).astype(float)
    al = np.clip(((a[y0:y1, x0:x1] - fundo) / (255 - fundo)).min(-1), 0, 1); vis = al >= 0.4
    r = np.where(vis.any(1))[0]; c = np.where(vis.any(0))[0]
    corpo = [y for y in r if vis[y].sum() >= 4]
    im = Image.fromarray(a[y0:y1, x0:x1].astype(np.uint8)).resize(((x1 - x0) * z, (y1 - y0) * z), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for yy, cor in ((r.min(), (255, 255, 0)), (r.max() + 1, (255, 255, 0)), (min(corpo), (0, 255, 255)), (max(corpo) + 1, (0, 255, 255))):
        d.line((0, yy * z, im.width, yy * z), fill=cor + (220,), width=2)
    im.alpha_composite(ov)
    return im.convert("RGB"), f"y {y0 + r.min()}–{y0 + r.max()} ({r.max() - r.min() + 1}) · corpo {max(corpo) - min(corpo) + 1} · x {x0 + c.min()}–{x0 + c.max()} ({c.max() - c.min() + 1} px)"


cel = []
for v, arq in (("v15", R / "d1_bd_gbg_v15.png"), ("v16", R / "d1_bd_gbg_v16.png")):
    im, t = recorte(arq, 402, 152, 434, 166, AZUL); cel.append((f"{v} “bloco”: {t}", im))
    im, t = recorte(arq, 434, 180, 462, 194, VERM); cel.append((f"{v} “vidas”: {t}", im))
folha("H13a_HUD_D1_bloco_vidas_medidas.png", "“bloco” × “vidas” — altura REAL medida pixel a pixel (12×; ≥ 40 % de branco sobre o fundo)",
      ["Amarelo = primeira/última linha visível (hastes b/l/d; o pingo do i fica 1 linha acima); ciano = corpo das letras.",
       "Alturas iguais nas duas palavras e nas duas versões (hastes 7 linhas, corpo 5) → a diferença era óptica (só “vidas” comprimida).",
       "v16: “bloco” com o mesmo tratamento de “vidas” (Bold, corpo 10, espaçamento −0,45, largura 91 %), centro x 418, mesma base."],
      cel, 32 * 12, 14 * 12, ncol=2)
cel = []
for v, arq in (("v15", R / "d1_bd_gbg_v15.png"), ("v16", R / "d1_bd_gbg_v16.png")):
    for bl, vi in ((101, 3), (100, 2), (83, 0)):
        cel.append((f"{v} — {bl:03d} / {vi}", hud(arq, B2, Z14, bl, vi, 24).crop((394, 144, 480, 204)).resize((516, 360), Image.NEAREST)))
folha("H13b_HUD_D1_v15_v16_zoom.png", "HUD do Disco 1 — v15 × v16 (6×): “bloco” e “vidas” com o mesmo tratamento", "", cel, 516, 360, ncol=3)
cel = []
for v, arq in (("v15", R / "d1_bd_gbg_v15.png"), ("v16", R / "d1_bd_gbg_v16.png")):
    for bl, vi in ((101, 3), (83, 0)):
        h = hud(arq, B2, Z14, bl, vi, 24).crop((392, 140, 480, 212))
        cel.append((f"{v} {bl:03d}/{vi} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST))); cel.append(("3×", h.resize((264, 216), Image.NEAREST)))
folha("H13c_HUD_D1_v16_nativo.png", "Resolução nativa do PSP (1×), 2× e 3× — v15 × v16", "", cel, 264, 216, ncol=6)
