#!/usr/bin/env python3
"""Folha do P11 (indicadores de modo, sg_auto_skip 128×56): versões lado a lado, ampliadas (vizinho mais próximo) sobre o azul
escuro da HUD, com guias: ciano = base do ■ e do texto EN (linhas 13/31/49), magenta = topo do ■ (8/26/44); régua de linhas à
esquerda. Só lê PNGs.
Uso: folha_sg_auto_skip.py SAIDA.png ESCALA "rot=arq.png" [...]   (use ';' no rótulo em vez de '=')
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rotulos import fonte  # noqa: E402

BASES, TOPOS = (13, 31, 49), (8, 26, 44)


def main():
    saida, esc = Path(sys.argv[1]), int(sys.argv[2])
    vers = [a.split("=", 1) for a in sys.argv[3:]]
    W, H, pad, cab, regua = 128 * esc, 56 * esc, 10, 18, 26
    folha = Image.new("RGB", (regua + len(vers) * (W + pad) + pad, cab + H + pad + 56 * 2 + 2 * pad), (36, 36, 36))
    d = ImageDraw.Draw(folha)
    for y in range(0, 56, 2):
        d.text((2, cab + y * esc), f"{y}", fill=(200, 200, 200), font=fonte(max(9, esc + 3)))
    for k, (rot, arq) in enumerate(vers):
        im = Image.open(arq).convert("RGBA")
        x = regua + k * (W + pad)
        d.text((x, 2), rot.replace(";", "="), fill=(255, 255, 255), font=fonte(12))
        bg = Image.new("RGB", (W, H), (30, 30, 60))
        big = im.resize((W, H), Image.NEAREST)
        bg.paste(big, (0, 0), big)
        g = ImageDraw.Draw(bg)
        for yb in BASES:
            g.line([(0, (yb + 1) * esc), (W, (yb + 1) * esc)], fill=(0, 230, 255), width=1)
        for yt in TOPOS:
            g.line([(0, yt * esc), (W, yt * esc)], fill=(255, 0, 255), width=1)
        folha.paste(bg, (x, cab))
        p1 = Image.new("RGB", (128, 56), (30, 30, 60)); p1.paste(im, (0, 0), im)
        folha.paste(p1, (x, cab + H + pad))
        p2 = Image.new("RGB", (256, 112), (30, 30, 60)); b2 = im.resize((256, 112), Image.NEAREST); p2.paste(b2, (0, 0), b2)
        folha.paste(p2, (x + 128 + pad, cab + H + pad))
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida)
    print(saida, folha.size)


if __name__ == "__main__":
    main()
