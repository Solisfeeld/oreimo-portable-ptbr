#!/usr/bin/env python3
"""Retomada 16/11: contador azul — v16 (glifos JP +1, passo 10) × v17 (centro de massa, passo 11, células 402/413/424).
  H14a: 7 valores, 8×, com o centro de "bloco" (x 418), os espaços entre algarismos e o desvio do centro do grupo;
  H14b: 1× nativo, 2× e 3×; H14c: capturas reais (H27 = v15/v16 sem mudança no azul, H28 = v17)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; G = R / "d1_bd_gbg_v16.png"; Z = R / "d1_bd_zano_v14.png"
VERS = [("v16 atual (passo 10)", R / "d1_bd_blno_v2.png", 402, 10), ("v17 (centro de massa, passo 11)", R / "d1_bd_blno_v3.png", 402, 11)]
CASOS = [101, 100, 83, 61, 10, 1, 0]
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 15)
X0, Y0, X1, Y1, Zm = 396, 150, 440, 180, 9


def medir(blno, x0, passo, n):
    b = np.array(Image.open(blno))[..., 3]
    caixas, centros = [], []
    for k, c in enumerate(f"{n:03d}"):
        a = b[12 * int(c):12 * int(c) + 12]; vis = np.where((a >= 102).any(0))[0]
        caixas.append((x0 + passo * k + vis.min(), x0 + passo * k + vis.max()))
        col = a.astype(float).sum(0); centros.append(x0 + passo * k + ((np.arange(10) + 0.5) * col).sum() / col.sum())
    gaps = [caixas[k + 1][0] - caixas[k][1] - 1 for k in range(2)]
    return caixas, gaps, centros


cel = []
for rot, b, x0, p in VERS:
    for n in CASOS:
        caixas, gaps, centros = medir(b, x0, p, n)
        im = hud(G, b, Z, n, 3, 24, x0, p).crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Zm, (Y1 - Y0) * Zm), Image.NEAREST).convert("RGBA")
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        sx = lambda x: (x - X0) * Zm; sy = lambda y: (y - Y0) * Zm
        d.line((sx(418), 0, sx(418), im.height), fill=(255, 255, 0, 200), width=2)                      # centro de "bloco"
        for k in range(2):
            d.rectangle((sx(caixas[k][1] + 1), sy(176.4), sx(caixas[k + 1][0]) - 1, sy(177.2)), fill=(255, 80, 80, 255))
            d.text((sx(caixas[k][1] + 1) + 2, sy(177.3)), str(gaps[k]), fill=(255, 255, 255, 255), font=F)
        for c in centros:
            d.line((sx(c), sy(163.2), sx(c), sy(164.6)), fill=(0, 255, 255, 255), width=3)
        im.alpha_composite(ov)
        meio = centros[1] - 418
        cel.append((f"{rot.split(' ')[0]} {n:03d}: esp. {gaps[0]}/{gaps[1]} · centros {centros[1] - centros[0]:.1f}/{centros[2] - centros[1]:.1f} · meio {meio:+.1f}", im.convert("RGB")))
folha("H14a_HUD_D1_contador_azul.png", "Contador azul (Disco 1) — v16 × v17 (9×): espaçamento e centralização do grupo",
      ["Amarelo = centro de “bloco” (x 418); ciano = centro de massa de cada algarismo; vermelho = espaço entre as caixas de tinta (px).",
       "v17: algarismos JP INTACTOS (só deslocados por inteiro: 1 −1 px, 7 +1 px), cada um com o centro de massa no centro da célula;",
       "passo 11 (envpsp.dat; era 10) → centros a 11 px exatos, nenhum par a 1 px; células 402/413/424 → algarismo do meio sempre em x 418."],
      cel, (X1 - X0) * Zm, (Y1 - Y0) * Zm, ncol=7)
cel = []
for rot, b, x0, p in VERS:
    for n in (101, 0, 61):
        h = hud(G, b, Z, n, 3, 24, x0, p).crop((392, 140, 480, 212))
        cel.append((f"{rot.split(' (')[0]} {n:03d} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST))); cel.append(("3×", h.resize((264, 216), Image.NEAREST)))
folha("H14b_HUD_D1_contador_azul_nativo.png", "Resolução nativa do PSP (1×), 2× e 3× — contador azul v16 × v17", "", cel, 264, 216, ncol=9)
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
cel = []
for rot, pasta in (("v16 (azul = v15; H27)", "H27_hud_d1_v15"), ("v17 (H28)", "H28_hud_d1_v17")):
    if not (X / pasta / "f").exists(): continue
    fs = sorted(glob.glob(str(X / pasta / "f/*partida*.png")))
    vis, prev = [], None
    for f in fs:
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if a[176:196, 452:476].mean() < 60 or (a[165:176, 400:436].min(-1) > 200).sum() < 20: continue
        h = (a[164:176, 400:436].min(-1) > 200).tobytes()
        if h != prev: vis.append(f)
        prev = h
    for f in vis[:5]:
        cel.append((f"{rot} — {Path(f).name.split('_')[0]}", Image.open(f).convert("RGB").crop((396, 150, 440, 180)).resize((396, 270), Image.NEAREST)))
    for _ in range(5 - len(vis[:5])): cel.append((rot + " — (sem quadro)", None))
if cel:
    folha("H14c_HUD_D1_contador_azul_capturas.png", "Contador azul — capturas REAIS do PPSSPP (9×)",
          "Minijogo do Disco 2 com as texturas do Disco 1 + envpsp.dat (vidas 452,176,24,20; azul 424,164,10,12,11 na v17).", cel, 396, 270, ncol=5)
