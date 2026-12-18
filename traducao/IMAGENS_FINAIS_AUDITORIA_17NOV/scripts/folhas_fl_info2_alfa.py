#!/usr/bin/env python3
"""Diagnóstico do contorno escuro semitransparente do fl_info2 (D2): JP | EN | PT atual, sem guias nem bordas artificiais —
sobre xadrez, branco, preto, cinza e sobre o fundo real da tela do fluxograma (image_main/fl_bg), bordas do painel a 8× e
mapas de diferença de alfa.  build/venv/bin/python folhas_fl_info2_alfa.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
J = ROOT / "build/imagens/disco2/jp"


def sobre(x, fundo):
    h, w = x.shape[:2]
    if isinstance(fundo, str):
        yy, xx = np.mgrid[0:h, 0:w]; b = np.where((((yy // 6) + (xx // 6)) % 2 == 0)[..., None], 205.0, 150.0) * np.ones(3)
    elif isinstance(fundo, np.ndarray):
        b = fundo[:h, :w, :3].astype(float)
    else:
        b = np.array(fundo, float)
    a = x[..., 3:].astype(float) / 255
    return np.clip(x[..., :3] * a + b * (1 - a), 0, 255).astype(np.uint8)


def main():
    V = [("JP original", np.array(Image.open(J / "image_main__fl_info2.gim.png").convert("RGBA"))),
         ("EN original", np.array(Image.open(ROOT / "build/imagens/disco2/en/image_main__fl_info2.gim.png").convert("RGBA"))),
         ("PT atual", np.array(Image.open(OUT / "candidatas/d2/fl_info2.gim.gz.png").convert("RGBA")))]
    bg = np.array(Image.open(J / "image_main__fl_bg.gim.png").convert("RGBA"))
    bgr = sobre(bg, (0, 0, 0)); fundo_jogo = np.zeros((196, 256, 3), np.uint8)
    h, w = min(196, bgr.shape[0]), min(256, bgr.shape[1]); fundo_jogo[:h, :w] = bgr[:h, :w]
    rows = []
    for nome, fundo in (("xadrez (transparência)", "x"), ("branco", (255, 255, 255)), ("preto", (0, 0, 0)), ("cinza", (128, 128, 128)),
                        ("fundo do fluxograma (fl_bg)", fundo_jogo)):
        rows.append(lin([rot(sobre(a, fundo), f"{n} — sobre {nome}") for n, a in V]))
    for nome, fundo in (("branco", (255, 255, 255)), ("preto", (0, 0, 0))):
        rows.append(lin([rot(amp(sobre(a, fundo)[176:196, 186:216], 8), f"{n} — canto inferior direito, 8×, sobre {nome}") for n, a in V]))
    rows.append(lin([rot(amp(np.dstack([a[..., 3]] * 3).astype(np.uint8)[176:196, 186:216], 8), f"{n} — canal alfa do canto, 8× (branco = opaco)") for n, a in V]))
    j = V[0][1].astype(int)
    for n, a in V[1:]:
        a = a.astype(int)
        da = np.abs(a[..., 3] - j[..., 3]); drgb = (np.abs(a[..., :3] - j[..., :3]).max(-1) > 0) & (j[..., 3] > 0)
        m = np.full(j.shape[:2] + (3,), 255, np.uint8); m[j[..., 3] > 0] = (225, 225, 225); m[drgb] = (0, 120, 255); m[da > 0] = (220, 0, 160)
        txt = np.zeros(j.shape[:2], bool); txt[2:21, 3:168] = True
        rows.append(rot(amp(m, 2), f"{n} × JP — magenta = alfa diferente ({int(((da > 0) & ~txt).sum())} fora do texto) · azul = RGB diferente em pixel visível "
                                   f"({int((drgb & ~txt).sum())} fora do texto) — 2×"))
    t = ["DIAGNÓSTICO: o contorno escuro semitransparente é a SOMBRA do painel na textura ORIGINAL japonesa — pixels pretos (0,0,0) com alfa 44 → 20 → 5 → 1",
         "em volta de todo o painel (2.308 px). O fundo do painel é branco com alfa 128 (meio transparente); fora do painel, alfa 0.",
         "PT atual × JP fora do texto: 0 px de RGB diferente, 0 px de alfa diferente → a PT não introduziu nem alterou nenhum contorno.",
         "Ciclo PNG → GIM (formato 5) → PNG da PT: 0 px diferentes (nenhum halo da conversão). O EN mexeu em 24 px de alfa / 50 px visíveis fora do texto (só no EN)."]
    im = Image.new("RGB", (1500, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D2_fl_info2_diagnostico_alfa.png")


if __name__ == "__main__":
    main()
