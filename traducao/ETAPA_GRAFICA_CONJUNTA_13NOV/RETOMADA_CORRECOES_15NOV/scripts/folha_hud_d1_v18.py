#!/usr/bin/env python3
"""Retomada 16/11: contador azul — v17 (centro de massa, passo 11) × v18 (o mais perto de 1 px: passo 10, 1 −1/2 +1,
células 403/413/423). H15a: 7 valores, 9×, vãos e centro do grupo medidos; H15b: 1× nativo e 2×."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; G = R / "d1_bd_gbg_v16.png"; Z = R / "d1_bd_zano_v14.png"
VERS = [("v17", R / "d1_bd_blno_v3.png", 402, 11), ("v18", R / "d1_bd_blno_v4.png", 403, 10)]
CASOS = [101, 100, 83, 61, 10, 1, 0]
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 15)
X0, Y0, X1, Y1, Zm = 396, 150, 440, 180, 9


def medir(blno, x0, passo, n):
    b = np.array(Image.open(blno))[..., 3]; cx = []
    for k, c in enumerate(f"{n:03d}"):
        vis = np.where((b[12 * int(c):12 * int(c) + 12] >= 102).any(0))[0]
        cx.append((x0 + passo * k + vis.min(), x0 + passo * k + vis.max()))
    return cx, [cx[k + 1][0] - cx[k][1] - 1 for k in range(2)], (cx[0][0] + cx[2][1] + 1) / 2


cel = []
for rot, b, x0, p in VERS:
    for n in CASOS:
        cx, gaps, cen = medir(b, x0, p, n)
        im = hud(G, b, Z, n, 3, 24, x0, p).crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Zm, (Y1 - Y0) * Zm), Image.NEAREST).convert("RGBA")
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        sx = lambda x: (x - X0) * Zm; sy = lambda y: (y - Y0) * Zm
        d.line((sx(418), 0, sx(418), im.height), fill=(255, 255, 0, 200), width=2)
        d.line((sx(cen), sy(176), sx(cen), sy(179)), fill=(255, 140, 0, 255), width=3)
        for k in range(2):
            d.rectangle((sx(cx[k][1] + 1), sy(176.4), sx(cx[k + 1][0]) - 1, sy(177.2)), fill=(255, 80, 80, 255))
            d.text((sx(cx[k][1] + 1) + 1, sy(177.3)), str(gaps[k]), fill=(255, 255, 255, 255), font=F)
        im.alpha_composite(ov)
        cel.append((f"{rot} {n:03d}: vãos {gaps[0]}/{gaps[1]} · grupo {cx[0][0]}–{cx[2][1]} · centro {cen - 418:+.1f}", im.convert("RGB")))
folha("H15a_HUD_D1_contador_azul_v17_v18.png", "Contador azul (Disco 1) — v17 × v18 (9×): vãos entre algarismos e centro do grupo",
      ["Amarelo = centro de “bloco” (x 418); laranja = centro do grupo (caixa de tinta dos 3 algarismos); vermelho = vão entre algarismos (px).",
       "1 px em TODOS os pares é impossível com o desenho intacto: o passo é fixo e as larguras variam (0/4/5/7 = 9 px, 2/6/8/9 = 8, 3 = 7, 1 = 4).",
       "v18 = o mais perto possível: passo 10 (pares de 9 px a 1 px exato), 1 −1 px e 2 +1 px na célula, células 403/413/423."],
      cel, (X1 - X0) * Zm, (Y1 - Y0) * Zm, ncol=7)
cel = []
for rot, b, x0, p in VERS:
    for n in CASOS:
        h = hud(G, b, Z, n, 3, 24, x0, p).crop((396, 146, 440, 182))
        cel.append((f"{rot} {n:03d} — 1×", h)); cel.append(("3×", h.resize((132, 108), Image.NEAREST)))
folha("H15b_HUD_D1_contador_azul_nativo.png", "Contador azul — resolução nativa do PSP (1×) e 3×, v17 × v18", "", cel, 132, 108, ncol=14)
