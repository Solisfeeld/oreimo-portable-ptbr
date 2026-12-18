#!/usr/bin/env python3
"""KIFK_0028TD (D2, 'Não muda de assunto'): JP × EN × PT (candidata do manifesto), textura 512×128 em 1× e 3× + ampliação 12× do contorno laranja
(dois recortes: início e fim do lettering). Só folha. Recusa sobrescrever."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; B = R / "build/imagens/disco2"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)
COLS = [("JP", B / "jp/image_tukkomi__KIFK_0028TD.gim.png"), ("EN", B / "en/image_tukkomi__KIFK_0028TD.gim.png"), ("PT (candidata)", IF / "candidatas/d2/KIFK_0028TD.gim.png")]


def amp(p, k, cx=None):
    im = Image.open(p).convert("RGBA")
    if cx: im = im.crop(cx)
    g = im.resize((im.width * k, im.height * k), Image.NEAREST)
    y, x = np.mgrid[0:g.height, 0:g.width]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(g); return bg.convert("RGB")


def main():
    linhas = [("1x", [(c, amp(p, 1)) for c, p in COLS]), ("3x", [(c, amp(p, 3)) for c, p in COLS])]
    for cx in ((116, 0, 236, 128), (276, 0, 396, 128)):
        linhas.append((f"12x — contorno laranja (x {cx[0]}-{cx[2]})", [(c, amp(p, 12, cx)) for c, p in COLS]))
    W = max(sum(i.width + 24 for _, i in l) for _, l in linhas) + 20; H = 70 + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
    can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
    d.text((10, y), "KIFK_0028TD (D2) — JP x EN x PT: contorno verde -> laranja da borda (pedido do Mike)", font=FB, fill="black"); y += 48
    for rot, l in linhas:
        d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
        for c, im in l:
            d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += im.width + 24
        y += max(i.height for _, i in l) + 40
    assert max(can.size) <= 8000, can.size
    out = IF / "folhas/KIFK_0028TD_JP_EN_PT_30nov.png"; assert not out.exists(); can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
