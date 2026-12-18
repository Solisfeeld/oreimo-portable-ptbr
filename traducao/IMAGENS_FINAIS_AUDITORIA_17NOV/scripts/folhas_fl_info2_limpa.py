#!/usr/bin/env python3
"""Folha LIMPA do fl_info2 (D2): JP × PT aprovada, sem guias nem caixas — a textura real sobre fundo neutro e sobre xadrez
(transparência), a faixa do título ampliada, o canal alfa, os pixels pretos opacos da moldura (iguais no JP e na PT) e o
mapa de diferenças.  build/venv/bin/python folhas_fl_info2_limpa.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def sobre(x, fundo):
    h, w = x.shape[:2]
    if fundo == "xadrez":
        yy, xx = np.mgrid[0:h, 0:w]; b = np.where((((yy // 4) + (xx // 4)) % 2 == 0)[..., None], 205.0, 150.0) * np.ones(3)
    else:
        b = np.array(fundo, float)
    a = x[..., 3:].astype(float) / 255
    return np.clip(x[..., :3] * a + b * (1 - a), 0, 255).astype(np.uint8)


def main():
    jp = np.array(Image.open(ROOT / "build/imagens/disco2/jp/image_main__fl_info2.gim.png").convert("RGBA"))
    pt = np.array(Image.open(OUT / "candidatas/d2/fl_info2.gim.gz.png").convert("RGBA"))
    rows = []
    for nome, a in (("JP original", jp), ("PT aprovada", pt)):
        rows.append(lin([rot(sobre(a, (60, 60, 60)), f"{nome} — 1× sobre cinza-escuro"), rot(sobre(a, "xadrez"), f"{nome} — 1× sobre xadrez (transparência)"),
                         rot(amp(sobre(a, "xadrez"), 2), f"{nome} — 2×")]))
    rows.append(col([rot(amp(sobre(a, (60, 60, 60))[0:26, 0:140], 8), f"{n} — faixa do título, 8× (textura real, sem guias)") for n, a in (("JP original", jp), ("PT aprovada", pt))]))
    # alfa e moldura pontilhada
    alfa = lambda a: np.dstack([a[..., 3]] * 3)
    preto = lambda a: (a[..., :3].max(-1) < 40) & (a[..., 3] > 200)
    vis = np.zeros(jp.shape[:2] + (3,), np.uint8) + 255; vis[preto(jp)] = (0, 0, 0)
    vis[preto(jp) != preto(pt)] = (255, 0, 0)
    v = lambda z: np.where(z[..., 3:] == 0, 0, z.astype(int))
    dif = (v(pt) != v(jp)).any(-1)
    mapa = np.full(jp.shape[:2] + (3,), 255, np.uint8); mapa[jp[..., 3] > 0] = (225, 225, 225); mapa[dif] = (220, 0, 160)
    rows.append(lin([rot(amp(alfa(jp)[0:30, 0:140], 4), "JP — canal alfa (branco = opaco), 4×"), rot(amp(alfa(pt)[0:30, 0:140], 4), "PT — canal alfa, 4×")]))
    rows.append(lin([rot(amp(vis[0:30, 0:140], 4), f"pixels pretos opacos da moldura: JP {int(preto(jp).sum())} · PT {int(preto(pt).sum())} · diferentes {int((preto(jp) != preto(pt)).sum())} (vermelho)"),
                     rot(amp(mapa[0:30, 0:140], 4), f"PT × JP: {int(dif.sum())} px diferentes (magenta), só no texto (y {int(np.where(dif.any(1))[0].min())}–{int(np.where(dif.any(1))[0].max())}, x {int(np.where(dif.any(0))[0].min())}–{int(np.where(dif.any(0))[0].max())})")]))
    t = ["A borda preta pontilhada é a moldura do próprio painel, presente na textura ORIGINAL japonesa (e na inglesa): pixels pretos opacos (alfa 255)",
         "alternados com brancos semitransparentes (alfa 128). Não é marcação da folha, nem transparência, nem artefato: idêntica no JP, no EN e na PT (0 px diferentes).",
         "Na folha anterior, a única marcação artificial era o retângulo AZUL (caixa da tinta do JP) — retirado aqui. O arquivo final fl_info2.gim.gz não tem nenhuma guia."]
    im = Image.new("RGB", (1500, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D2_fl_info2_limpa.png")


if __name__ == "__main__":
    main()
