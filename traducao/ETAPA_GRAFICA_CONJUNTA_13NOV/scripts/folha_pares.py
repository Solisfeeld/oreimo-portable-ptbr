#!/usr/bin/env python3
"""Etapa gráfica: folhas de pares JP | PT (| EN) para revisão, a partir do INVENTARIO_DISCOn.tsv.

  folha_pares.py DISCO SAIDA_PREFIXO "regex do recurso" [--escala N] [--max-alt PX] [--en]
Fundo xadrez para mostrar transparência; cada linha: nome, JP, PT (e EN). Folhas de até --max-alt px de altura.
"""
import argparse
import csv
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
FN = ImageFont.truetype("/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf", 18)


def xadrez(w, h, t=8):
    im = Image.new("RGB", (w, h), (200, 200, 200))
    d = ImageDraw.Draw(im)
    for y in range(0, h, t):
        for x in range(0, w, t):
            if (x // t + y // t) % 2:
                d.rectangle([x, y, x + t - 1, y + t - 1], fill=(160, 160, 160))
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("disco"); ap.add_argument("saida"); ap.add_argument("padrao")
    ap.add_argument("--escala", type=int, default=2); ap.add_argument("--max-alt", type=int, default=1600); ap.add_argument("--en", action="store_true")
    a = ap.parse_args()
    rows = [r for r in csv.DictReader(open(E / f"INVENTARIO_DISCO{a.disco}.tsv", encoding="utf-8"), delimiter="\t")
            if re.search(a.padrao, r["recurso"])]
    lados = ["png_jp", "png_pt"] + (["png_en"] if a.en else [])
    blocos = []
    for r in rows:
        ims = []
        for l in lados:
            p = E / r[l] if r[l] and not r[l].startswith("falhou") else None
            im = Image.open(p).convert("RGBA") if p and p.exists() else Image.new("RGBA", (64, 32), (255, 0, 0, 255))
            im = im.resize((im.width * a.escala, im.height * a.escala), Image.NEAREST)
            bg = xadrez(im.width, im.height); bg.paste(im, (0, 0), im)
            ims.append(bg)
        w = sum(i.width for i in ims) + 10 * (len(ims) + 1)
        h = max(i.height for i in ims) + 30
        b = Image.new("RGB", (w, h), "white")
        d = ImageDraw.Draw(b)
        d.text((10, 2), f"{r['recurso']}  ({r['dimensoes']}, ×{r['copias']})  — " + "  |  ".join(x[4:].upper() for x in lados), fill="black", font=FN)
        x = 10
        for i in ims:
            b.paste(i, (x, 26)); x += i.width + 10
        blocos.append(b)
    folhas, atual, alt = [], [], 0
    for b in blocos:
        if atual and alt + b.height > a.max_alt:
            folhas.append(atual); atual, alt = [], 0
        atual.append(b); alt += b.height
    if atual:
        folhas.append(atual)
    for k, fl in enumerate(folhas):
        W = max(b.width for b in fl); H = sum(b.height for b in fl)
        out = Image.new("RGB", (W, H), "white"); y = 0
        for b in fl:
            out.paste(b, (0, y)); y += b.height
        f = Path(f"{a.saida}_{k + 1:02d}.png"); f.parent.mkdir(parents=True, exist_ok=True); out.save(f)
        print(f, out.size)


if __name__ == "__main__":
    main()
