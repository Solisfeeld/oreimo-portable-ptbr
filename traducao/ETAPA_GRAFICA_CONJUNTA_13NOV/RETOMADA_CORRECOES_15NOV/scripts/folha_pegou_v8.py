#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" — JP × referência "Peguei!" (só referência) × v4 preservada × B (Fredoka) × NOVA candidata
(Fredoka 700 corte estreito, minúsculas ×1,07 — proporção da referência —, altura 95 %, área +7 px/lado, compressão 86 %).
H24a: 1× nativo; H24b: 3× nos 3 contextos; H24c: letras sem efeitos (6×) + referência; H24d: e/g/o/! ampliados."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
CTX = [("D1", "CUT_ORN05", "verde/escuro"), ("D1", "CUT_ORN10", "verde/azul"), ("D2", "CUT_ORN113", "laranja/personagem")]
VERS = [("JP Get!", None), ("v4 preservada", "V4"), ("B (Fredoka estreita)", N / "_intermediarias/pegou_v6/opcaoB_fredoka_alarga7"),
        ("NOVA", N / "_intermediarias/pegou_v8/fredoka_min107_a95")]
def img(p, d, k):
    if p is None: return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA")
    if p == "V4": return Image.open(N / "recursos/pegou_v4" / d.lower() / f"{k}.png").convert("RGBA")
    return Image.open(p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")
ref = Image.open(E / "_trabalho/pegou_v5/ref3_peguei_mike.png").convert("RGB")
cel = []
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} · {ctx}", sobre(img(p, d, k))))
folha("H24a_Pegou_v8_nativo.png", "“Pegou!” — resolução NATIVA do PSP (1×): JP × v4 × B × NOVA (avaliar primeiro)",
      ["NOVA: Fredoka 700 no corte ESTREITO (desenhado — mantém o peso das hastes), minúsculas ampliadas por igual ×1,07 (0,77 da maiúscula,",
       "como na referência “Peguei!”), altura 95 % do “Get!” na mesma linha de base, área +7 px/lado → compressão só 86 % (v4 59 %). Efeitos do jogo intactos."],
      cel, 230, 128, ncol=3)
cel = [("referência “Peguei!” (sua imagem; só referência de peso e construção)", ref)]
for rot, p in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx}", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
folha("H24b_Pegou_v8_3x.png", "“Pegou!” — referência × JP × v4 × B × NOVA nos 3 contextos (3×)", "", cel, 384, 192, ncol=3)
import refazer_pegou as rp, ornamentos as o, pegou_v5 as pv  # noqa: E402
est = o.estilo_get(5, None)
def letras(cfg):
    fonte, alarga, altura, mins = cfg
    if fonte == "fredoka_v8":
        pv.prepara_v8(mins, 75)
    rp.FONTE_SEL, rp.ALARGA, rp.ALTURA = fonte, alarga, altura
    cl, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0)
    return cl
cel = [("JP “Get!” — preenchimento (6×)", Image.fromarray((np.pad(est["miolo"].astype(float)[64:128], 2) * 255).astype(np.uint8)).resize((132 * 6, 68 * 6), Image.NEAREST).convert("RGB"))]
mascaras = {}
for rot, cfg in (("v4", ("nunito", (0, 0), 1.0, 1.0)), ("B (Fredoka estreita)", ("fredoka", (7, 7), 1.0, 1.0)), ("NOVA", ("fredoka_v8", (7, 7), 0.95, 1.07))):
    cl = letras(cfg); mascaras[rot] = cl
    cel.append((f"{rot} — letras sem efeitos (6×)", Image.fromarray((np.pad(np.clip(cl[64:128], 0, 1), 2) * 255).astype(np.uint8)).resize((132 * 6, 68 * 6), Image.NEAREST).convert("RGB")))
folha("H24c_Pegou_v8_letras.png", "“Pegou!” — desenho das letras sem contorno nem sombra (CUT_ORN05, 6×)",
      "A qualidade tem de estar no desenho: hastes cheias, miolos pequenos e limpos, “e”/“g”/“o”/“u” do mesmo peso, “!” grosso com ponto redondo.",
      cel, 792, 408, ncol=2)
cel = []
for rot in ("v4", "B (Fredoka estreita)", "NOVA"):
    cl = mascaras[rot]
    xs = np.where((cl[60:128] > 0.1).any(0))[0]
    sub = np.pad(np.clip(cl[76:126, xs.min():xs.max() + 1], 0, 1), 2)
    cel.append((f"{rot} — P e g o u ! inteiros (8×)", Image.fromarray((sub * 255).astype(np.uint8)).resize((sub.shape[1] * 8, sub.shape[0] * 8), Image.NEAREST).convert("RGB")))
folha("H24d_Pegou_v8_detalhe.png", "“Pegou!” — palavra inteira sem efeitos, ampliada 8× (e, g, o, u e ! em detalhe)", "", cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=1)
