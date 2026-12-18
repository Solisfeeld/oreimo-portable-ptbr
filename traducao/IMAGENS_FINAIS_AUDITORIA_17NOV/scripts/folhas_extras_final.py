#!/usr/bin/env python3
"""Folhas finais dos Extras (20/11):
  1. folhas/EXTRAS_geral_JP_EN_PT.png — 2 linhas × 3 colunas (D1/D2 × JP/EN/PT-BR), cada textura INTEIRA em 512×272, escala 1:1, sem
     interpolação, com título (fundo cinza neutro só onde a textura é transparente);
  2. folhas/EXTRAS_faixas_ampliadas.png — para cada disco, a faixa rosa de JP, EN e PT-BR ampliada 8× (vizinho mais próximo), e
     D1 PT-BR × D2 PT-BR lado a lado (8×). Sem guias sobre a arte.
  build/venv/bin/python folhas_extras_final.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; B = ROOT / "build/imagens"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16); FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
ARQ = {("1", "JP"): B / "jp/image_title__image_title__et_bg.gim.gz.png", ("1", "EN"): B / "en/image_title__image_title__et_bg.gim.gz.png",
       ("1", "PT-BR"): OUT / "candidatas/d1/et_bg.gim.gz.png",
       ("2", "JP"): B / "disco2/jp/image_title__image_title__et_bg2.gim.gz.png", ("2", "EN"): B / "disco2/en/image_title__image_title__et_bg2.gim.gz.png",
       ("2", "PT-BR"): OUT / "candidatas/d2/et_bg2.gim.gz.png"}
NOME = {"1": "image_title/et_bg.gim.gz", "2": "image_title/et_bg2.gim.gz"}
TIT = {"JP": "JP ORIGINAL", "EN": "EN ORIGINAL", "PT-BR": "PT-BR REFINADO"}
FAIXA = {"1": (92, 388), "2": (38, 442)}                # x da faixa (com o coração e as pontas)


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (110, 110, 110, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def main():
    # 1. geral
    M, TH = 16, 30
    folha = Image.new("RGB", (3 * 512 + 4 * M + 120, 2 * (272 + TH) + 3 * M + 40), "white"); d = ImageDraw.Draw(folha)
    d.text((M, 10), "EXTRAS — JP × EN × PT-BR (texturas inteiras, 512×272, escala 1:1, sem interpolação)", fill="black", font=FT)
    for li, disco in enumerate(("1", "2")):
        y = 40 + M + li * (272 + TH + M)
        d.text((M, y + TH + 120), f"DISCO {disco}", fill="black", font=FT)
        for ci, lang in enumerate(("JP", "EN", "PT-BR")):
            x = 120 + M + ci * (512 + M)
            d.text((x, y + 6), f"DISCO {disco} — {TIT[lang]} — {NOME[disco]}", fill="black", font=FS)
            folha.paste(sobre(ARQ[(disco, lang)]), (x, y + TH))
    folha.save(OUT / "folhas/EXTRAS_geral_JP_EN_PT.png"); print("geral", folha.size)
    # 2. faixas ampliadas
    S = 8; blocos = []
    for disco in ("1", "2"):
        x0, x1 = FAIXA[disco]
        for lang in ("JP", "EN", "PT-BR"):
            im = sobre(ARQ[(disco, lang)]).crop((x0, 156, x1, 178)).resize(((x1 - x0) * S, 22 * S), Image.NEAREST)
            blocos.append((f"DISCO {disco} — {TIT[lang]} — 8× (x {x0}–{x1 - 1}, y 156–177)", im))
    d1 = sobre(ARQ[("1", "PT-BR")]).crop((96, 156, 386, 178)); d2 = sobre(ARQ[("2", "PT-BR")]).crop((42, 156, 345, 178))
    blocos.append(("D1 PT-BR (x 96–385) × D2 PT-BR (x 42–344) — 8×, mesma escala", None))
    W = max(b.size[0] for _, b in blocos if b is not None)
    Ht = sum((b.size[1] if b is not None else 0) + 28 for _, b in blocos) + (d1.size[1] * S) * 2 + 20
    f2 = Image.new("RGB", (max(W, d2.size[0] * S) + 20, Ht + 40), "white"); dd = ImageDraw.Draw(f2); y = 6
    dd.text((8, y), "EXTRAS — faixas rosa ampliadas 8× (vizinho mais próximo), sem guias", fill="black", font=FT); y += 30
    for t, im in blocos:
        dd.text((8, y), t, fill="black", font=FS); y += 22
        if im is not None:
            f2.paste(im, (8, y)); y += im.size[1] + 6
    f2.paste(d1.resize((d1.size[0] * S, d1.size[1] * S), Image.NEAREST), (8, y)); y += d1.size[1] * S + 6
    f2.paste(d2.resize((d2.size[0] * S, d2.size[1] * S), Image.NEAREST), (8, y))
    # zoom 12× de "nai_omake" (おまけ no JP) nos dois discos: JP · EN · PT-BR
    Z = 12; ZONA = {"1": (340, 384), "2": (300, 346)}
    cel = []
    for disco in ("1", "2"):
        x0, x1 = ZONA[disco]
        for lang in ("JP", "EN", "PT-BR"):
            cel.append((f"DISCO {disco} — {TIT[lang]} — nai_omake 12× (x {x0}–{x1 - 1}, y 160–175)",
                        sobre(ARQ[(disco, lang)]).crop((x0, 160, x1, 176)).resize(((x1 - x0) * Z, 16 * Z), Image.NEAREST)))
    Wz = max(i.size[0] for _, i in cel) * 3 + 40; Hz = 2 * (cel[0][1].size[1] + 30) + 50
    fz = Image.new("RGB", (max(f2.size[0], Wz), f2.size[1] + Hz), "white"); fz.paste(f2, (0, 0)); dz = ImageDraw.Draw(fz)
    yz = f2.size[1] + 10; dz.text((8, yz), "Zoom 12× de nai_omake nos dois discos (o \"_\" do PT-BR é o mesmo glifo nos dois)", fill="black", font=FT); yz += 28
    for k, (t, im) in enumerate(cel):
        col, lin = k % 3, k // 3; xx = 8 + col * (max(i.size[0] for _, i in cel) + 16); yy = yz + lin * (im.size[1] + 30)
        dz.text((xx, yy), t, fill="black", font=FS); fz.paste(im, (xx, yy + 20))
    fz.save(OUT / "folhas/EXTRAS_faixas_ampliadas.png"); print("faixas", fz.size)


if __name__ == "__main__":
    main()
