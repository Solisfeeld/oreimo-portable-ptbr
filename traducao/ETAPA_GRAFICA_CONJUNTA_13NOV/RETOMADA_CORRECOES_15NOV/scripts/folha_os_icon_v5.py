#!/usr/bin/env python3
"""Retomada 17/11 — ESCOLHA / USAR? (os_icon v5): E1 (1×, ícone inteiro), E2 (rótulos 8×), por disco: original JP · PT atual
(v4) · nova v5; e a referência do Mike (ampliação 3× dele) para apoio."""
import sys
from pathlib import Path
from PIL import Image
N = Path(__file__).resolve().parent.parent; E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
V = lambda d: [("original JP", E / f"_trabalho/png/d{d}/jp/image_main__os_icon.gim.png"), ("PT atual (v4)", N / f"recursos/d{d}_os_icon_v4.png"),
               ("NOVA v5", N / f"recursos/d{d}_os_icon_v5.png")]
ICONES = [("SELECT → ESCOLHA", (0, 0, 40, 42)), ("SET? → USAR?", (0, 80, 40, 121))]
ROT = [("SELECT → ESCOLHA", (2, 28, 38, 41)), ("SET? → USAR?", (5, 107, 35, 120))]


def sobre(im, cor=(90, 90, 105)):
    b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im); return b.convert("RGB")


cel = []
for d in (2, 1):
    for nome, cx in ICONES:
        for r, p in V(d):
            im = sobre(Image.open(p).convert("RGBA").crop(cx))
            c = Image.new("RGB", (230, 50), (90, 90, 105)); c.paste(im, (10, 4))
            c.paste(im.resize((im.width * 2, im.height * 2), Image.NEAREST).crop((0, 0, 120, 50)), (100, 0))
            cel.append((f"D{d} {nome} — {r} (1× | 2×)", c))
folha("E1_os_icon_v5_1x.png", "ESCOLHA / USAR? — ícone inteiro em 1× (resolução nativa)",
      ["Disco 2: SELECT laranja, SET? verde (como a referência do Mike). Disco 1: as cores são trocadas no próprio JP",
       "(SELECT verde, SET? laranja) — a borda segue a cor da plaquinha JP de cada disco."], cel, 230, 50, ncol=3)
cel = []
for d in (2, 1):
    for nome, cx in ROT:
        for r, p in V(d):
            im = sobre(Image.open(p).convert("RGBA").crop(cx))
            cel.append((f"D{d} {nome} — {r} (8×)", im.resize((im.width * 8, im.height * 8), Image.NEAREST)))
folha("E2_os_icon_v5_8x.png", "ESCOLHA / USAR? — rótulos ampliados 8×: original JP · PT atual (v4) · nova v5",
      ["ESCOLHA: 6 linhas × 27 px (SELECT: 6 × 25); letras de 3 px, 1 px entre letras, borda de 1 px na cor da plaquinha.",
       "USAR?: 7 linhas × 20 px (SET?: 7 × 19); U/S/A/R de 3 px e o “?” COPIADO pixel a pixel do SET? do disco."],
      cel, 36 * 8, 14 * 8, ncol=3)
ref = Image.open(N / "_intermediarias/escolha/referencia_mike_17nov.png").convert("RGB")
a5 = Image.open(N / "recursos/d2_os_icon_v5.png").convert("RGBA")
v5 = Image.new("RGB", (132, 252), (90, 90, 105))
v5.paste(sobre(a5.crop((0, 0, 44, 42))).resize((132, 126), Image.NEAREST), (0, 0))
v5.paste(sobre(a5.crop((0, 80, 44, 122))).resize((132, 126), Image.NEAREST), (0, 126))
folha("E3_os_icon_v5_referencia.png", "Referência do Mike (ampliação 3× dele) × nova v5 do Disco 2 na mesma escala (3×)", "",
      [("referência do Mike", ref), ("NOVA v5 (D2, 3×)", v5)], 140, 255, ncol=2)
print("ok")
