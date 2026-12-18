#!/usr/bin/env python3
"""Retomada 16/11: folhas do HUD do Disco 1 — JP × PT antes da troca dos algarismos (v6) × PT com algarismos alterados
(recusada) × PT corrigida (glifos JP restaurados: blno v2 + zano v8). Simulação exata (posições medidas no PPSSPP).
  H4a: 7 valores do contador × vidas, 6×, com guias; H4b: algarismos ampliados (10×); H4c: resolução nativa (1× e 2×)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud, JP  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; I = N / "_intermediarias/digitos_v7"
G6 = R / "d1_bd_gbg_v6.png"
VERS = [("1. JP original", JP[0](), JP[1](), JP[2]()),
        ("2. PT antes da troca dos algarismos (v6)", G6, JP[1](), R / "d1_bd_zano_v6.png"),
        ("3. PT com algarismos ALTERADOS (recusada)", G6, I / "d1_bd_blno_v1_ALTERADA_recusada.png", I / "d1_bd_zano_v7_ALTERADA_recusada.png"),
        ("4. PT CORRIGIDA: glifos JP restaurados", G6, R / "d1_bd_blno_v2.png", R / "d1_bd_zano_v8.png")]
CASOS = [(101, 3), (100, 2), (83, 1), (61, 0), (10, 3), (1, 2), (0, 1)]
X0, Y0, X1, Y1 = 398, 150, 476, 200
Z = 6
FP = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 13)


def tinta_cols(blno, d):
    a = np.array(Image.open(blno) if not isinstance(blno, Image.Image) else blno)[12 * d:12 * d + 12, :, 3]
    xs = np.where(a.max(0) >= 102)[0]; return xs.min(), xs.max()


def guias(im, blno, zano, bl, vi, mostrar):
    im = im.crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST).convert("RGBA")
    if not mostrar:
        return im.convert("RGB")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sx = lambda x: (x - X0) * Z; sy = lambda y: (y - Y0) * Z
    # vidas: centro fixo (tinta visível y 182–190 → 186,5) e centro do número
    d.line((sx(434), sy(186.5), sx(472), sy(186.5)), fill=(0, 255, 255, 230), width=2)
    z = np.array(Image.open(zano) if not isinstance(zano, Image.Image) else zano)[20 * vi:20 * vi + 20, :, 3]
    ys = np.where(z.max(1) >= 102)[0]; cy = 176 + (ys.min() + ys.max() + 1) / 2
    d.line((sx(458), sy(cy), sx(472), sy(cy)), fill=(255, 0, 255, 230), width=2)
    # azul: centro de "bloco" (418) e centro do conjunto; espaços
    d.line((sx(418), sy(152), sx(418), sy(178)), fill=(255, 230, 0, 230), width=2)
    xs = []
    for k, c in enumerate(f"{bl:03d}"):
        a, b = tinta_cols(blno, int(c)); xs.append((402 + 10 * k + a, 402 + 10 * k + b))
    cx = (xs[0][0] + xs[2][1] + 1) / 2
    d.line((sx(cx), sy(164), sx(cx), sy(178)), fill=(255, 120, 0, 255), width=2)
    for k in range(2):
        g = xs[k + 1][0] - xs[k][1] - 1
        d.rectangle((sx(xs[k][1] + 1), sy(176.3), sx(xs[k + 1][0]) - 1, sy(177.3)), fill=(255, 60, 60, 255))
        d.text((sx(xs[k][1] + 1 + g / 2) - 4, sy(177.4)), str(g), fill=(180, 0, 0, 255), font=FP)
    d.text((sx(cx) + 4, sy(150.2)), f"{cx - 418:+.1f}", fill=(160, 90, 0, 255), font=FP)
    im.alpha_composite(ov)
    return im.convert("RGB")


cel = []
for rot, g, b, z in VERS:
    for bl, vi in CASOS:
        cel.append((f"{rot.split(':')[0][:44]} — {bl:03d} / {vi}", guias(hud(g, b, z, bl, vi), b, z, bl, vi, True)))
folha("H4a_HUD_D1_glifos_JP_restaurados_guias.png",
      "HUD do quebra-blocos (Disco 1) — algarismos com o desenho ORIGINAL do JP, espaçamento e centralização (6×, simulação)",
      ["Linhas: 1 JP · 2 PT antes da troca dos algarismos (v6) · 3 PT com algarismos alterados (recusada) · 4 PT corrigida (glifos JP pixel a pixel, só reposicionados).",
       "Guias: ciano = centro vertical fixo de “vidas” (186,5); magenta = centro vertical do número; amarelo = centro de “bloco” (418); laranja = centro do",
       "conjunto do contador (desvio escrito em cima); barras vermelhas = espaço entre algarismos (px). “vidas” e “bloco” idênticos à v6 (md5 f15ad6a0…)."],
      cel, (X1 - X0) * Z, (Y1 - Y0) * Z, ncol=7)

# H4b: algarismos ampliados
def tira(tex, n, cw, chh, desl=0):
    t = Image.open(tex).convert("RGBA") if not isinstance(tex, Image.Image) else tex.convert("RGBA")
    out = Image.new("RGBA", (n * (cw + 2), chh), (200, 40, 90, 255))
    for i in range(n):
        out.alpha_composite(t.crop((0, chh * i, cw, chh * i + chh)), (i * (cw + 2), 0))
    return out.convert("RGB")
Zb = 10
linhas = [("bd_blno (contador azul, 0–9; células 10×12) — JP", tira(JP[1](), 10, 10, 12)),
          ("bd_blno — alterada (recusada: colunas removidas, ponta do 4/6 recolhida)", tira(I / "d1_bd_blno_v1_ALTERADA_recusada.png", 10, 10, 12)),
          ("bd_blno — CORRIGIDA: glifos JP idênticos, só deslocados na célula", tira(R / "d1_bd_blno_v2.png", 10, 10, 12)),
          ("bd_zano (vidas, 0–5; células 16×20) — JP", tira(JP[2](), 6, 16, 20)),
          ("bd_zano — v6 (PT antes da troca: JP reduzido a 7×12)", tira(R / "d1_bd_zano_v6.png", 6, 16, 20)),
          ("bd_zano — alterada (recusada: traço engrossado)", tira(I / "d1_bd_zano_v7_ALTERADA_recusada.png", 6, 16, 20)),
          ("bd_zano — CORRIGIDA: desenho JP reduzido a 7×13, centrado com “vidas”", tira(R / "d1_bd_zano_v8.png", 6, 16, 20))]
cel = [(r, im.resize((im.width * Zb, im.height * Zb), Image.NEAREST)) for r, im in linhas]
folha("H4b_HUD_D1_algarismos_ampliados.png", "Algarismos do HUD (Disco 1) ampliados 10× — sobre o vermelho do círculo",
      "As linhas “CORRIGIDA” usam o desenho do JP: no contador azul, pixel a pixel; nas vidas, o mesmo desenho reduzido (sem engrossar nem trocar de fonte).",
      cel, max(im.width for _, im in cel), max(im.height for _, im in cel), ncol=1)

# H4c: resolução nativa
cel = []
for rot, g, b, z in VERS:
    for bl, vi in ((101, 3), (0, 1)):
        h = hud(g, b, z, bl, vi).crop((380, 130, 480, 215))
        cel.append((f"{rot.split(' ')[0]} {['JP', 'v6', 'alterada', 'CORRIGIDA'][int(rot[0]) - 1]} 1×", h)); cel.append(("2×", h.resize((200, 170), Image.NEAREST)))
folha("H4c_HUD_D1_resolucao_nativa.png", "HUD (Disco 1) em resolução nativa do PSP (1×) e 2× — 101/3 e 000/1",
      "1 JP · 2 PT antes da troca dos algarismos (v6) · 3 algarismos alterados (recusada) · 4 CORRIGIDA (glifos JP)", cel, 200, 170, ncol=4)

# H4d: capturas reais do PPSSPP (minijogo do D2 com as texturas do D1): v6 (H18_hud_d1_v6_1a) × corrigida (H19)
import glob
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
def quadros(pasta):
    fs = sorted(glob.glob(str(X / pasta / "f/*_bola_*.png"))) + sorted(glob.glob(str(X / pasta / "f/*partida*.png")))
    vis, prev = [], None
    for f in fs:
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if a[176:196, 453:469].mean() < 60 or (a[165:176, 404:432].min(-1) > 200).sum() < 20: continue
        h = (a[164:196, 400:470].min(-1) > 200).tobytes()
        if h != prev: vis.append(f)
        prev = h
    return vis
cel = []
if (X / "H19_hud_d1_v8").exists():
    for rot, pasta in (("v6 (H18)", "H18_hud_d1_v6_1a"), ("CORRIGIDA (H19)", "H19_hud_d1_v8")):
        fs = quadros(pasta)
        escolha = [fs[i] for i in np.linspace(0, len(fs) - 1, 6).round().astype(int)] if len(fs) >= 6 else fs
        for f in escolha:
            im = Image.open(f).convert("RGB").crop((X0, Y0, X1, Y1))
            cel.append((f"{rot} — {Path(f).name.split('_')[0]}", im.resize((im.width * Z, im.height * Z), Image.NEAREST)))
    folha("H4d_HUD_D1_capturas_PPSSPP.png", "HUD (Disco 1) — capturas REAIS do PPSSPP (6×): v6 × corrigida",
          "Minijogo do Disco 2 com as texturas do Disco 1 (bd_gbg v6, bd_blno v2, bd_zano v8) — o do D1 não abre pelo jogo; quadros com valores diferentes do contador.",
          cel, (X1 - X0) * Z, (Y1 - Y0) * Z, ncol=6)
