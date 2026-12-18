#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" — JP × v4 × opção A (Nunito Black, área alargada 7 px de cada lado) × opção B (Fredoka 700
estreita, área alargada). H22a: 1× nativo (avaliar primeiro); H22b: 3× nos 3 contextos; H22c: só o desenho (máscara 6×)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
I = N / "_intermediarias/pegou_v6"
CTX = [("D1", "CUT_ORN05", "verde / escuro"), ("D1", "CUT_ORN10", "verde / azul"), ("D2", "CUT_ORN113", "laranja / personagem")]
VERS = [("1. JP “Get!”", None, None), ("2. v4 preservada (Nunito Black, 59 %)", "v4_reproducao", ("nunito", (0, 0))),
        ("3. opção A — Nunito Black, área +7 px/lado (67 %)", "opcaoA_nunito_alarga7", ("nunito", (7, 7))),
        ("4. opção B — Fredoka 700 estreita, área +7 px/lado (85 %)", "opcaoB_fredoka_alarga7", ("fredoka", (7, 7)))]
def img(p, d, k): return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA") if p is None else Image.open(I / p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")
cel = []
for rot, p, _ in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot.split(' (')[0].split(' —')[0].split(' “')[0]} · {ctx.split(' /')[0]} {ctx.split('/ ')[1]}", sobre(img(p, d, k))))
folha("H22a_Pegou_v4_A_B_nativo.png", "“Pegou!” — resolução NATIVA do PSP (1×): JP × v4 × opção A × opção B",
      ["Avaliar aqui primeiro. A = Nunito Black (v4) com a palavra menos comprimida (59 % → 67 %); B = Fredoka 700 estreita (85 %, desenho quase natural).",
       "Nas duas, a área da palavra cresce 7 px de cada lado da caixa do “Get!” (contorno a 3–4 px das bordas; nada cortado). Mesmos contorno, sombra, degradê e “g” compacto."],
      cel, 200, 128, ncol=3)
cel = []
for rot, p, _ in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx}", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
folha("H22b_Pegou_v4_A_B_3x.png", "“Pegou!” — JP × v4 × opção A × opção B nos 3 contextos (3×, metade de baixo do cut-in)", "", cel, 384, 192, ncol=3)
# só o desenho das letras (camada do gerador, sem efeitos)
import refazer_pegou as rp, ornamentos as o  # noqa: E402
cel = []
est = o.estilo_get(5, None)
jpm = est["miolo"].astype(float)
cel.append(("JP “Get!” — preenchimento (6×)", Image.fromarray((np.pad(jpm[64:128], 2) * 255).astype(np.uint8)).resize((132 * 6, 68 * 6), Image.NEAREST).convert("RGB")))
for rot, p, cfg in VERS[1:]:
    rp.FONTE_SEL, rp.ALARGA = cfg
    cl, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0)
    cel.append((f"{rot} — letras sem efeitos (6×)", Image.fromarray((np.pad(np.clip(cl[64:128], 0, 1), 2) * 255).astype(np.uint8)).resize((132 * 6, 68 * 6), Image.NEAREST).convert("RGB")))
folha("H22c_Pegou_v4_A_B_desenho.png", "“Pegou!” — desenho das letras sem contorno/sombra (CUT_ORN05, 6×)",
      "Conferir e (perna e abertura), o (redondo), g (compacto), P, u (mesmo peso) e ! (haste e ponto).", cel, 792, 408, ncol=2)
