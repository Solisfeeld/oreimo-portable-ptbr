#!/usr/bin/env python3
"""Retomada 16/11: contador azul v18 (algarismos JP intactos; passo 10; células 403/413/423) — capturas REAIS do PPSSPP
(H30) com os vãos e o centro do grupo medidos NO QUADRO (visível = mín(R,G,B) ≥ 102 sobre o azul), mais a simulação
dos 7 valores pedidos (H15a já mostra o zoom) e 1× nativo. H17a: capturas medidas; H17b: 1× e 3× dos 7 valores."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; G = R / "d1_bd_gbg_v16.png"; Z = R / "d1_bd_zano_v14.png"; B4 = R / "d1_bd_blno_v4.png"
CELS = (403, 413, 423)
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 15)
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes/H30_hud_d1_v18/f")


def medir_quadro(a):
    cx = []
    for c in CELS:
        m = a[164:177, c:c + 10].min(-1) >= 102
        xs = np.where(m.any(0))[0]
        cx.append((c + xs.min(), c + xs.max()))
    gaps = [cx[k + 1][0] - cx[k][1] - 1 for k in range(2)]
    return cx, gaps, (cx[0][0] + cx[2][1] + 1) / 2


cel = []
vis, prev = [], None
for f in sorted(glob.glob(str(X / "*partida*.png"))):
    a = np.array(Image.open(f).convert("RGB")).astype(int)
    if a[176:196, 452:476].mean() < 60 or (a[165:176, 400:436].min(-1) > 200).sum() < 20: continue
    h = (a[164:176, 400:436].min(-1) > 200).tobytes()
    if h != prev: vis.append(f)
    prev = h
pick = [vis[i] for i in np.linspace(0, len(vis) - 1, min(8, len(vis))).round().astype(int)] if vis else []
for f in pick:
    a = np.array(Image.open(f).convert("RGB")).astype(int)
    cx, gaps, cen = medir_quadro(a)
    Zm, x0, y0, x1, y1 = 9, 396, 150, 440, 180
    im = Image.fromarray(a[y0:y1, x0:x1].astype(np.uint8)).resize(((x1 - x0) * Zm, (y1 - y0) * Zm), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sx = lambda x: (x - x0) * Zm; sy = lambda y: (y - y0) * Zm
    d.line((sx(418), 0, sx(418), im.height), fill=(255, 255, 0, 200), width=2)
    d.line((sx(cen), sy(176), sx(cen), sy(179)), fill=(255, 140, 0, 255), width=3)
    for k in range(2):
        d.rectangle((sx(cx[k][1] + 1), sy(176.4), sx(cx[k + 1][0]) - 1, sy(177.2)), fill=(255, 80, 80, 255))
        d.text((sx(cx[k][1] + 1) + 1, sy(177.3)), str(gaps[k]), fill=(255, 255, 255, 255), font=F)
    im.alpha_composite(ov)
    cel.append((f"H30 {Path(f).name.split('_')[0]}: vãos {gaps[0]}/{gaps[1]} · grupo {cx[0][0]}–{cx[2][1]} · centro {cen - 418:+.1f}", im.convert("RGB")))
if cel:
    folha("H17a_HUD_D1_v18_capturas_medidas.png", "Contador azul v18 — capturas REAIS do PPSSPP (9×), medidas no quadro",
          ["Algarismos do JP intactos (só 1 −1 px e 2 +1 px dentro da célula); passo 10 e células 403/413/423 pelo envpsp.dat (423,164,10,12,10).",
           "Amarelo = centro de “bloco” (418); laranja = centro do grupo; vermelho = vão (px). Minijogo do D2 com as texturas do D1."],
          cel, 44 * 9, 30 * 9, ncol=4)
cel = []
for n in (101, 100, 83, 61, 10, 1, 0):
    h = hud(G, B4, Z, n, 3, 24, 403, 10).crop((396, 146, 440, 182))
    cel.append((f"v18 {n:03d} — 1×", h)); cel.append(("3×", h.resize((132, 108), Image.NEAREST)))
folha("H17b_HUD_D1_v18_nativo.png", "Contador azul v18 — resolução nativa do PSP (1×) e 3× nos 7 valores", "", cel, 132, 108, ncol=14)
