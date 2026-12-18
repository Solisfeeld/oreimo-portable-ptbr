#!/usr/bin/env python3
"""Retomada 16/11: "Pegou!" — JP × v4 × A × B × referências 1 e 2 (imagens do Mike, só referência) × NOVA candidata
(Nunito Black — a fonte da referência 2 —, área +7 px/lado, altura 90 % do "Get!" na mesma linha de base: compressão 75 %).
H23a: 1× nativo; H23b: 3× nos 3 contextos; H23c: letras sem efeitos (6×) + referências."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
E = N.parent
sys.path.insert(0, str(N / "scripts")); sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
from comparacoes import folha  # noqa: E402
from textura_jp import textura  # noqa: E402
I6, I7 = N / "_intermediarias/pegou_v6", N / "_intermediarias/pegou_v7"
CTX = [("D1", "CUT_ORN05", "verde/escuro"), ("D1", "CUT_ORN10", "verde/azul"), ("D2", "CUT_ORN113", "laranja/personagem")]
VERS = [("JP Get!", None, None), ("v4", "PRESERVADA", ("nunito", (0, 0), 1.0)), ("A", I6 / "opcaoA_nunito_alarga7", ("nunito", (7, 7), 1.0)),
        ("B Fredoka", I6 / "opcaoB_fredoka_alarga7", ("fredoka", (7, 7), 1.0)), ("NOVA (Nunito, 75 %)", I7 / "nova_nunito_a90", ("nunito", (7, 7), 0.9))]
def img(p, d, k):
    if p is None: return textura(int(d[1]), f"image_cutin/{k}.gim").convert("RGBA")
    if p == "PRESERVADA": return Image.open(N / "recursos/pegou_v4" / d.lower() / f"{k}.png").convert("RGBA")
    return Image.open(p / d / f"{k}.png").convert("RGBA")
def sobre(im, cor=(60, 60, 70)): b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")
cel = []
for rot, p, _ in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} · {ctx}", sobre(img(p, d, k))))
folha("H23a_Pegou_nova_nativo.png", "“Pegou!” — resolução NATIVA do PSP (1×): JP × v4 × A × B × NOVA candidata",
      ["NOVA = Nunito Black (a base mais fiel ao “Get!” entre as disponíveis; silhueta mais próxima também da sua referência 2), área da palavra",
       "+7 px de cada lado e altura 90 % do “Get!” na mesma linha de base → compressão 75 % (v4 59 %, A 67 %). Contorno, sombra, degradê e “g” compacto iguais."],
      cel, 200, 128, ncol=3)
cel = []
for rot, p, _ in VERS:
    for d, k, ctx in CTX:
        cel.append((f"{rot} — {ctx}", sobre(img(p, d, k)).crop((0, 64, 128, 128)).resize((384, 192), Image.NEAREST)))
folha("H23b_Pegou_nova_3x.png", "“Pegou!” — JP × v4 × A × B × NOVA nos 3 contextos (3×)", "", cel, 384, 192, ncol=3)
import refazer_pegou as rp, ornamentos as o  # noqa: E402
est = o.estilo_get(5, None)
def ref(p):
    a = Image.open(p).convert("RGB"); return a.resize((a.width * 2, a.height * 2), Image.LANCZOS)
cel = [("referência 1 (sua imagem; sem correspondência convincente nas fontes disponíveis)", ref(E / "_trabalho/pegou_v5/ref1_mike.png")),
       ("referência 2 (sua imagem; silhueta mais próxima: Nunito Black 0,73, mas terminais cortados e “!” afunilado — não é a mesma fonte)", ref(E / "_trabalho/pegou_v5/ref2_mike.png")),
       ("JP “Get!” — preenchimento (6×)", Image.fromarray((np.pad(est["miolo"].astype(float)[64:128], 2) * 255).astype(np.uint8)).resize((132 * 6, 68 * 6), Image.NEAREST).convert("RGB"))]
for rot, p, cfg in VERS[1:]:
    rp.FONTE_SEL, rp.ALARGA, rp.ALTURA = cfg
    cl, _, _ = rp.camada(est, 1.0, 24, 0.85, 2.0)
    cel.append((f"{rot} — letras sem efeitos (6×)", Image.fromarray((np.pad(np.clip(cl[64:128], 0, 1), 2) * 255).astype(np.uint8)).resize((132 * 6, 68 * 6), Image.NEAREST).convert("RGB")))
folha("H23c_Pegou_nova_desenho.png", "“Pegou!” — referências 1 e 2 (só referência) e desenho das letras sem efeitos (CUT_ORN05, 6×)",
      "Conferir e (abertura e perna), g (compacto), o (redondo), P, u e ! (haste e ponto).", cel, 792, 408, ncol=2)
