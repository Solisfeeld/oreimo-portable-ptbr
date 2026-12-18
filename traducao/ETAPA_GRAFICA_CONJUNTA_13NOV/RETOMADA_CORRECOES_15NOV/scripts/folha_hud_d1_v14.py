#!/usr/bin/env python3
"""Retomada 16/11: v13 × v14 do balão vermelho (Disco 1) — margens externas medidas LINHA A LINHA.
  H11a: 0–5, 8×, com a margem esquerda (borda → "vidas") e direita (número → borda) no ponto mais próximo marcadas;
  H11b: tabela de medidas; H11c: 1× nativo e 2×; H11d: capturas reais (H25 = v13, H26 = v14)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud, JP  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; G12 = R / "d1_bd_gbg_v12.png"; B2 = R / "d1_bd_blno_v2.png"
VERS = [("v13", R / "d1_bd_zano_v13.png"), ("v14", R / "d1_bd_zano_v14.png")]
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 14)
g = np.array(Image.open(G12).convert("RGB")).astype(int)
def lim(y):
    r = g[y, 420:480]; red = np.where((r[:, 0] > 150) & (r[:, 1] < 140) & (r[:, 2] < 170))[0]; return 420 + red.min(), 420 + red.max()
# "vidas" (fundo) visível: brancura sobre o vermelho, colunas 436–459
vid = {}
for y in range(180, 196):
    xs = [x for x in range(436, 460) if g[y, x].min() > 140]
    if xs: vid[y] = (min(xs), max(xs))


def medir(zano, vi):
    z = np.array(Image.open(zano))[20 * vi:20 * vi + 20, :24, 3] >= 102
    lin = {176 + yy: (452 + np.where(z[yy])[0].min(), 452 + np.where(z[yy])[0].max()) for yy in range(20) if z[yy].any()}
    esq = min((vid[y][0] - lim(y)[0], y) for y in vid)
    dir_ = min((lim(y)[1] - lin[y][1], y) for y in lin)
    folga = min(lin[y][0] for y in lin) - max(v[1] for v in vid.values()) - 1
    ys = sorted(lin); xs = [v for y in lin for v in lin[y]]
    return dict(esq=esq, dir=dir_, folga=folga, caixa=(min(xs), max(xs), ys[0], ys[-1]))


X0, Y0, X1, Y1, Z = 428, 172, 480, 202, 8


def marcado(im, m):
    out = im.crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", out.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sx = lambda x: (x - X0) * Z; sy = lambda y: (y - Y0) * Z
    (me, ye), (md, yd) = m["esq"], m["dir"]
    a0 = lim(ye)[0]; d.rectangle((sx(a0), sy(ye + 0.3), sx(a0 + me) - 1, sy(ye + 0.7)), fill=(0, 255, 255, 255))
    d.text((sx(a0), sy(ye + 1)), f"{me}", fill=(0, 255, 255, 255), font=F)
    b1 = lim(yd)[1] + 1; d.rectangle((sx(b1 - md), sy(yd + 0.3), sx(b1) - 1, sy(yd + 0.7)), fill=(0, 255, 255, 255))
    d.text((sx(b1 - md), sy(yd + 1)), f"{md}", fill=(0, 255, 255, 255), font=F)
    d.text((sx(457), sy(197)), f"{m['folga']}", fill=(255, 255, 0, 255), font=F)
    out.alpha_composite(ov)
    return out.convert("RGB")


cel, tab = [], []
for rot, z in VERS:
    for vi in range(6):
        m = medir(z, vi); tab.append((rot, vi, m))
        cel.append((f"{rot} — {vi}: esq {m['esq'][0]} │ dir {m['dir'][0]} px" + (" (simul.)" if vi >= 4 else ""), marcado(hud(G12, B2, z, 101, vi, 24), m)))
folha("H11a_HUD_D1_margens_simetricas_0a5.png", "Balão vermelho (Disco 1) — margens externas medidas linha a linha: v13 × v14 (8×)",
      ["Ciano = margem no ponto MAIS PRÓXIMO da borda interna vermelha (esquerda: borda → “vidas”; direita: número → borda), na linha marcada;",
       "amarelo = “vidas” → número. Visível = ≥ 40 % de branco. v14: algarismos JP com a MESMA escala (caixa 11×14, y 181–194, centro 188), borda",
       "esquerda em x 461; área de desenho 24 px do envpsp.dat (v13) inalterada; “vidas”, “bloco” e contador azul inalterados."],
      cel, (X1 - X0) * Z, (Y1 - Y0) * Z, ncol=6)
im = Image.new("RGB", (1300, 80 + 26 * len(tab)), "white"); d = ImageDraw.Draw(im)
FN = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 16)
cab = ["versão", "alg.", "borda→vidas (px, linha)", "vidas→número", "número→borda (px, linha)", "número x", "número y"]
xs = [10, 110, 170, 420, 580, 860, 1040]
d.text((10, 10), "Medidas reais (simulação = captura do PPSSPP, ≤ 1 nível de cor) — ponto mais próximo de cada lado", fill="black", font=F)
for i, t in enumerate(cab): d.text((xs[i], 44), t, fill=(60, 60, 60), font=FN)
for k, (rot, vi, m) in enumerate(tab):
    y = 70 + 26 * k
    vals = [rot, f"{vi}{'*' if vi >= 4 else ''}", f"{m['esq'][0]} (y {m['esq'][1]})", m["folga"], f"{m['dir'][0]} (y {m['dir'][1]})", f"{m['caixa'][0]}–{m['caixa'][1]}", f"{m['caixa'][2]}–{m['caixa'][3]}"]
    for i, v in enumerate(vals): d.text((xs[i], y), str(v), fill="black", font=FN)
im.save(N / "comparacoes/H11b_HUD_D1_tabela_margens.png"); print("H11b_HUD_D1_tabela_margens.png", im.size)
cel = []
for rot, gg, b, z, larg in (("JP", JP[0](), JP[1](), JP[2](), 16), ("v13", G12, B2, R / "d1_bd_zano_v13.png", 24), ("v14", G12, B2, R / "d1_bd_zano_v14.png", 24)):
    for vi in (0, 2, 4):
        h = hud(gg, b, z, 101, vi, larg).crop((392, 140, 480, 212))
        cel.append((f"{rot} {vi} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H11c_HUD_D1_v14_nativo.png", "Resolução nativa do PSP (1×) e 2× — JP × v13 × v14 (vidas 0, 2, 4)", "", cel, 176, 144, ncol=6)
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
for rot, pasta in (("v13 (H25)", "H25_hud_d1_v13"), ("v14 (H26)", "H26_hud_d1_v14")):
    if not (X / pasta / "f").exists(): continue
    fs = quadros(pasta)[:4]
    for f in fs: cel.append((f"{rot} — {Path(f).name.split('_')[0]}", Image.open(f).convert("RGB").crop((392, 140, 480, 212)).resize((440, 360), Image.NEAREST)))
    for _ in range(4 - len(fs)): cel.append((rot + " — (sem quadro)", None))
if cel:
    folha("H11d_HUD_D1_v14_capturas_PPSSPP.png", "Capturas REAIS do PPSSPP (5×) — v13 × v14",
          "Minijogo do Disco 2 com as texturas do Disco 1 + envpsp.dat com o registro das vidas 452,176,24,20. Estados vistos: 3, 2, 1, 0; 4 e 5 só simulação.",
          cel, 440, 360, ncol=4)
