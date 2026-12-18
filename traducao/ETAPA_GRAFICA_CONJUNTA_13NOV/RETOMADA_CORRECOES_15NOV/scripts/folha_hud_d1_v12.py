#!/usr/bin/env python3
"""Retomada 16/11: candidata única do balão vermelho (Disco 1) — atual (v10) × corrigida (v12), com JP de referência.
  H8a: vidas 0–5, 8×, com as medidas (borda→vidas, vidas→número) escritas; H8b: resolução real do PSP (1×) e 2×;
  H8c: capturas reais do PPSSPP (H21 = v10, H24 = v12), medidas no próprio quadro."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud, JP  # noqa: E402
from comparacoes import folha  # noqa: E402
from medidas_hud_d1 import medir, medir_arr  # noqa: E402
from folha_hud_d1_v11 import marcado  # noqa: E402   (só a função de marcação; o módulo regera as folhas H7)
R = N / "recursos"; B2 = R / "d1_bd_blno_v2.png"
VERS = [("atual (v10)", R / "d1_bd_gbg_v10.png", R / "d1_bd_zano_v9.png"),
        ("CORRIGIDA (v12)", R / "d1_bd_gbg_v12.png", R / "d1_bd_zano_v10.png")]
cel = []
for vi in range(6):
    cel.append((f"JP original — {vi}", hud(JP[0](), JP[1](), JP[2](), 101, vi).crop((428, 172, 476, 202)).resize((384, 240), Image.NEAREST)))
for rot, g, z in VERS:
    for vi in range(6):
        d = medir(g, B2, z, vi)
        cel.append((f"{rot} — {vi}: {d['margem']} px │ {d['folga']} px" + (" (simul.)" if vi >= 4 else ""), marcado(hud(g, B2, z, 101, vi), d)))
folha("H8a_HUD_D1_balao_vermelho_v12.png", "Balão vermelho (Disco 1) — candidata v12: borda → 3 px → “vidas” → 4 px → número (8×)",
      ["Ciano = borda interna do círculo (vermelho começa em x 435) → “vidas”; amarelo = “vidas” → número; rosa = número → fim da célula do motor.",
       "v12: “vidas” M+ Rounded 1c corpo 10 (mesma altura), base 191, compactada a 84 % com o peso Bold para manter a espessura visual",
       "(peso do corpo 52,0 × 50,5 da v10); número = desenho JP 7×16, traço reforçado, centro y 188 (eixo de “vidas”), todos começando em x 461."],
      cel, 384, 240, ncol=6)
cel = []
for rot, g, z in [("JP", JP[0](), JP[2]())] + VERS:
    for vi in (0, 1, 3):
        b = JP[1]() if rot == "JP" else B2
        h = hud(g, b, z, 101, vi).crop((392, 140, 480, 212))
        cel.append((f"{rot.split(' (')[0]} {vi} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H8b_HUD_D1_v12_resolucao_real.png", "Resolução real do PSP (1×) e 2× — JP × atual (v10) × corrigida (v12)", "", cel, 176, 144, ncol=6)
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
def quadros(pasta):
    fs = sorted(glob.glob(str(X / pasta / "f/*_bola_*.png"))) + sorted(glob.glob(str(X / pasta / "f/*partida*.png")))
    vis, prev = [], None
    for f in fs:
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if a[176:196, 452:468].mean() < 60 or (a[165:176, 404:432].min(-1) > 200).sum() < 20: continue
        h = (a[176:196, 452:468].min(-1) > 200).tobytes()
        if h != prev: vis.append(f)
        prev = h
    return vis
cel = []
for rot, pasta in (("atual v10 (H21)", "H21_hud_d1_v10"), ("CORRIGIDA v12 (H24)", "H24_hud_d1_v12")):
    if not (X / pasta / "f").exists(): continue
    fs = quadros(pasta)[:4]
    for f in fs:
        im = Image.open(f).convert("RGB").crop((0, 0, 480, 272)); m = medir_arr(np.array(im).astype(int))
        cel.append((f"{rot} — {Path(f).name.split('_')[0]}: {m['margem']} px │ {m['folga']} px (medido no quadro)", marcado(im, m, 392, 140, 480, 212, 5)))
    for _ in range(4 - len(fs)): cel.append((rot + " — (sem quadro)", None))
folha("H8c_HUD_D1_v12_capturas_PPSSPP.png", "Capturas REAIS do PPSSPP (5×) — atual (v10) × corrigida (v12), medidas no próprio quadro",
      "Minijogo do Disco 2 com as texturas do Disco 1 (o do D1 não abre pelo jogo). Estados vistos: 3, 2, 1, 0; 4 e 5 só em simulação (H8a).",
      cel, 440, 360, ncol=4)
