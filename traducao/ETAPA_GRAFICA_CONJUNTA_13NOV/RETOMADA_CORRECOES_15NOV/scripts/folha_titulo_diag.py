#!/usr/bin/env python3
"""Retomada 16/11 — menu principal (sg_title_select): folhas do DIAGNÓSTICO (só leitura, nada é gerado para o jogo).
  D1_textura_D{d}_1x : textura inteira 1× sobre cinza (para ver o contorno branco): JP · EN · PT atual;
  D2_estados_D{d}_3x : cada opção, estado sem mancha (normal / desativado) e com mancha (selecionado), JP × PT, 3×,
                       linha vermelha HORIZONTAL pelo centro da palavra PT (mostra a inclinação embutida);
  D3_contorno_8x     : contorno branco do estado sem mancha, JP × PT, 8× (D1 e D2);
  D4_jogo_D{d}       : no PPSSPP (T1_titulo_*), JP · EN · PT, menu 1× e 2×, e o contorno sobre a ilustração 4×."""
import sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw
N = Path(__file__).resolve().parent.parent; E = N.parent
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
F = "image_title__image_title__sg_title_select.gim.gz.png"
tex = lambda d, v: Image.open(E / f"_trabalho/png/d{d}/{v}/{F}").convert("RGBA")
LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
NOMES = ["Continuar", "Novo jogo", "Instalar", "Extras", "Opções", "Conexão de dados"]
ANG = [-2.1, 2.1, 10.9, -4.6, 2.1, 1.0]          # imagens_texto.tela_titulo (rotação aplicada ao PT)
EST = {0: "normal — SEM mancha (preto + contorno branco)", 1: "selecionado — COM mancha (branco)",
       2: "confirmação — COM mancha (verde D1 / laranja D2)", 3: "desativado — SEM mancha (cinza + contorno branco)"}


def sobre(im, cor=(90, 90, 105)):
    b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


def guia(im, z, cel_rgba):
    """linha horizontal vermelha no centro da tinta (alfa>0) da célula — referência de 'reto'"""
    a = np.array(cel_rgba)[..., 3] > 0
    ys = np.nonzero(a.any(1))[0]
    if not len(ys): return im
    d = ImageDraw.Draw(im); y = int((ys.min() + ys.max() + 1) / 2 * z)
    d.line((0, y, im.width, y), fill=(230, 0, 0), width=2); return im


for d in (1, 2):
    cel = [(f"Disco {d} — {r}", sobre(tex(d, v)).crop((0, 0, 470, 366))) for r, v in (("JP original", "jp"), ("EN original (= JP)", "en"), ("PT atual", "pt"))]
    folha(f"D1_titulo_textura_D{d}_1x.png", f"Disco {d} — sg_title_select, textura 1× sobre cinza (o branco do contorno aparece)",
          ["Colunas: 0 normal (sem mancha) · 1 selecionado (mancha) · 2 confirmação (mancha colorida) · 3 desativado (sem mancha, só Continuar).",
           "EN idêntica ao JP (0 px diferentes): a versão inglesa não traduziu o menu principal."], cel, 470, 366, ncol=3)
    cel = []
    z = 3
    for li, (ya, yb) in enumerate(LINHAS):
        for ci in ((0, 1, 3) if li == 0 else (0, 1)):
            xa, xb = COLS[ci]
            for r, v in (("JP", "jp"), ("PT", "pt")):
                c = tex(d, v).crop((xa, ya, xb, yb))
                im = sobre(c).resize(((xb - xa) * z, (yb - ya) * z), Image.NEAREST)
                if v == "pt": im = guia(im, z, c)
                cel.append((f"{r} {NOMES[li]} — est.{ci}" + (f" (girado {ANG[li]:+.1f}°)" if v == "pt" else ""), im))
    folha(f"D2_titulo_estados_D{d}_3x.png", f"Disco {d} — cada opção por estado, JP × PT atual, 3× (linha vermelha = horizontal)",
          ["est.0 = normal SEM mancha (preto + contorno branco) · est.1 = selecionado COM mancha · est.3 = desativado SEM mancha (cinza + contorno).",
           "PT atual: cada palavra foi GIRADA pelo ângulo medido no JP (imagens_texto.tela_titulo, ANG) — a linha vermelha mostra o desvio."],
          cel, 120 * z, 63 * z, ncol=4)

cel = []
for d in (1, 2):
    for r, v, box in (("JP — つづきから/Continue, normal", "jp", (8, 10, 58, 34)), ("PT — Continuar, normal", "pt", (8, 14, 58, 38)),
                      ("JP — desativado (cinza)", "jp", (362, 10, 412, 34)), ("PT — desativado (cinza)", "pt", (362, 14, 412, 38))):
        cel.append((f"D{d} {r} (8×)", sobre(tex(d, v), (60, 60, 60)).crop(box).resize((400, 192), Image.NEAREST)))
folha("D3_titulo_contorno_8x.png", "Contorno branco dos estados SEM mancha — JP × PT, 8× sobre cinza escuro",
      ["JP: ~1 px branco sólido + ~1 px suavizado (alfa 252 → 237 → 108 → 5 da letra para fora), sem brilho nem sombra.",
       "PT: mesma largura (alfa 240 → 214 → 116 → 36 → 5): um pouco menos opaco e com um anel cinza fraco a ~3 px."],
      cel, 400, 192, ncol=4)

for d in (1, 2):
    cel = []
    for r, v in (("JP", "jp"), ("EN", "en"), ("PT", "pt")):
        p = X / f"T1_titulo_d{d}_{v}/sh/p0_inicial_00.png"
        if not p.exists(): continue
        im = Image.open(p).convert("RGB")
        cel.append((f"{r} — menu (1×)", im.crop((130, 125, 480, 255)).resize((700, 260), Image.NEAREST) if False else im.crop((130, 125, 480, 255))))
        cel.append((f"{r} — menu (2×)", im.crop((130, 125, 480, 255)).resize((700, 260), Image.NEAREST)))
        cel.append((f"{r} — contorno sobre a ilustração (4×)", im.crop((135, 140, 235, 205)).resize((400, 260), Image.NEAREST)))
    if cel:
        folha(f"D4_titulo_jogo_D{d}.png", f"Disco {d} — tela de título no PPSSPP (opção inicial), JP · EN · PT atual",
              ["O motor copia cada célula sem girar nem escalar (casamento: ângulo 0°, escala 1,00, correlação 0,93–1,00).",
               "A inclinação vista no jogo é a desenhada na textura; o contorno branco só aparece onde o rótulo passa sobre a ilustração."],
              cel, 700, 260, ncol=3)
print("ok")
