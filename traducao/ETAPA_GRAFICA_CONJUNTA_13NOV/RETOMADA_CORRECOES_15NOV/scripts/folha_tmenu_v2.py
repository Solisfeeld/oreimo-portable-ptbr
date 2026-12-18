#!/usr/bin/env python3
"""Retomada 16/11 — botões Iniciar/Ajuda/Sair (bd_tmenu) v2: folhas por disco.
  B1a / B2a: textura 1× e 3× — JP · PT atual (D1: entrega; D2: F14) · v1 (candidata anterior) · v2 — branco e verde/rosa;
  B2b: no jogo (Disco 2, título do minijogo, opção 1 selecionada) — JP (X4) · PT atual F14 (L8 antes) · v1 (L8b) · v2 (X5),
       1× e 3×; o Disco 1 não abre o minijogo → só textura."""
import glob, sys
from pathlib import Path
from PIL import Image, ImageDraw
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402

V = {1: [("JP original", E / "_trabalho/png/d1/jp/image_block__title__bd_tmenu.gim.png"),
         ("PT atual (entrega D1)", E / "_trabalho/png/d1/pt/image_block__title__bd_tmenu.gim.png"),
         ("v1 (candidata anterior)", E / "RECURSOS_CORRIGIDOS/imagens/d1_bd_tmenu_v1.png"),
         ("NOVA v2", N / "recursos/d1_bd_tmenu_v2.png")],
     2: [("JP original", E / "_trabalho/png/d2/jp/image_block__title__bd_tmenu.gim.png"),
         ("PT atual (F14)", E / "_trabalho/png/d2/pt/image_block__title__bd_tmenu.gim.png"),
         ("v1 (candidata anterior)", E / "RECURSOS_CORRIGIDOS/imagens/d2_bd_tmenu_v1.png"),
         ("NOVA v2", N / "recursos/d2_bd_tmenu_v2.png")]}
LARG = {1: "JP: スタート 66 · ヘルプ 56 · やめる 55 | PT atual 54 · 47 · 33 | v1 52 · 46 · 31 | v2 66 · 56 · 54 px",
        2: "JP: スタート 67 · ヘルプ 56 · やめる 55 | PT atual 56 · 49 · 35 | v1 55 · 47 · 33 | v2 67 · 56 · 54 px"}


def sobre(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (90, 90, 105, 255)); b.alpha_composite(im); return b.convert("RGB")


def guias(im, z):
    """linhas horizontais a cada 8 px (da textura) para ver a inclinação"""
    im = im.resize((im.width * z, im.height * z), Image.NEAREST); d = ImageDraw.Draw(im)
    for y in range(0, im.height, 8 * z): d.line((0, y, im.width, y), fill=(255, 90, 90))
    return im


for d in (1, 2):
    cel = [(rot, sobre(p)) for rot, p in V[d]]
    folha(f"B{d}a_botoes_D{d}_textura.png", f"Disco {d} — bd_tmenu (Iniciar/Ajuda/Sair), textura 1× e 3× com guias horizontais",
          ["TIPO B (reto): no JP o texto é reto (Start/Help/Exit e o traço de スタート a 0°) e o jogo desenha o botão sem rotação;",
           "a mancha é a mesma pincelada do JP (eixo ≈ +4°) e fica como está. PT atual e v1: palavra girada +1,2° / +3,9° / −3,0°; v2: reta.",
           "Larguras do texto principal — " + LARG[d]],
          cel, 256, 168, ncol=4)
    cel = [(f"{rot} (3×, guias a cada 8 px)", guias(sobre(p), 3)) for rot, p in V[d]]
    folha(f"B{d}b_botoes_D{d}_zoom.png", f"Disco {d} — botões ampliados 3× (branco e {'verde' if d == 1 else 'rosa'})", "",
          cel, 768, 504, ncol=2)

# no jogo (Disco 2)
caps = [("JP original (X4)", X / "X4_minijogo_d2_jp/sh/016_titulo_iniciar.png"),
        ("PT atual F14 (L8 antes)", X / "L8_minijogo_antes/sh/010_titulo_iniciar.png"),
        ("v1 (L8b)", X / "L8b_minijogo_depois/sh/010_titulo_iniciar.png"),
        ("NOVA v2 (X5)", X / "X5_tmenu_v2_d2/sh/016_titulo_iniciar.png")]
caps2 = [(r, Path(str(p).replace("016_titulo_iniciar", "017_titulo_ajuda").replace("010_titulo_iniciar", "011_titulo_ajuda"))) for r, p in caps]
if all(p.exists() for _, p in caps + caps2):
    cel = []
    for (r, p), (_, p2) in zip(caps, caps2):
        a = Image.open(p).convert("RGB").crop((30, 185, 450, 245)); b = Image.open(p2).convert("RGB").crop((30, 185, 450, 245))
        c = Image.new("RGB", (420, 124), (255, 255, 255)); c.paste(a, (0, 0)); c.paste(b, (0, 64))
        cel.append((f"{r} — Iniciar / Ajuda selecionado (1×)", c))
    folha("B2c_botoes_D2_jogo_1x.png", "Disco 2 — título do minijogo no PPSSPP (1×)", "Linha de cima: Iniciar selecionado; de baixo: Ajuda selecionado.",
          cel, 420, 124, ncol=2)
    cel = [(t, im.resize((im.width * 3, im.height * 3), Image.NEAREST)) for t, im in [(x.replace("(1×)", "(3×)"), y) for x, y in cel]]
    folha("B2d_botoes_D2_jogo_3x.png", "Disco 2 — título do minijogo no PPSSPP (3×)", "", cel, 1260, 372, ncol=1)
else:
    print("capturas do jogo incompletas:", [str(p) for _, p in caps + caps2 if not p.exists()])
print("ok")
