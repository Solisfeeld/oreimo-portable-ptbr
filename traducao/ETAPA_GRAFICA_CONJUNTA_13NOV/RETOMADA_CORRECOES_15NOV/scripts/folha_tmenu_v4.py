#!/usr/bin/env python3
"""Retomada 16/11 — botões Iniciar/Ajuda/Sair (bd_tmenu) v4: folhas por disco (JP · v3 · v4) + letras sem mancha.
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
         ("v3", N / "recursos/d1_bd_tmenu_v3.png"),
         ("NOVA v4 (peso ajustado à mão)", N / "recursos/d1_bd_tmenu_v4.png")],
     2: [("JP original", E / "_trabalho/png/d2/jp/image_block__title__bd_tmenu.gim.png"),
         ("v3", N / "recursos/d2_bd_tmenu_v3.png"),
         ("NOVA v4 (peso ajustado à mão)", N / "recursos/d2_bd_tmenu_v4.png")]}
LARG = {1: "traço (mediana): JP 3,0 · 3,0 · 3,0 | v3 4,5 · 4,5 · 4,5 | v4 3,2 · 3,5 · 3,25 px — ocupação: JP 0,33 · 0,34 · 0,51 | v3 0,52 · 0,48 · 0,51 | v4 0,39 · 0,34 · 0,36",
        2: "traço (mediana): JP 3,2 · 3,0 · 3,0 | v3 4,5 · 4,5 · 4,5 | v4 3,5 · 3,3 · 3,0 px — ocupação: JP 0,36 · 0,36 · 0,50 | v3 0,58 · 0,54 · 0,60 | v4 0,37 · 0,34 · 0,38"}


def sobre(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (90, 90, 105, 255)); b.alpha_composite(im); return b.convert("RGB")


def guias(im, z):
    """linhas horizontais a cada 8 px (da textura) para ver a inclinação"""
    im = im.resize((im.width * z, im.height * z), Image.NEAREST); d = ImageDraw.Draw(im)
    for y in range(0, im.height, 8 * z): d.line((0, y, im.width, y), fill=(255, 90, 90))
    return im


for d in (1, 2):
    cel = [(rot, sobre(p)) for rot, p in V[d]]
    folha(f"B{d}a_v4_botoes_D{d}_textura.png", f"Disco {d} — bd_tmenu, textura 1×",
          ["v4: contornos da v3 afinados letra a letra; miolo do a aberto;",
           "maiúscula 19 → 20 px; mesmas manchas da v3; texto reto.",
           "Larguras: Iniciar 66 · Ajuda 58 · Sair 42 px."] + [x.strip() for x in LARG[d].replace(" — ", "|").split("|") if x.strip()][:1] + ["v3 / v4 / ocupação: ver LEIA-ME"],
          cel, 256, 168, ncol=3)
    cel = [(f"{rot} (3×, guias a cada 8 px)", guias(sobre(p), 3)) for rot, p in V[d]]
    folha(f"B{d}b_v4_botoes_D{d}_zoom.png", f"Disco {d} — botões ampliados 3× (branco e {'verde' if d == 1 else 'rosa'})", "",
          cel, 768, 504, ncol=2)

# no jogo (Disco 2)
caps = [("JP original (X4)", X / "X4_minijogo_d2_jp/sh/016_titulo_iniciar.png"),
        ("v3 (X6)", X / "X6_tmenu_v3_d2/sh/016_titulo_iniciar.png"),
        ("NOVA v4 (X7b)", X / "X7b_tmenu_v4_d2/sh/016_titulo_iniciar.png")]
caps2 = [(r, Path(str(p).replace("016_titulo_iniciar", "017_titulo_ajuda").replace("010_titulo_iniciar", "011_titulo_ajuda"))) for r, p in caps]
if all(p.exists() for _, p in caps + caps2):
    cel = []
    for (r, p), (_, p2) in zip(caps, caps2):
        a = Image.open(p).convert("RGB").crop((30, 185, 450, 245)); b = Image.open(p2).convert("RGB").crop((30, 185, 450, 245))
        c = Image.new("RGB", (420, 124), (255, 255, 255)); c.paste(a, (0, 0)); c.paste(b, (0, 64))
        cel.append((f"{r} — Iniciar / Ajuda selecionado (1×)", c))
    folha("B2c_v4_botoes_D2_jogo_1x.png", "Disco 2 — título do minijogo no PPSSPP (1×)", "Linha de cima: Iniciar selecionado; de baixo: Ajuda selecionado.",
          cel, 420, 124, ncol=2)
    cel = [(t, im.resize((im.width * 3, im.height * 3), Image.NEAREST)) for t, im in [(x.replace("(1×)", "(3×)"), y) for x, y in cel]]
    folha("B2d_v4_botoes_D2_jogo_3x.png", "Disco 2 — título do minijogo no PPSSPP (3×)", "", cel, 1260, 372, ncol=1)
else:
    print("capturas do jogo incompletas:", [str(p) for _, p in caps + caps2 if not p.exists()])
# só as letras (sem a mancha): cobertura da tinta clara sobre fundo neutro, coluna branca, 1× e 5×
import numpy as np
def letras(p):
    a = np.array(Image.open(p).convert("RGBA")).astype(float)
    c = a[..., :3].mean(-1) / 255 * (a[..., 3] / 255)
    c = np.where(c > 0.25, c, 0)[:168, :128]
    return Image.fromarray((45 + c * 210).astype(np.uint8)).convert("RGB")
cel = []
for d in (1, 2):
    for rot, p in V[d]:
        im = letras(p); cel.append((f"Disco {d} — {rot} (5×)", im.resize((640, 840), Image.NEAREST)))
folha("B4_v4_letras_sem_mancha.png", "Só as letras, sem a mancha preta (coluna branca, 5×): JP · v3 · v4",
      "Peso real da tinta: o katakana tem traço fino e uniforme (3 px); a v3 (4,5 px) era densa; a v4 (3–3,5 px) acompanha o japonês.",
      cel, 640, 840, ncol=3)
print("ok")
