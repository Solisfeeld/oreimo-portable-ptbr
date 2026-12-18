#!/usr/bin/env python3
"""Retomada 16/11 — bd_pmenu v3 (as 5 palavras pela legenda inglesa): folhas.
  M1a/M1b: Disco 1 e Disco 2, textura inteira 1×: JP · PT atual (v1) · v3;
  M2: os mesmos ampliados 3×;
  M3: cada legenda inglesa × palavra PT v1 × v3, isoladas na MESMA escala (8×), estado selecionado, D1 e D2;
  M4: no jogo (Disco 2, pausa): JP (X4) · PT v1 (L8c) · v3 (X9)."""
import sys
from pathlib import Path
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
V = lambda d: [("JP original", E / f"_trabalho/png/d{d}/jp/image_block__game_sharing__bd_pmenu.gim.png"),
               ("PT anterior (v1)", E / f"RECURSOS_CORRIGIDOS/imagens/d{d}_bd_pmenu_v1.png"),
               ("v3 final", N / f"recursos/d{d}_bd_pmenu_v3.png")]
PAL = [("Continue", "Continuar"), ("Chara select", "Personagens"), ("Title", "Título"), ("Next", "Próximo"), ("Retry", "Repetir")]


def sobre(p, cor=(90, 90, 105)):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


for d in (1, 2):
    cel = [(r, sobre(p)) for r, p in V(d)]
    folha(f"M{d}a_pmenu_v3_D{d}_1x.png", f"Disco {d} — bd_pmenu, 1×: JP · PT atual · v3",
          ["v3: o tratamento do Continuar nas 5 palavras, MESMO corpo (16): espaçamento +1,1, negrito 0,40,",
           "pingos e acentos soltos. Personagens passa da mancha (como o Chara select): no selecionado",
           "aparece inteiro; no normal (vazado) a parte de fora não aparece."], cel, 256, 280, ncol=3)
    cel = [(t, im.resize((768, 840), Image.NEAREST)) for t, im in cel]
    folha(f"M{d}b_pmenu_v3_D{d}_3x.png", f"Disco {d} — bd_pmenu ampliado 3×", "", cel, 768, 840, ncol=3)

cel = []
for li, (en, pt) in enumerate(PAL):
    for d in (1, 2):
        jp, v1, v3 = (p for _, p in V(d))
        y = li * 56
        cel.append((f"D{d} — legenda JP “{en}” (8×)", sobre(jp, (60, 60, 60)).crop((128 + 14, y + 28, 128 + 114, y + 50)).resize((800, 176), Image.NEAREST)))
        cel.append((f"D{d} — PT v1 “{pt}” (8×)", sobre(v1, (60, 60, 60)).crop((128 + 14, y + 15, 128 + 114, y + 37)).resize((800, 176), Image.NEAREST)))
        cel.append((f"D{d} — NOVA v3 “{pt}” (8×)", sobre(v3, (60, 60, 60)).crop((128 + 14, y + 15, 128 + 114, y + 37)).resize((800, 176), Image.NEAREST)))
folha("M3_legendas_x_pt_8x.png", "Legenda inglesa do JP × palavra PT (v1 e v3), mesma escala 8×, estado selecionado", "",
      cel, 800, 176, ncol=3)

caps = [("JP (X4)", X / "X4_minijogo_d2_jp/sh/061_pausa_0.png"), ("PT v1 (L8c)", X / "L8c_minijogo_depois/sh/056_pausa_1.png"),
        ("v3 final (X11)", X / "X11_pmenu_v3_d2/sh/062_pausa_1.png")]
caps = [(t, p) for t, p in caps if p.exists()]
if caps:
    cel = [(t + " — pausa (1×)", Image.open(p).convert("RGB").crop((30, 100, 450, 175))) for t, p in caps]
    cel += [(t.replace("(1×)", "(3×)"), im.resize((1260, 225), Image.NEAREST)) for t, im in cel]
    folha("M4_pmenu_v3_jogo.png", "Disco 2 — pausa do minijogo no PPSSPP (Continuar · Personagens · Título)",
          "Próximo e Repetir (fim de fase) não capturados: conferidos só na textura.", cel, 1260, 225, ncol=1)
print("ok")
