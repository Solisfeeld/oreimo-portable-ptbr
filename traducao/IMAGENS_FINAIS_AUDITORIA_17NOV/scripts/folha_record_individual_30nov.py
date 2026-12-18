#!/usr/bin/env python3
"""Folha de UM Record do D2 (30/11): JP | EN | PT do ícone grande (128×128), do pequeno (64×48) e do cut-in (CUT_ORN, 'Pegou!' definitivo), em 3×, 6× e 12×.
PT = arquivos do manifesto vigente (22NOV_o). Só folha. Uso: folha_record_individual_30nov.py K [MANIFESTO, padrão 22NOV_p]"""
import csv, io, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; B = R / "build/imagens/disco2"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)
MAN = sys.argv[2] if len(sys.argv) > 2 else "22NOV_q"   # manifesto de onde vêm os PT (o ORN123 foi feito com o 22NOV_o)
man = {r["recurso"]: r for r in csv.DictReader(io.StringIO((IF / f"MANIFESTO_IMAGENS_FINAIS_{MAN}.tsv").read_text(encoding="utf-8")), delimiter="\t") if r["disco"] == "2"}


def amp(p, k):
    im = Image.open(p).convert("RGBA"); g = im.resize((im.width * k, im.height * k), Image.NEAREST)
    y, x = np.mgrid[0:g.height, 0:g.width]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(g); return bg.convert("RGB")


def main():
    k = int(sys.argv[1]); tipos = (("ícone 128x128", f"image_ornament__ORN{k}.gim.png", f"image_ornament/ORN{k}.gim"),
                                   ("pequeno 64x48", f"image_main__ORN{k}.gim.png", f"image_main/ORN{k}.gim"),
                                   ("cut-in 128x128", f"image_cutin__CUT_ORN{k}.gim.png", f"CUT_ORN{k}.gim"))
    blocos = []
    for esc in (3, 6, 12):
        for rot, jn, rec in tipos:
            blocos.append((f"{rot} - {esc}x", [(lg, amp(p, esc)) for lg, p in (("JP", B / f"jp/{jn}"), ("EN", B / f"en/{jn}"), ("PT", R / man[rec]["candidata_escolhida"]))]))
    notas = [f"{rot}: {man[rec]['aprovacao_visual'][:170]}" for rot, _, rec in tipos]
    # junta as linhas do mesmo fator lado a lado para economizar altura
    linhas = []
    for esc in (3, 6, 12):
        grupo = [b for b in blocos if b[0].endswith(f"- {esc}x")]
        if esc < 12: linhas.append((f"{esc}x", sum(([(f"{g[0].split(' - ')[0]} {lg}", im) for lg, im in g[1]] for g in grupo), [])))
        else: linhas += [(g[0], g[1]) for g in grupo]
    W = max(sum(i.width + 20 for _, i in l) for _, l in linhas) + 20; H = 60 + 26 * len(notas) + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
    can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
    d.text((10, y), f"Record D2 ORN{k} — JP | EN | PT: ícone grande, pequeno e cut-in ('Pegou!' definitivo)", font=FB, fill="black"); y += 42
    for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
    for rot, l in linhas:
        d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
        for c, im in l:
            d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += im.width + 20
        y += max(i.height for _, i in l) + 40
    assert max(can.size) <= 8000, can.size
    out = IF / f"folhas/RECORD_ORN{k}_JP_EN_PT_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
