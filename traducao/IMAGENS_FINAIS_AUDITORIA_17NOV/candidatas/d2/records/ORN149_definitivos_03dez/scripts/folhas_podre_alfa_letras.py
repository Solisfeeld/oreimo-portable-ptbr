#!/usr/bin/env python3
"""Folhas da correção da transparência indevida do lettering PODRE (18/11).
  folhas/ORN149_PODRE_alfa_letras_comparacao.png — edição do Mike | antes (defeituosa) | corrigida | mapa de alfa antes/depois/Δ
  folhas/ORN149_PODRE_alfa_letras_fundos.png     — antes × corrigida sobre branco, cinza, preto e xadrez, 1× e 4×
  folhas/ORN149_PODRE_alfa_letras_zoom.png       — bordas das letras (P, O, D, R, E) a 8×, sobre cinza e preto
  folhas/ORN149_PODRE_alfa_letras_derivados.png  — ícone pequeno 64×48 e cut-in, antes × corrigido, sobre cinza/preto
  build/venv/bin/python folhas_podre_alfa_letras.py
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent
R = OUT / "candidatas/d2/records"; H = OUT / "candidatas/_HISTORICO_PODRE_substituidas"; F = OUT / "folhas"
ARTE = OUT / "referencias_mike/ORN149_PODRE_APROVADO_arte_do_Mike.png"
FONTE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FUNDOS = {"branco": (255, 255, 255), "cinza": (128, 128, 128), "preto": (0, 0, 0)}


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(float)


def sobre(x, bg):
    al = x[..., 3:] / 255
    if bg == "xadrez":
        h, w = x.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
        b = np.where((((yy // 8) + (xx // 8)) % 2 == 0)[..., None], 200.0, 120.0) * np.ones(3)
    else:
        b = np.array(FUNDOS[bg], float)
    return np.clip(x[..., :3] * al + b * (1 - al), 0, 255).astype(np.uint8)


def amp(a, s):
    return np.array(Image.fromarray(a).resize((a.shape[1] * s, a.shape[0] * s), Image.NEAREST))


def rotulo(img, txt, pad=22):
    a = np.full((img.shape[0] + pad, img.shape[1], 3), 255, np.uint8); a[pad:] = img
    im = Image.fromarray(a); ImageDraw.Draw(im).text((4, 3), txt, fill=(0, 0, 0), font=FONTE); return np.array(im)


def linha(imgs, gap=8):
    h = max(i.shape[0] for i in imgs)
    out = [np.pad(i, ((0, h - i.shape[0]), (0, 0), (0, 0)), constant_values=255) for i in imgs]
    sep = np.full((h, gap, 3), 255, np.uint8)
    r = [out[0]]
    for o in out[1:]:
        r += [sep, o]
    return np.hstack(r)


def coluna(rows, gap=8):
    w = max(r.shape[1] for r in rows)
    out = []
    for r in rows:
        out += [np.pad(r, ((0, 0), (0, w - r.shape[1]), (0, 0)), constant_values=255), np.full((gap, w, 3), 255, np.uint8)]
    return np.vstack(out[:-1])


def mapa_alfa(a):
    return np.dstack([a[..., 3]] * 3).astype(np.uint8)


def main():
    antes, nova = rgba(H / "ORN149_ornament_antes_alfa_letras.png"), rgba(R / "ORN149_ornament.png")
    arte = np.array(Image.open(ARTE).convert("RGB"))[6:179, 4:174]
    arte128 = np.array(Image.fromarray(arte).resize((128, 128), Image.LANCZOS))
    # ---- 1. comparação + mapas de alfa
    d = np.abs(nova[..., 3] - antes[..., 3])
    delta = np.zeros(d.shape + (3,), np.uint8); delta[..., 1] = np.clip(d, 0, 255); delta[(d > 0)] += np.array([0, 0, 60], np.uint8)
    s = 3
    rows = [linha([rotulo(amp(arte128, s), "edição do Mike (sobre branco)"), rotulo(amp(sobre(antes, "branco"), s), "antes (defeituosa) — branco"),
                   rotulo(amp(sobre(nova, "branco"), s), "corrigida — branco")]),
            linha([rotulo(amp(sobre(antes, "cinza"), s), "antes — cinza (fundo aparece nas letras)"), rotulo(amp(sobre(nova, "cinza"), s), "corrigida — cinza"),
                   rotulo(amp(sobre(nova, "preto"), s), "corrigida — preto")]),
            linha([rotulo(amp(mapa_alfa(antes), s), "alfa antes (branco = opaco)"), rotulo(amp(mapa_alfa(nova), s), "alfa corrigido"),
                   rotulo(amp(delta, s), "Δ alfa (verde = quanto subiu)")])]
    Image.fromarray(coluna(rows)).save(F / "ORN149_PODRE_alfa_letras_comparacao.png")
    # ---- 2. fundos 1× e 4×
    rows = []
    for bg in ("branco", "cinza", "preto", "xadrez"):
        rows.append(linha([rotulo(sobre(antes, bg), "antes 1×"), rotulo(sobre(nova, bg), "corrig. 1×"),
                           rotulo(amp(sobre(antes, bg), 4), f"antes 4× — {bg}"), rotulo(amp(sobre(nova, bg), 4), f"corrigida 4× — {bg}")]))
    Image.fromarray(coluna(rows)).save(F / "ORN149_PODRE_alfa_letras_fundos.png")
    # ---- 3. zoom das bordas (região das letras)
    cx = (slice(4, 72), slice(44, 126))
    rows = []
    for bg in ("cinza", "preto", "branco"):
        rows.append(linha([rotulo(amp(sobre(antes, bg)[cx], 7), f"antes — {bg} (7×)"), rotulo(amp(sobre(nova, bg)[cx], 7), f"corrigida — {bg} (7×)")]))
    rows.append(linha([rotulo(amp(arte128[cx], 7), "edição do Mike (sobre branco, 7×)"), rotulo(amp(mapa_alfa(nova)[cx], 7), "alfa corrigido (7×)")]))
    Image.fromarray(coluna(rows)).save(F / "ORN149_PODRE_alfa_letras_zoom.png")
    # ---- 4. derivados
    ma, mn = rgba(H / "antes_alfa_letras/ORN149_main.png"), rgba(R / "ORN149_main.png")
    ca, cn = rgba(H / "antes_alfa_letras/CUT_ORN149.png"), rgba(R / "cutins/D2/CUT_ORN149.png")
    rows = []
    for bg in ("cinza", "preto"):
        rows.append(linha([rotulo(amp(sobre(ma, bg), 4), f"ícone 64×48 antes — {bg}"), rotulo(amp(sobre(mn, bg), 4), "ícone 64×48 corrigido"),
                           rotulo(amp(sobre(ca, bg), 2), "cut-in antes"), rotulo(amp(sobre(cn, bg), 2), "cut-in corrigido")]))
    Image.fromarray(coluna(rows)).save(F / "ORN149_PODRE_alfa_letras_derivados.png")
    print("folhas gravadas em", F)


if __name__ == "__main__":
    main()
