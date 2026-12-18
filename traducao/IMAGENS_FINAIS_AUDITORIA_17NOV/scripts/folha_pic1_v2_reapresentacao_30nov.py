#!/usr/bin/env python3
"""Reapresentação (30/11) do PIC1 "Disco" V2: JP × EN × PT aprovado vigente (manifesto 22NOV_m) × PT V2 (candidata), imagem completa 1× e 2× +
ampliação 16× e 24× do lettering "Disco". Uma folha por disco. Só folha (nenhuma imagem nova). Recusa sobrescrever."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)
med = json.loads((IF / "candidatas/_PIC1_DISCO_V2/pic1_disco_v2_final.json").read_text())


def main():
    for d in ("1", "2"):
        cols = [("JP", R / f"build/extraido/disco{d}_jp/PIC1.PNG"), ("EN", R / f"build/extraido/disco{d}_en/PIC1.PNG"),
                ("PT aprovado vigente (22NOV_m)", IF / f"candidatas/_PIC1_FINAIS_22nov/D{d}_PIC1_FINAL_APROVADO_22nov.png"),
                ("PT V2 (candidata)", IF / f"candidatas/_PIC1_DISCO_V2/D{d}_PIC1_Disco_V2_22nov.png")]
        x0, x1 = med[f"D{d}"]["caixa_Disc"]["x"]; y0, y1 = med[f"D{d}"]["caixa_Disc"]["y"]
        cx = (x0 - 22, y0 - 12, x1 + 24, y1 + 10)
        linhas = [("1x (completa)", [(c, Image.open(p).convert("RGB")) for c, p in cols]),
                  ("2x (completa)", [(c, Image.open(p).convert("RGB").resize((960, 544), Image.NEAREST)) for c, p in cols])]
        for k in (16, 24):
            linhas.append((f'{k}x — lettering "Disco" (x {cx[0]}-{cx[2]}, y {cx[1]}-{cx[3]})',
                           [(c, Image.open(p).convert("RGB").crop(cx).resize(((cx[2] - cx[0]) * k, (cx[3] - cx[1]) * k), Image.NEAREST)) for c, p in cols]))
        W = max(sum(i.width + 24 for _, i in l) for _, l in linhas) + 20; H = 70 + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
        can = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(can); y = 10
        dr.text((10, y), f"PIC1 Disco {d} — JP x EN x PT aprovado vigente x PT V2", font=FB, fill="black"); y += 48
        for rot, l in linhas:
            dr.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                dr.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += im.width + 24
            y += max(i.height for _, i in l) + 40
        assert max(can.size) <= 8000, can.size
        out = IF / f"folhas/PIC1_V2_JP_EN_PT_D{d}_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
