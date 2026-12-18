#!/usr/bin/env python3
"""Retomada 16/11: v9 × v10 do balão vermelho (Disco 1) — só o espaço entre "vidas" e o número.
  H6a: vidas 0–5, 8×, com marcação da folga (px limpos) e da margem esquerda até a borda do círculo;
  H6b: ampliação 16× da região "s | número"; H6c: 1× nativo e 2×; H6d: capturas reais (H20 = v9, H21 = v10)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; B2 = R / "d1_bd_blno_v2.png"; Z9 = R / "d1_bd_zano_v9.png"
VERS = [("v9 atual", R / "d1_bd_gbg_v6.png"), ("v10: “vidas” 1 px à esquerda", R / "d1_bd_gbg_v10.png")]
FP = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 15)


def medidas(a):
    m = a[180:196].min(-1)
    vis = lambda x, t=140: (m[:, x] > t).any()
    v = [x for x in range(436, 460) if vis(x)]; n = [x for x in range(460, 470) if vis(x)]
    return min(v), max(v), min(n)


def marcado(im, x0, y0, x1, y1, Z):
    a = np.array(im).astype(int)
    vi0, vi1, n0 = medidas(a)
    out = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * Z, (y1 - y0) * Z), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", out.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sx = lambda x: (x - x0) * Z; sy = lambda y: (y - y0) * Z
    d.rectangle((sx(vi1 + 1), sy(196), sx(n0) - 1, sy(197)), fill=(255, 255, 0, 255))
    d.text((sx(vi1 + 1), sy(197.2)), f"{n0 - vi1 - 1} px", fill=(255, 255, 0, 255), font=FP)
    d.rectangle((sx(435), sy(192), sx(vi0) - 1, sy(193)), fill=(0, 255, 255, 255))
    d.text((sx(431), sy(193.2)), f"{vi0 - 435} px", fill=(0, 255, 255, 255), font=FP)
    out.alpha_composite(ov)
    return out.convert("RGB")


cel = []
for rot, g in VERS:
    for vi in range(6):
        cel.append((f"{rot} — {vi}" + (" (só simulação)" if vi >= 4 else ""), marcado(hud(g, B2, Z9, 101, vi), 428, 172, 476, 202, 8)))
folha("H6a_HUD_D1_folga_vidas_numero_0a5.png", "Balão vermelho (Disco 1) — folga entre “vidas” e o número: v9 × v10 (8×, simulação)",
      ["Amarelo = folga limpa entre a última coluna visível de “vidas” e a 1ª do número (px reais); ciano = margem de “vidas” até o vermelho do círculo (x 435).",
       "O número (v9: 7×16, traço reforçado, centro y 188) não muda: já encosta na borda direita da célula fixa do motor (x 452–467, medida pixel a pixel na captura H21) — não há como movê-lo à direita.",
       "v10: “vidas” idêntica (mesmos pixels: fonte, corpo, espaçamento, base), deslocada 1 px inteiro para a esquerda. 4 e 5 não ocorrem na partida testada."],
      cel, 48 * 8, 30 * 8, ncol=6)

cel = []
for rot, g in VERS:
    for vi in (0, 3, 4):
        cel.append((f"{rot.split(':')[0]} — {vi}", marcado(hud(g, B2, Z9, 101, vi), 449, 178, 469, 198, 16)))
folha("H6b_HUD_D1_folga_ampliada.png", "Região “…s │ número” ampliada 16× — v9 × v10 (0, 3 e 4: os algarismos mais largos; simulação = captura real, diferença ≤ 1)", "",
      cel, 20 * 16, 20 * 16, ncol=3)

cel = []
for rot, g in VERS:
    for vi in (0, 3):
        h = hud(g, B2, Z9, 101, vi).crop((392, 140, 480, 212))
        cel.append((f"{rot.split(':')[0]} 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H6c_HUD_D1_folga_nativo.png", "Resolução nativa do PSP (1×) e 2× — v9 × v10, vidas 0 e 3", "", cel, 176, 144, ncol=4)

X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
def quadros(pasta):
    fs = sorted(glob.glob(str(X / pasta / "f/*_bola_*.png"))) + sorted(glob.glob(str(X / pasta / "f/*partida*.png")))
    vis, prev = [], None
    for f in fs:
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if a[176:196, 453:469].mean() < 60 or (a[165:176, 404:432].min(-1) > 200).sum() < 20: continue
        h = (a[176:196, 453:469].min(-1) > 200).tobytes()
        if h != prev: vis.append(f)
        prev = h
    return vis
cel = []
for rot, pasta in (("v9 (H20)", "H20_hud_d1_v9"), ("v10 (H21)", "H21_hud_d1_v10")):
    if not (X / pasta / "f").exists(): continue
    fs = quadros(pasta)[:4]
    for f in fs:
        im = Image.open(f).convert("RGB")
        cel.append((f"{rot} — {Path(f).name.split('_')[0]}", marcado(im, 392, 140, 480, 212, 5)))
    for _ in range(4 - len(fs)): cel.append((rot + " — (sem quadro)", None))
folha("H6d_HUD_D1_folga_capturas_PPSSPP.png", "Capturas REAIS do PPSSPP (5×) — v9 × v10",
      "Minijogo do Disco 2 com as texturas do Disco 1 (o do D1 não abre pelo jogo). Estados vistos no jogo: 3, 2, 1, 0; 4 e 5 só em simulação (H6a).",
      cel, 88 * 5, 72 * 5, ncol=4)
