#!/usr/bin/env python3
"""Reapresentação (30/11) dos selos sg_title_disc V5b: JP × EN × PT vigente (22NOV_n) × V5b, selo completo (64×48) em 1×, 6×, 12× e 24× +
ampliação 32× do lettering "Disco" (x 10–50, y 4–20). Uma folha por disco. Só folha. Recusa sobrescrever."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas/_DISCO"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)
NOME = "image_title__image_title__sg_title_disc.gim.gz.png"; CX = (10, 4, 50, 20)


def amp(p, k, cx=None):
    im = Image.open(p).convert("RGBA")
    if cx: im = im.crop(cx)
    g = im.resize((im.width * k, im.height * k), Image.NEAREST)
    y, x = np.mgrid[0:g.height, 0:g.width]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(g); return bg.convert("RGB")


def main():
    for d, sub in (("1", ""), ("2", "disco2/")):
        cols = [("JP", R / f"build/imagens/{sub}jp/{NOME}"), ("EN", R / f"build/imagens/{sub}en/{NOME}"),
                ("PT vigente (22NOV_n)", C / f"D{d}_sg_title_disc_PT_APROVADA_22nov.png"), ("PT V5b (candidata)", C / f"D{d}_sg_title_disc_V5b_caixa_22nov.png")]
        linhas = [(f"{k}x (selo completo)", [(c, amp(p, k)) for c, p in cols]) for k in (1, 6, 12, 24)]
        linhas.append((f'32x — lettering "Disco" (x {CX[0]}-{CX[2]}, y {CX[1]}-{CX[3]})', [(c, amp(p, 32, CX)) for c, p in cols]))
        W = max(sum(max(i.width, 260) + 24 for _, i in l) for _, l in linhas) + 20; H = 70 + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
        can = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(can); y = 10
        dr.text((10, y), f"Selo sg_title_disc — Disco {d}: JP x EN x PT vigente x V5b", font=FB, fill="black"); y += 48
        for rot, l in linhas:
            dr.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                dr.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 260) + 24
            y += max(i.height for _, i in l) + 40
        assert max(can.size) <= 8000, can.size
        out = IF / f"folhas/SELO_V5b_JP_EN_PT_D{d}_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
