#!/usr/bin/env python3
"""Retomada 16/11: folha do balão vermelho do HUD do Disco 1 — JP × anterior (v6) × atual (v8) × corrigida (v9) ×
alternativa (v9, 14 px), vidas 0–5, com guias (eixo de "vidas" em y 188 e centro do número), 1× nativo e capturas reais
do PPSSPP (H19 = v8, H20 = v9)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud, JP  # noqa: E402
from comparacoes import folha  # noqa: E402
R = N / "recursos"; G6 = R / "d1_bd_gbg_v6.png"; B2 = R / "d1_bd_blno_v2.png"
VERS = [("1. JP original", JP[0](), JP[1](), JP[2]()),
        ("2. anterior (v6)", G6, JP[1](), R / "d1_bd_zano_v6.png"),
        ("3. atual (v8)", G6, B2, R / "d1_bd_zano_v8.png"),
        ("4. CORRIGIDA (v9: 7×16, traço reforçado)", G6, B2, R / "d1_bd_zano_v9.png"),
        ("alternativa (v9, 7×14)", G6, B2, R / "d1_bd_zano_v9_alt_14px.png")]
X0, Y0, X1, Y1 = 428, 170, 478, 202
Z = 7
FP = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 13)


def com_guias(im, zano, vi, jp=False):
    im = im.crop((X0, Y0, X1, Y1)).resize(((X1 - X0) * Z, (Y1 - Y0) * Z), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sx = lambda x: (x - X0) * Z; sy = lambda y: (y - Y0) * Z
    if not jp:
        d.line((sx(434), sy(188), sx(461), sy(188)), fill=(0, 255, 255, 220), width=2)          # eixo de "vidas"
        d.rectangle((sx(436), sy(186), sx(460), sy(191)), outline=(0, 200, 255, 160), width=1)  # corpo de "vidas"
    z = np.array(Image.open(zano) if not isinstance(zano, Image.Image) else zano)[20 * vi:20 * vi + 20, :, 3]
    ys = np.where(z.max(1) >= 102)[0]; xs = np.where(z.max(0) >= 102)[0]
    cy = 176 + (ys.min() + ys.max() + 1) / 2
    d.rectangle((sx(453 + xs.min()), sy(176 + ys.min()), sx(453 + xs.max() + 1), sy(176 + ys.max() + 1)), outline=(255, 0, 255, 200), width=2)
    d.line((sx(453 + xs.min()) - 10, sy(cy), sx(453 + xs.max() + 1) + 10, sy(cy)), fill=(255, 0, 255, 230), width=2)
    d.text((sx(453 + xs.min()) - 4, sy(176 + ys.max() + 1) + 2), f"{xs.max() - xs.min() + 1}×{ys.max() - ys.min() + 1}", fill=(255, 255, 255, 255), font=FP)
    im.alpha_composite(ov)
    return im.convert("RGB")


cel = []
for rot, g, b, z in VERS:
    for vi in range(6):
        cel.append((f"{rot} — {vi}", com_guias(hud(g, b, z, 101, vi), z, vi, rot.startswith("1."))))
folha("H5a_HUD_D1_balao_vermelho_0a5.png",
      "Balão vermelho do HUD (Disco 1) — número maior, mais forte, centrado no eixo de “vidas” (7×, simulação, vidas 0–5)",
      ["Ciano = eixo de “vidas” (y 188: corpo das letras y 186–190) e caixa do corpo; magenta = caixa e centro do número (largura×altura em px).",
       "O número é desenhado pelo jogo numa célula FIXA (x 453–468, y 176–195; posição no programa criptografado). “vidas” (fixa) termina em x 459 →",
       "largura máxima 7 px (x 462–468, 2 px de folga); o ganho vem da altura (13 → 16 px), do traço reforçado e de todos os algarismos encostados em x 468."],
      cel, (X1 - X0) * Z, (Y1 - Y0) * Z, ncol=6)

cel = []
for rot, g, b, z in VERS:
    for vi in (0, 3, 5):
        h = hud(g, b, z, 101, vi).crop((392, 140, 480, 212))
        cel.append((f"{rot.split(' (')[0][:22]} 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H5b_HUD_D1_balao_vermelho_nativo.png", "Balão vermelho (Disco 1) — resolução nativa do PSP (1×) e 2×, vidas 0 / 3 / 5", "",
      cel, 176, 144, ncol=6)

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
for rot, pasta in (("atual v8 (H19)", "H19_hud_d1_v8"), ("CORRIGIDA v9 (H20)", "H20_hud_d1_v9")):
    if not (X / pasta).exists(): continue
    fs = quadros(pasta)[:4]
    for f in fs:
        im = Image.open(f).convert("RGB").crop((392, 140, 480, 212))
        cel.append((f"{rot} — {Path(f).name.split('_')[0]}", im.resize((im.width * 5, im.height * 5), Image.NEAREST)))
    for _ in range(4 - len(fs)): cel.append((rot + " — (sem quadro)", None))
folha("H5c_HUD_D1_capturas_PPSSPP.png", "Balão vermelho (Disco 1) — capturas REAIS do PPSSPP (5×)",
      "Minijogo do Disco 2 com as texturas do Disco 1 (o do D1 não abre pelo jogo). Na H20 apareceram 3, 2, 1 e 0; 4 e 5 não ocorrem nesta partida sem itens: só na simulação (H5a).",
      cel, 88 * 5, 72 * 5, ncol=4)
