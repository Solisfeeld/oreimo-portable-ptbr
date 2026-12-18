#!/usr/bin/env python3
"""Folha do halo nas letras do fl_info2 (D2): só o interior da faixa do título (sem moldura), 16× vizinho mais próximo, sem
nenhuma marcação — JP | EN | PT anterior | PT corrigida, sobre o fundo original da textura (painel sobre o fundo do jogo),
branco, preto e o canal alfa; medidas em texto.  build/venv/bin/python folhas_fl_info2_halo.py"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, col

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
Y0, Y1, X0, X1 = 4, 21, 6, 125


def sobre(x, fundo):
    b = fundo[..., :3].astype(float) if isinstance(fundo, np.ndarray) else np.array(fundo, float)
    a = x[..., 3:].astype(float) / 255
    return np.clip(x[..., :3] * a + b * (1 - a), 0, 255).astype(np.uint8)


def main():
    V = [("JP original", ROOT / "build/imagens/disco2/jp/image_main__fl_info2.gim.png"), ("EN original", ROOT / "build/imagens/disco2/en/image_main__fl_info2.gim.png"),
         ("PT anterior", OUT / "candidatas/_HISTORICO_FLINFO2/fl_info2_PT_halo.png"), ("PT corrigida", OUT / "candidatas/d2/fl_info2.gim.gz.png")]
    ims = [(n, np.array(Image.open(p).convert("RGBA"))) for n, p in V]
    bg = np.array(Image.open(ROOT / "build/imagens/disco2/jp/image_main__fl_bg.gim.png").convert("RGB"))[Y0:Y1, X0:X1]
    rows = []
    for nome_f, fundo in (("fundo original (painel semitransparente sobre o fundo do fluxograma)", bg), ("branco", (255, 255, 255)), ("preto", (0, 0, 0))):
        for n, a in ims:
            rows.append(rot(amp(sobre(a[Y0:Y1, X0:X1], fundo), 16), f"{n} — sobre {nome_f}, 16×"))
    for n, a in ims:
        rows.append(rot(amp(np.dstack([a[Y0:Y1, X0:X1, 3]] * 3).astype(np.uint8), 16), f"{n} — canal alfa (branco = opaco; fundo do painel = 128), 16×"))
    t = open("/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/al/medidas_halo.txt", encoding="utf-8").read().strip().splitlines()
    t = ["Medidas das letras (interior da faixa, sem moldura):"] + t + [
         "Defeito da PT anterior: o antisserrilhado das letras ficou com o alfa do fundo (128) e cor misturada como se o fundo fosse opaco → borda mais clara e mais",
         "transparente que no JP/EN (halo); e 9 restos do antisserrilhado dos kanas. Corrigido: letra composta sobre o fundo semitransparente (operador 'over'),",
         "interior da faixa limpo; mesma fonte, corpo 14,31 px, vão, posição e largura (x 8–111). Moldura, sombra do painel e o resto da textura: intactos."]
    im = Image.new("RGB", (1900, 20 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 20 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D2_fl_info2_halo_letras.png")


if __name__ == "__main__":
    main()
