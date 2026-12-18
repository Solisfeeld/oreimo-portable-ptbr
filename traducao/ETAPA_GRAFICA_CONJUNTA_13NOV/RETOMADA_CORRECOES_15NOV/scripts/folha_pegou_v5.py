#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" — amostra das propostas tipográficas nos 3 contextos (D1 CUT_ORN05 verde/escuro, D1 CUT_ORN10
verde/azul, D2 CUT_ORN113 laranja/personagem). H20a: 4× (contornos); H20b: 1× nativo; H20c: só a palavra (zoom 6× do
miolo, sem efeitos) para comparar P, e, g, o, u, ! com o "Get!"."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
I = N / "_intermediarias/pegou_v5"
CTX = [("D1", "CUT_ORN05", "verde / fundo escuro"), ("D1", "CUT_ORN10", "verde / fundo azul"), ("D2", "CUT_ORN113", "laranja / personagem")]
PROP = [("1. JP “Get!”", None), ("2. v4 Nunito Black (atual)", "nunito"), ("3a. ref. A ≈ Rubik 700", "rubik"),
        ("3b. ref. A ≈ Fredoka 700 estreita", "fredoka"), ("4. ref. B ≈ Nunito 800", "nunito800"),
        ("5. combinada (e/o/! do Get!)", "combinada")]


def img(prop, disco, k):
    if prop is None:
        return textura(int(disco[1]), f"image_cutin/{k}.gim").convert("RGBA")
    return Image.open(I / prop / disco / f"{k}.png").convert("RGBA")


def sobre(im, cor=(60, 60, 70)):
    b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


cel = []
for rot, p in PROP:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx}", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
folha("H20a_Pegou_propostas_3_contextos.png", "“Pegou!” — propostas tipográficas nos 3 contextos (3×; metade de baixo do cut-in)",
      ["Mesmo encaixe, “g” compacto, contorno, sombra, degradê e posição do gerador aprovado (só o desenho das letras muda).",
       "Ref. A (sua 1ª imagem) ≈ Rubik 600–700 / Fredoka 600 estreita; ref. B (2ª) ≈ Nunito 800 (sobreposição 0,74). Base mais fiel ao “Get!”: Nunito (0,71–0,73).",
       "5 = “e” e “!” recortados do próprio “Get!” japonês e “o” feito do bojo do “e” japonês (hastes grossas, horizontais finas); P/g/u da Nunito 900."],
      cel, 384, 192, ncol=3)
cel = []
for rot, p in PROP:
    for d, k, ctx in CTX:
        cel.append((f"{rot.split(' ')[0]} {ctx.split(' /')[0]} 1×", sobre(img(p, d, k))))
folha("H20b_Pegou_propostas_nativo.png", "“Pegou!” — resolução nativa (1×) dos cut-ins (128×128)", "", cel, 128, 128, ncol=9)
# só a palavra: miolo (preenchimento) sem efeitos, pelo canal de cor dominante da letra
cel = []
for rot, p in PROP:
    for d, k, ctx in CTX[:1]:
        a = np.array(sobre(img(p, d, k), (0, 0, 0))).astype(int)[64:128]
        verde = (a[..., 1] > 120) & (a[..., 1] - a[..., 0] > 30) & (a[..., 1] - a[..., 2] > 50)
        m = Image.fromarray((verde * 255).astype(np.uint8)).resize((128 * 6, 64 * 6), Image.NEAREST)
        cel.append((f"{rot} — só o preenchimento verde (6×)", m.convert("RGB")))
folha("H20c_Pegou_desenho_letras.png", "“Pegou!” — desenho das letras (preenchimento verde do CUT_ORN05, sem contorno/sombra, 6×)",
      "Compare P, e, g, o, u e ! com o “Get!”: peso, contraste grosso/fino, aberturas, terminações e o “!”.", cel, 768, 384, ncol=2)
