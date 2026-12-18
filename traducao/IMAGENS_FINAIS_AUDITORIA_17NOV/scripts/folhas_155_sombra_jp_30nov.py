#!/usr/bin/env python3
"""Folhas do ORN155 com a sombra do JP (30/11): JP × EN × PT atual × nova, em 1×, 6×, 12× e 24× (no 128×128, 24× = recorte do lettering x 30–98, y 40–88 =
ampliação da sombra). Uma folha por formato (ícone, pequeno, cut-in). Recusa sobrescrever."""
import csv, io
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; B = R / "build/imagens/disco2"; O = IF / "candidatas/d2/records/sombra_jp_30nov"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)
man = {r["recurso"]: r for r in csv.DictReader(io.StringIO((IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_s.tsv").read_text(encoding="utf-8")), delimiter="\t") if r["disco"] == "2"}


def amp(p, k, cx=None):
    im = Image.open(p).convert("RGBA")
    if cx: im = im.crop(cx)
    g = im.resize((im.width * k, im.height * k), Image.NEAREST)
    y, x = np.mgrid[0:g.height, 0:g.width]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(g); return bg.convert("RGB")


def main():
    for tipo, jn, rec, nv, cx in (("icone", "image_ornament__ORN155.gim.png", "image_ornament/ORN155.gim", "ORN155_ornament_sombraJP.png", (30, 40, 98, 88)),
                                  ("pequeno", "image_main__ORN155.gim.png", "image_main/ORN155.gim", "ORN155_main_sombraJP.png", None),
                                  ("cutin", "image_cutin__CUT_ORN155.gim.png", "CUT_ORN155.gim", "CUT_ORN155_sombraJP.png", (30, 40, 98, 88))):
        cols = [("JP", B / f"jp/{jn}"), ("EN", B / f"en/{jn}"), ("PT atual", R / man[rec]["candidata_escolhida"]), ("PT nova (sombra do JP)", O / nv)]
        linhas = [(f"{k}x", [(c, amp(p, k)) for c, p in cols]) for k in (1, 6, 12)]
        linhas.append(("24x" + (" — sombra do lettering (x 30-98, y 40-88)" if cx else ""), [(c, amp(p, 24, cx)) for c, p in cols]))
        W = max(sum(max(i.width, 260) + 24 for _, i in l) for _, l in linhas) + 20; H = 70 + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
        can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
        d.text((10, y), f"ORN155 'GOLPE ESPECIAL' — {tipo}: JP x EN x PT atual x PT com a sombra do JP", font=FB, fill="black"); y += 48
        for rot, l in linhas:
            d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 260) + 24
            y += max(i.height for _, i in l) + 40
        assert max(can.size) <= 8000, can.size
        out = IF / f"folhas/ORN155_sombraJP_{tipo}_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
