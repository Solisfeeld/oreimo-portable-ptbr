#!/usr/bin/env python3
"""Retomada 16/11 — "Continuar" (bd_pmenu, linha 0) v2: folhas.
  C1: botões na resolução nativa (1×) — JP (つづける / Continue) · PT atual (v1) · NOVA v2, normal e selecionado, D1 e D2;
  C2: os mesmos ampliados 4×;
  C3: "Continue" (legenda inglesa do JP) × "Continuar" v1 × v2, isolados, MESMA escala (8×), D1 e D2;
  C4: no jogo (Disco 2, pausa): JP (X4) · PT v1 (L8c) · v2 (X8), 1× e 3×."""
import sys
from pathlib import Path
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
V = lambda d: [("JP original", E / f"_trabalho/png/d{d}/jp/image_block__game_sharing__bd_pmenu.gim.png"),
               ("PT atual (v1)", E / f"RECURSOS_CORRIGIDOS/imagens/d{d}_bd_pmenu_v1.png"),
               ("NOVA v2", N / f"recursos/d{d}_bd_pmenu_v2.png")]


def sobre(p, cor=(90, 90, 105)):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


cel = [(f"Disco {d} — {r}", sobre(p).crop((0, 0, 256, 56))) for d in (1, 2) for r, p in V(d)]
folha("C1_continuar_v2_1x.png", "“Continuar” — botão na resolução nativa (1×): normal e selecionado",
      ["Escala e peso da legenda inglesa “Continue” (não do katakana); palavra centrada; reta; manchas da v1 (= JP).",
       "v2: espaçamento −0,1 → +1,1 px, negrito 0,25 → 0,40 e pingo do i separado da haste; os outros 4 botões intactos."],
      cel, 256, 56, ncol=3)
cel = [(t, im.resize((1024, 224), Image.NEAREST)) for t, im in cel]
folha("C2_continuar_v2_4x.png", "“Continuar” — botões ampliados 4×", "", cel, 1024, 224, ncol=1)

cel = []
for d in (1, 2):
    for r, p, box in ((("JP — legenda “Continue”"), V(d)[0][1], (128 + 16, 28, 128 + 112, 48)),
                      ("PT atual (v1) — “Continuar”", V(d)[1][1], (128 + 16, 15, 128 + 112, 35)),
                      ("NOVA v2 — “Continuar”", V(d)[2][1], (128 + 16, 15, 128 + 112, 35))):
        cel.append((f"Disco {d} — {r} (8×)", sobre(p, (60, 60, 60)).crop(box).resize((768, 160), Image.NEAREST)))
folha("C3_continue_x_continuar_8x.png", "“Continue” (JP) × “Continuar” — mesma escala (8×), estado selecionado",
      ["Continue JP: maiúscula 15/14 px, altura-x 12/11, haste 4/3 px, vão ~1 px, cobertura 0,56–0,59 (D1/D2).",
       "v1: maiúscula 15, altura-x 12, haste 3, letras encostadas, pingo do i fundido, cobertura 0,64–0,65.",
       "v2: maiúscula 14–15, altura-x 12, haste 4, 9 letras com vão 1,0 px, pingo solto, cobertura 0,57–0,60."],
      cel, 768, 160, ncol=1)

caps = [("JP (X4) — pausa", X / "X4_minijogo_d2_jp/sh/061_pausa_0.png"),
        ("PT v1 (L8c) — pausa", X / "L8c_minijogo_depois/sh/056_pausa_1.png"),
        ("NOVA v2 (X8) — pausa", X / "X8_pmenu_v2_d2/sh/062_pausa_1.png")]
caps = [(t, p) for t, p in caps if p.exists()]
if caps:
    cel = [(t + " (1×)", Image.open(p).convert("RGB").crop((30, 100, 450, 175))) for t, p in caps]
    cel += [(t.replace("(1×)", "(3×)"), im.crop((0, 0, 160, 75)).resize((480, 225), Image.NEAREST)) for t, im in cel]
    folha("C4_continuar_v2_jogo.png", "Disco 2 — pausa do minijogo no PPSSPP (Continuar selecionado)", "", cel, 480, 225, ncol=3)
print("ok")
