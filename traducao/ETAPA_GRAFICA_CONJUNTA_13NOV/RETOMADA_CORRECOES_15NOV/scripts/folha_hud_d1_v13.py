#!/usr/bin/env python3
"""Retomada 16/11: v12 × v13 (área de desenho do número ampliada pelo envpsp.dat) — balão vermelho do Disco 1.
  H10a: 0–5, 8×, com as áreas de desenho (16 px original, 24 px nova) e as medidas; H10b: algarismos 0–3, 12×, JP × v12 ×
  v13; H10c: 1× nativo e 2×; H10d: capturas reais (H24 = v12, H25 = v13) + conferência do contador azul."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud, JP  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; G12 = R / "d1_bd_gbg_v12.png"; B2 = R / "d1_bd_blno_v2.png"
VERS = [("v12 (célula de 16 px)", R / "d1_bd_zano_v10.png", 16), ("v13 (área ampliada para 24 px)", R / "d1_bd_zano_v13.png", 24)]
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 14)
X0, Y0, X1, Y1, Z = 428, 170, 480, 202, 8


def medidas(zano, vi, larg):
    z = np.array(Image.open(zano))[20 * vi:20 * vi + 20, :larg, 3] >= 102
    ys, xs = np.where(z)
    return 452 + xs.min(), 452 + xs.max(), 176 + ys.min(), 176 + ys.max()


def marcado(im, zano, vi, larg, guias=True):
    out = im.crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST).convert("RGBA")
    if not guias: return out.convert("RGB")
    ov = Image.new("RGBA", out.size, (0, 0, 0, 0)); g = ImageDraw.Draw(ov)
    sx = lambda x: (x - X0) * Z; sy = lambda y: (y - Y0) * Z
    g.rectangle((sx(452), sy(176), sx(468) - 1, sy(196) - 1), outline=(255, 255, 255, 140), width=1)        # célula original
    if larg != 16:
        g.rectangle((sx(452), sy(176), sx(452 + larg) - 1, sy(196) - 1), outline=(0, 255, 255, 230), width=2)  # área nova
    x0, x1, y0, y1 = medidas(zano, vi, larg)
    g.line((sx(434), sy(188), sx(x0), sy(188)), fill=(0, 255, 255, 160), width=1)
    g.text((sx(457.2), sy(196.3)), f"{x0 - 457}", fill=(255, 255, 0, 255), font=F)
    g.text((sx(x0), sy(196.3)), f"{x1 - x0 + 1}×{y1 - y0 + 1}", fill=(255, 255, 255, 255), font=F)
    out.alpha_composite(ov)
    return out.convert("RGB")


cel = []
for vi in range(6):
    cel.append((f"JP — {vi}", hud(JP[0](), JP[1](), JP[2](), 101, vi).crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST)))
for rot, z, larg in VERS:
    for vi in range(6):
        cel.append((f"{rot} — {vi}" + (" (simul.)" if vi >= 4 else ""), marcado(hud(G12, B2, z, 101, vi, larg), z, vi, larg)))
folha("H10a_HUD_D1_area_ampliada_0a5.png", "Balão vermelho (Disco 1) — área de desenho do número AMPLIADA (envpsp.dat): v12 × v13 (8×)",
      ["Branco = célula original do motor (16×20, x 452–467); ciano = área nova (24×20, x 452–475) definida no registro das vidas do envpsp.dat.",
       "Amarelo = px entre “vidas” (fim em x 456) e o número; branco = largura×altura do número. “vidas”, margem de 3 px e contador azul: iguais à v12.",
       "v13: algarismos JP do 残 reduzidos proporcionalmente a 12×16 (x 461–472), centro y 188; nenhum pixel passa do vermelho do círculo."],
      cel, (X1 - X0) * Z, (Y1 - Y0) * Z, ncol=6)

fundo = lambda im: (lambda b: (b.alpha_composite(im), b)[1])(Image.new("RGBA", im.size, (200, 40, 90, 255)))
cel = []
for nome, z, w in (("JP (14×19)", JP[2](), 16), ("v12 (7×16)", Image.open(R / "d1_bd_zano_v10.png"), 16), ("v13 (12×16)", Image.open(R / "d1_bd_zano_v13.png"), 24)):
    for n in range(4):
        c = fundo(z.convert("RGBA").crop((0, 20 * n, w, 20 * n + 20))).convert("RGB")
        c = c.crop((c.width - 16, 0, c.width, 20)) if w == 16 else c.crop((8, 0, 24, 20))
        cel.append((f"{nome} — {n}", c.resize((192, 240), Image.NEAREST)))
folha("H10b_HUD_D1_algarismos_JP_v12_v13.png", "Algarismos 0–3 ampliados 12× — JP × v12 × v13", "v13 = mesmo desenho do JP, reduzido na mesma proporção (sem engrossar nem trocar de fonte).",
      cel, 192, 240, ncol=4)

cel = []
for rot, g, b, z, larg in (("JP", JP[0](), JP[1](), JP[2](), 16), ("v12", G12, B2, R / "d1_bd_zano_v10.png", 16), ("v13", G12, B2, R / "d1_bd_zano_v13.png", 24)):
    for vi in (0, 1, 3):
        h = hud(g, b, z, 101, vi, larg).crop((392, 140, 480, 212))
        cel.append((f"{rot} {vi} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H10c_HUD_D1_v13_nativo.png", "Resolução nativa do PSP (1×) e 2× — JP × v12 × v13", "", cel, 176, 144, ncol=6)

X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
def quadros(pasta):
    fs = sorted(glob.glob(str(X / pasta / "f/*_bola_*.png"))) + sorted(glob.glob(str(X / pasta / "f/*partida*.png")))
    vis, prev = [], None
    for f in fs:
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if a[176:196, 452:476].mean() < 60 or (a[165:176, 404:432].min(-1) > 200).sum() < 20: continue
        h = (a[176:196, 452:476].min(-1) > 200).tobytes()
        if h != prev: vis.append(f)
        prev = h
    return vis
cel = []
for rot, pasta in (("v12 (H24)", "H24_hud_d1_v12"), ("v13 (H25)", "H25_hud_d1_v13")):
    if not (X / pasta / "f").exists(): continue
    fs = quadros(pasta)[:4]
    for f in fs:
        im = Image.open(f).convert("RGB").crop((392, 140, 480, 212))
        cel.append((f"{rot} — {Path(f).name.split('_')[0]}", im.resize((440, 360), Image.NEAREST)))
    for _ in range(4 - len(fs)): cel.append((rot + " — (sem quadro)", None))
if cel:
    folha("H10d_HUD_D1_v13_capturas_PPSSPP.png", "Capturas REAIS do PPSSPP (5×) — v12 × v13 (área ampliada)",
          "Minijogo do Disco 2 com as texturas do Disco 1 + envpsp.dat com o registro das vidas 452,176,24,20. Estados vistos: 3, 2, 1, 0; 4 e 5 só simulação.",
          cel, 440, 360, ncol=4)
