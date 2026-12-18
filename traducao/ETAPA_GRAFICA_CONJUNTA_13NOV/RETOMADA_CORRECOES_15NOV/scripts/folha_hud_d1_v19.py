#!/usr/bin/env python3
"""Retomada 16/11: contador azul — v18 × v19 (W8, passo 9) × alternativa W9 (passo 10).
  H16a: 7 valores, 9×, vãos e centro do grupo medidos; H16b: os 10 algarismos, JP × v19 × alt W9 (10×);
  H16c: 1× nativo e 3×; H16d: capturas reais (H29 = v19)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud, JP  # noqa: E402
from comparacoes import folha  # noqa: E402
from folha_hud_d1_v18 import medir  # noqa: E402  (regera H15, sem mudanças)
R = N / "recursos"; G = R / "d1_bd_gbg_v16.png"; Z = R / "d1_bd_zano_v14.png"
VERS = [("v18", R / "d1_bd_blno_v4.png", 403, 10), ("v19", R / "d1_bd_blno_v5.png", 405, 9), ("alt W9", R / "d1_bd_blno_v5_alt_W9.png", 404, 10)]
CASOS = [101, 100, 83, 61, 10, 1, 0]
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 15)
X0, Y0, X1, Y1, Zm = 396, 150, 440, 180, 9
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
folha("H16a_HUD_D1_contador_azul_v19.png", "Contador azul (Disco 1) — v18 × v19 × alternativa W9 (9×): 1 px exato entre os algarismos",
      ["Amarelo = centro de “bloco” (x 418); laranja = centro do grupo; vermelho = vão entre algarismos (px). Passo e posição no envpsp.dat.",
       "v19: todos os algarismos com 8 px visíveis (2/6/8/9 do JP; 0/4/5/7 −1 coluna do miolo; 3 +1; 1 com pé), passo 9, células 405/414/423 →",
       "vãos 1/1 e grupo x 405–430 (centro 418,0) em TODOS os valores. Alternativa W9: 0/4/5/7 do JP, passo 10, centro 418,5."],
      cel, (X1 - X0) * Zm, (Y1 - Y0) * Zm, ncol=7)
fundo = lambda im: (lambda b: (b.alpha_composite(im), b)[1])(Image.new("RGBA", im.size, (20, 90, 170, 255)))
cel = []
for rot, t in (("JP (v18)", JP[1]()), ("v19 (8 px)", Image.open(R / "d1_bd_blno_v5.png")), ("alt W9 (9 px)", Image.open(R / "d1_bd_blno_v5_alt_W9.png"))):
    t = t.convert("RGBA")
    for d in range(10):
        cel.append((f"{rot} — {d}", fundo(t.crop((0, 12 * d, 10, 12 * d + 12))).convert("RGB").resize((100, 120), Image.NEAREST)))
folha("H16b_HUD_D1_algarismos_azuis_antes_depois.png", "Algarismos do contador azul — JP × v19 × alternativa W9 (10×)",
      "v19: só posicionamento/largura; traço, altura e desenho do JP mantidos (colunas do miolo removidas/duplicadas). 1 = haste e bandeirinha do JP + pé de 2 linhas.",
      cel, 100, 120, ncol=10)
cel = []
for rot, b, x0, p in VERS[:2]:
    for n in CASOS:
        h = hud(G, b, Z, n, 3, 24, x0, p).crop((396, 146, 440, 182))
        cel.append((f"{rot} {n:03d} — 1×", h)); cel.append(("3×", h.resize((132, 108), Image.NEAREST)))
folha("H16c_HUD_D1_contador_azul_v19_nativo.png", "Resolução nativa do PSP (1×) e 3× — v18 × v19", "", cel, 132, 108, ncol=14)
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
if (X / "H29_hud_d1_v19/f").exists():
    cel = []
    vis, prev = [], None
    for f in sorted(glob.glob(str(X / "H29_hud_d1_v19/f/*partida*.png"))):
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if a[176:196, 452:476].mean() < 60 or (a[165:176, 400:436].min(-1) > 200).sum() < 20: continue
        h = (a[164:176, 400:436].min(-1) > 200).tobytes()
        if h != prev: vis.append(f)
        prev = h
    pick = [vis[i] for i in np.linspace(0, len(vis) - 1, min(7, len(vis))).round().astype(int)]
    for f in pick:
        cel.append((f"H29 — {Path(f).name.split('_')[0]}", Image.open(f).convert("RGB").crop((396, 150, 440, 180)).resize((396, 270), Image.NEAREST)))
    folha("H16d_HUD_D1_contador_azul_v19_capturas.png", "Contador azul v19 — capturas REAIS do PPSSPP (9×)",
          "Minijogo do Disco 2 com as texturas do Disco 1 + envpsp.dat (azul 423,164,10,12,9; vidas 452,176,24,20).", cel, 396, 270, ncol=7)
