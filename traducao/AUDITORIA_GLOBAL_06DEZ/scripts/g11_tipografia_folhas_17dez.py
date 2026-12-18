#!/usr/bin/env python3
"""G-11 (17/12) — folhas da conferência tipográfica do bd_tbg: JP × V3 × V4 (D2 rosa e D1 verde) em 1:1 e 8×, e letra a letra (20×):
o "a" e as letras equivalentes (b, c, e, l, o, s, u) do JP contra as da V3 e da V4. Vizinho mais próximo, PNG sem perda.
Saída: AG/G11_BD_TBG_TIPOGRAFIA_17DEZ/folhas/."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import g11_bd_tbg_v4_17dez as V4  # noqa: E402
B = V4.B
R = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_TIPOGRAFIA_17DEZ"); S = R / "folhas"; S.mkdir(exist_ok=True)
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 16); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
V4PNG = {d: R / f"candidatas/{d}_bd_tbg_subtitulo_v4_17dez.png" for d in ("D1", "D2")}
COR = {"D2": "rosa", "D1": "verde"}


def rgb(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (190, 190, 190, 255)); b.alpha_composite(im); return b.convert("RGB")


def z(im, f): return im.resize((im.size[0] * f, im.size[1] * f), Image.NEAREST)


def grade(itens, cols, titulo, nota, gap=20, cab=28):
    w = max(i[1].size[0] for i in itens); h = max(i[1].size[1] for i in itens); lin = (len(itens) + cols - 1) // cols
    F = Image.new("RGB", (cols * w + (cols + 1) * gap, 70 + lin * (h + cab + gap) + gap), (235, 235, 235)); d = ImageDraw.Draw(F)
    d.text((gap, 10), titulo, font=FB, fill=(0, 0, 0)); d.text((gap, 40), nota, font=FT, fill=(60, 60, 60))
    for i, (r, im) in enumerate(itens):
        x = gap + (i % cols) * (w + gap); y = 70 + (i // cols) * (h + cab + gap)
        d.text((x, y + 2), r, font=FT, fill=(0, 0, 0)); F.paste(im, (x, y + cab))
    return F


def pos_v3():
    f = ImageFont.truetype(str(B.FONTE), int(round(B.CORPO * B.K))); f.set_variation_by_axes([B.PESO]); x, out = B.X0, []
    for ch in B.TXT:
        out.append((ch, x)); x += f.getlength(ch) / B.K + B.TRACK
    return out


def recorte(im, x, larg=8):
    x0 = int(np.floor(x)) - 1; return im.crop((x0, 93, x0 + larg, 108))


for d in ("D2", "D1"):
    jp, v3, v4 = rgb(V4.JP[d]), rgb(V4.V3PNG[d]), rgb(V4PNG[d])
    tri = [(f"JP ({d} original)", jp), (f"V3 ({d})", v3), (f"V4 ({d}, candidata 17/12)", v4)]
    grade(tri, 1, f"G-11 · {d} bd_tbg ({COR[d]}) — JP × V3 × V4, 1:1", "Textura inteira 512×272 (cinza = transparente). Só a linha do subtítulo muda entre V3 e V4."
          ).save(S / f"G11_tipografia_{d}_1x.png")
    CS = (214, 88, 358, 112)
    grade([(r, z(im.crop(CS), 8)) for r, im in tri], 1, f"G-11 · {d} bd_tbg — subtítulo, 8× (x {CS[0]}–{CS[2]-1}, y {CS[1]}–{CS[3]-1})",
          "V4: \"a\" de um andar (como o JP) + espaçamento medido no JP. ■, logotipo, fundo e texto iguais.").save(S / f"G11_tipografia_{d}_subtitulo_8x.png")
    # letra a letra
    jl = json.loads((R / f"ajuste_letras_{d}.json").read_text())["ss01"]["letras"]
    jx = {}
    for l in jl:
        jx.setdefault(l["letra"], l["x"])
    p3 = {}; p4 = {}
    for c, x in pos_v3():
        p3.setdefault(c, x)
    for c, x, _ in V4.posicoes()[1]:
        p4.setdefault(c, x)
    itens = []
    for c in "abceolsu":
        itens += [(f'"{c}" JP', z(recorte(jp, jx[c]), 20)), (f'"{c}" V3', z(recorte(v3, p3[c]), 20)), (f'"{c}" V4', z(recorte(v4, p4[c]), 20))]
    grade(itens, 6, f"G-11 · {d} — letras equivalentes, 20×: JP × V3 × V4",
          "JP de \"kise kae block kuzushi\"; V3/V4 de \"quebra-blocos troca-roupa\". Recorte 8×15 px (vizinhas nas bordas). Só o \"a\" muda."
          ).save(S / f"G11_tipografia_{d}_letras_20x.png")
for p in sorted(S.iterdir()):
    print(p.name, Image.open(p).size)
