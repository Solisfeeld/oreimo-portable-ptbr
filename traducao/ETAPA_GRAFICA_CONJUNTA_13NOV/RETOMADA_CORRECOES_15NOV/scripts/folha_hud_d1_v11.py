#!/usr/bin/env python3
"""Retomada 16/11: v10 × v11 A/B/C do balão vermelho (Disco 1) — medidas reais borda → "vidas" → número → limite.
  H7a: vidas 0–5, 8×, com as medidas escritas; H7b: tabela de medidas; H7c: 1× nativo e 2×; H7d: capturas reais (H22A/B/C)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
from medidas_hud_d1 import medir, medir_arr, vaos_letras  # noqa: E402
R = N / "recursos"; B2 = R / "d1_bd_blno_v2.png"
VERS = [("v10 (anterior)", R / "d1_bd_gbg_v10.png", R / "d1_bd_zano_v9.png"),
        ("v11 A: margem 3 · folga 2", R / "d1_bd_gbg_v11_A.png", R / "d1_bd_zano_v10.png"),
        ("v11 B: margem 2 · folga 3", R / "d1_bd_gbg_v11_B.png", R / "d1_bd_zano_v10.png"),
        ("v11 C: margem 1 · folga 4", R / "d1_bd_gbg_v11_C.png", R / "d1_bd_zano_v10.png")]
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 15)
X0, Y0, X1, Y1, Z = 428, 172, 478, 202, 8


def marcado(im, d, x0=X0, y0=Y0, x1=X1, y1=Y1, z=Z):
    out = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * z, (y1 - y0) * z), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", out.size, (0, 0, 0, 0)); g = ImageDraw.Draw(ov)
    sx = lambda x: (x - x0) * z; sy = lambda y: (y - y0) * z
    for (a, b, cor, txt, yy) in ((435, d["vidas"][0], (0, 255, 255), f"{d['margem']}", 193.5),
                                 (d["vidas"][1] + 1, d["num"][0], (255, 255, 0), f"{d['folga']}", 196.5),
                                 (d["num"][1] + 1, 468, (255, 140, 255), f"{d['dir_celula']}", 196.5)):
        if b > a:
            g.rectangle((sx(a), sy(yy), sx(b) - 1, sy(yy + 0.6)), fill=cor + (255,))
        g.text((sx(a) + (sx(b) - sx(a)) / 2 - 4, sy(yy + 0.7)), txt, fill=cor + (255,), font=F)
    g.line((sx(468), sy(176), sx(468), sy(196)), fill=(255, 140, 255, 200), width=2)    # fim da célula do motor
    out.alpha_composite(ov)
    return out.convert("RGB")


cel = []; tab = []
for rot, g, z in VERS:
    vl, _ = vaos_letras(g)
    for vi in range(6):
        d = medir(g, B2, z, vi)
        cel.append((f"{rot} — {vi}" + (" (simul.)" if vi >= 4 else ""), marcado(hud(g, B2, z, 101, vi), d)))
        tab.append((rot, vi, d, vl[1:]))
folha("H7a_HUD_D1_medidas_0a5.png", "Balão vermelho (Disco 1) — borda → “vidas” → número: medidas REAIS em px (8×)",
      ["Ciano = borda do círculo (vermelho começa em x 435) → 1ª coluna visível de “vidas”; amarelo = “vidas” → 1º pixel visível do número;",
       "rosa = número → fim da célula do motor (x 467; linha rosa). Visível = ≥ 40 % de branco sobre o vermelho. Simulação calibrada pela captura real",
       "(diferença ≤ 1 nível de cor). 3 px + 4 px é impossível sem encostar letras/reduzir fonte/estreitar o número: A, B e C são as soluções mais próximas."],
      cel, (X1 - X0) * Z, (Y1 - Y0) * Z, ncol=6)

# tabela
lin = ["variante", "alg.", "borda→vidas", "vidas (x)", "vidas→número", "número (x)", "número→fim célula", "número→fim vermelho", "vãos entre letras"]
im = Image.new("RGB", (1500, 60 + 26 * (len(tab) + 1)), "white"); d = ImageDraw.Draw(im)
FN = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 16)
xs = [10, 290, 350, 480, 610, 760, 890, 1060, 1250]
d.text((10, 10), "Medidas reais por estado (px) — simulação = PPSSPP", fill="black", font=F)
for i, t in enumerate(lin): d.text((xs[i], 40), t, fill=(60, 60, 60), font=FN)
for k, (rot, vi, m, vl) in enumerate(tab):
    y = 66 + 26 * k
    vals = [rot, str(vi) + ("*" if vi >= 4 else ""), m["margem"], f"{m['vidas'][0]}–{m['vidas'][1]}", m["folga"], f"{m['num'][0]}–{m['num'][1]}", m["dir_celula"], m["dir_circulo"], vl]
    for i, v in enumerate(vals): d.text((xs[i], y), str(v), fill="black", font=FN)
d.text((10, im.height - 22), "* 4 e 5: só simulação (não ocorrem na partida testada).", fill=(90, 90, 90), font=FN)
im.save(N / "comparacoes/H7b_HUD_D1_tabela_medidas.png"); print("H7b_HUD_D1_tabela_medidas.png", im.size)

cel = []
for rot, g, z in VERS:
    for vi in (0, 1, 3):
        h = hud(g, B2, z, 101, vi).crop((392, 140, 480, 212))
        cel.append((f"{rot.split(':')[0]} {vi} 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H7c_HUD_D1_medidas_nativo.png", "Resolução nativa do PSP (1×) e 2× — v10 × v11 A/B/C (vidas 0, 1, 3)", "", cel, 176, 144, ncol=6)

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
for rot, pasta, g, z in (("v11 A (H22A)", "H22A_hud_d1_v11_A", *VERS[1][1:]), ("v11 B (H22B)", "H22B_hud_d1_v11_B", *VERS[2][1:]), ("v11 C (H22C)", "H22C_hud_d1_v11_C", *VERS[3][1:])):
    if not (X / pasta / "f").exists(): continue
    fs = quadros(pasta)[:4]
    for f in fs:
        im = Image.open(f).convert("RGB").crop((0, 0, 480, 272))
        m = medir_arr(np.array(im).astype(int))
        cel.append((f"{rot} — {Path(f).name.split('_')[0]}: medido no quadro", marcado(im, m, 392, 140, 480, 212, 5)))
    for _ in range(4 - len(fs)): cel.append((rot + " — (sem quadro)", None))
if cel:
    folha("H7d_HUD_D1_medidas_capturas_PPSSPP.png", "Capturas REAIS do PPSSPP (5×) — v11 A / B / C",
          "Minijogo do Disco 2 com as texturas do Disco 1 (o do D1 não abre pelo jogo). Estados vistos: 3, 2, 1, 0; 4 e 5 só em simulação.",
          cel, 440, 360, ncol=4)
