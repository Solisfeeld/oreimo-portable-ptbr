#!/usr/bin/env python3
"""Retomada 16/11: v14 × v15 (balão vermelho, Disco 1) — "vidas" 1 px menos comprimida; alturas de "bloco" × "vidas".
  H12a: "bloco" e "vidas" lado a lado (12×), linhas visíveis marcadas, com as medidas; H12b: v14 × v15, 0–5, 8×, margens;
  H12c: 1× nativo e 2×; H12d: capturas reais (H26 = v14, H27 = v15)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
import folha_hud_d1_v14 as f14  # noqa: E402   (medir/marcado com a borda linha a linha; regera H11, sem mudanças)
R = N / "recursos"; B2 = R / "d1_bd_blno_v2.png"; Z14 = R / "d1_bd_zano_v14.png"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 14)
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
    txt = f"y {y0 + r.min()}–{y0 + r.max()} ({r.max() - r.min() + 1} linhas) · corpo {max(corpo) - min(corpo) + 1} linhas · x {x0 + c.min()}–{x0 + c.max()} ({c.max() - c.min() + 1} px)"
    return im.convert("RGB"), txt


cel = []
for v, arq in (("v14", R / "d1_bd_gbg_v12.png"), ("v15", R / "d1_bd_gbg_v15.png")):
    im, t = recorte(arq, 402, 152, 434, 166, AZUL); cel.append((f"{v} — “bloco”: {t}", im))
    im, t = recorte(arq, 434, 180, 462, 194, VERM); cel.append((f"{v} — “vidas”: {t}", im))
folha("H12a_HUD_D1_altura_bloco_vidas.png", "Altura visível de “bloco” × “vidas” (12×) — medida pixel a pixel (≥ 40 % de branco sobre o fundo)",
      ["Amarelo = primeira/última linha visível (hastes do b/l e do d; o pingo do i fica 1 linha acima); ciano = corpo das letras (altura de x).",
       "As duas palavras têm o MESMO corpo (10) → hastes em 7 linhas e corpo em 5 linhas nas duas. v15 só devolve largura a “vidas” (19 → 20 px)."],
      cel, 32 * 12, 14 * 12, ncol=2)
cel = []
for rot, gg in (("v14", R / "d1_bd_gbg_v12.png"), ("v15", R / "d1_bd_gbg_v15.png")):
    f14.G12 = gg; f14.g = np.array(Image.open(gg).convert("RGB")).astype(int)
    f14.vid = {y: (min(xs), max(xs)) for y in range(180, 196) for xs in [[x for x in range(436, 460) if f14.g[y, x].min() > 140]] if xs}
    for vi in range(6):
        m = f14.medir(Z14, vi)
        cel.append((f"{rot} — {vi}: esq {m['esq'][0]} │ vidas→nº {m['folga']} │ dir {m['dir'][0]}" + (" (simul.)" if vi >= 4 else ""), f14.marcado(hud(gg, B2, Z14, 101, vi, 24), m)))
folha("H12b_HUD_D1_v14_v15_0a5.png", "Balão vermelho (Disco 1) — v14 × v15 (8×): margens medidas linha a linha",
      ["Ciano = borda interna vermelha → conteúdo no ponto mais próximo (esquerda e direita); amarelo = “vidas” → número.",
       "v15: “vidas” x 438–457 (era 456) → 3 px até o número (x 458, 459, 460); número, margens externas e altura iguais à v14."],
      cel, (f14.X1 - f14.X0) * f14.Z, (f14.Y1 - f14.Y0) * f14.Z, ncol=6)
cel = []
for rot, gg in (("v14", R / "d1_bd_gbg_v12.png"), ("v15", R / "d1_bd_gbg_v15.png")):
    for vi in (0, 2, 3):
        h = hud(gg, B2, Z14, 101, vi, 24).crop((392, 140, 480, 212))
        cel.append((f"{rot} {vi} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H12c_HUD_D1_v15_nativo.png", "Resolução nativa do PSP (1×) e 2× — v14 × v15", "", cel, 176, 144, ncol=6)
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
cel = []
for rot, pasta in (("v14 (H26)", "H26_hud_d1_v14"), ("v15 (H27)", "H27_hud_d1_v15")):
    if not (X / pasta / "f").exists(): continue
    fs = f14.quadros(pasta)[:4]
    for f in fs: cel.append((f"{rot} — {Path(f).name.split('_')[0]}", Image.open(f).convert("RGB").crop((392, 140, 480, 212)).resize((440, 360), Image.NEAREST)))
    for _ in range(4 - len(fs)): cel.append((rot + " — (sem quadro)", None))
if cel:
    folha("H12d_HUD_D1_v15_capturas_PPSSPP.png", "Capturas REAIS do PPSSPP (5×) — v14 × v15",
          "Minijogo do Disco 2 com as texturas do Disco 1 + envpsp.dat (vidas 452,176,24,20). Estados vistos: 3, 2, 1, 0.", cel, 440, 360, ncol=4)
