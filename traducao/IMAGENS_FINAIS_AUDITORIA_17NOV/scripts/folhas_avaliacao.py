#!/usr/bin/env python3
"""Folhas de avaliação das candidatas (18/11): por recurso, JP | EN | PT atual (o que o construtor usa hoje) | candidata, em 1× e 2×."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
J2, E2, J1, E1 = ROOT / "build/imagens/disco2/jp", ROOT / "build/imagens/disco2/en", ROOT / "build/imagens/jp", ROOT / "build/imagens/en"
F14 = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/CANDIDATA_RECURSOS"
def comp(p, fundo=(255, 255, 255)):
    if p is None or not Path(p).exists():
        return None
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, fundo + (255,)); bg.alpha_composite(im); return bg.convert("RGB")
GRUPOS = {
 "1_records_D2": [(f"Record {k}", J2 / f"image_ornament__ORN{k}.gim.png", E2 / f"image_ornament__ORN{k}.gim.png", J2 / f"image_ornament__ORN{k}.gim.png", OUT / f"candidatas/d2/records/ORN{k}_ornament.png") for k in (102, 103, 120, 123, 124, 126, 146, 149, 155)],
 "2_records_D2_cutins": [(f"CUT_ORN{k}", J2 / f"image_cutin__CUT_ORN{k}.gim.png", E2 / f"image_cutin__CUT_ORN{k}.gim.png", ROOT / f"traducao/PROPAGACAO_PEGOU_V12_17NOV/final/candidatas/D2/CUT_ORN{k}.png", OUT / f"candidatas/d2/records/cutins/D2/CUT_ORN{k}.png") for k in (102, 103, 120, 123, 124, 126, 146, 149, 155)],
 "3_records_D2_pequenos": [(f"pequeno {k}", J2 / f"image_main__ORN{k}.gim.png", E2 / f"image_main__ORN{k}.gim.png", J2 / f"image_main__ORN{k}.gim.png", OUT / f"candidatas/d2/records/ORN{k}_main.png") for k in (102, 103, 120, 123, 124, 126, 146, 149, 155)],
 "4_CGs_D2": [(n, J2 / f"image_event__{n}.gim.png", E2 / f"image_event__{n}.gim.png", F14 / f"imagens/{n}.gim.png" if (F14 / f"imagens/{n}.gim.png").exists() else J2 / f"image_event__{n}.gim.png", OUT / f"candidatas/d2/{n}.gim.png") for n in ("CG201C", "CG302A", "CG303A", "CG304A", "CG305A", "CG307A", "CG308A", "CG309A", "CG310A", "CG311A")],
 "5_interface": [("D2 KIFK_0028TD", J2 / "image_tukkomi__KIFK_0028TD.gim.png", E2 / "image_tukkomi__KIFK_0028TD.gim.png", F14 / "baloes/KIFK_0028TD.gim.png", OUT / "candidatas/d2/KIFK_0028TD.gim.png"),
                 ("D2 et_bg2", J2 / "image_title__image_title__et_bg2.gim.gz.png", E2 / "image_title__image_title__et_bg2.gim.gz.png", F14 / "imagens/et_bg2.gim.gz.png", OUT / "candidatas/d2/et_bg2.gim.gz.png"),
                 ("D2 et_bg", J2 / "image_title__image_title__et_bg.gim.gz.png", E2 / "image_title__image_title__et_bg.gim.gz.png", J2 / "image_title__image_title__et_bg.gim.gz.png", OUT / "candidatas/d2/et_bg.gim.gz.png"),
                 ("D1 et_bg", J1 / "image_title__image_title__et_bg.gim.gz.png", E1 / "image_title__image_title__et_bg.gim.gz.png", ROOT / "build/imagens/pt_ui/et_bg.gim.gz.png", OUT / "candidatas/d1/et_bg.gim.gz.png"),
                 ("D2 fl_info2", J2 / "image_main__fl_info2.gim.png", E2 / "image_main__fl_info2.gim.png", J2 / "image_main__fl_info2.gim.png", OUT / "candidatas/d2/fl_info2.gim.gz.png")],
 "6_creditos_icone": [("D1/D2 tt_cesa", OUT / "dados/d1_jp_tt_cesa.png", OUT / "dados/d2_en_tt_cesa.png", OUT / "dados/d1_jp_tt_cesa.png", OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png"),
                      ("D1 PIC1", ROOT / "build/extraido/disco1_jp/PIC1.PNG", ROOT / "build/extraido/disco1_en/PIC1.PNG", ROOT / "build/extraido/disco1_jp/PIC1.PNG", OUT / "candidatas/d1/PIC1.PNG"),
                      ("D2 PIC1", ROOT / "build/extraido/disco2_jp/PIC1.PNG", ROOT / "build/extraido/disco2_en/PIC1.PNG", ROOT / "build/extraido/disco2_jp/PIC1.PNG", OUT / "candidatas/d2/PIC1.PNG"),
                      ("D1 ICON0", ROOT / "build/extraido/disco1_jp/ICON0.PNG", ROOT / "build/extraido/disco1_en/ICON0.PNG", ROOT / "build/extraido/disco1_jp/ICON0.PNG", OUT / "candidatas/d1/ICON0.PNG")],
}
(OUT / "folhas/avaliacao").mkdir(parents=True, exist_ok=True)
for g, linhas in GRUPOS.items():
    ims = [[comp(p) for p in L[1:]] for L in linhas]
    w = max(max(i.width for i in row if i) for row in ims); h = max(max(i.height for i in row if i) for row in ims)
    Z = 2 if w <= 160 else 1
    cw, ch = w * Z, h * Z
    o = Image.new("RGB", (16 + 160 + 4 * (cw + 12), 40 + len(linhas) * (ch + 14)), (32, 32, 32)); d = ImageDraw.Draw(o)
    for i, t in enumerate(("JP", "EN", "PT atual", "CANDIDATA")):
        d.text((16 + 160 + i * (cw + 12), 12), t + (f" ({Z}×)" if Z > 1 else ""), font=f, fill=(255, 255, 255))
    for r, (L, row) in enumerate(zip(linhas, ims)):
        y = 40 + r * (ch + 14); d.text((16, y + 4), L[0], font=f, fill=(220, 220, 220))
        for i, im in enumerate(row):
            if im:
                o.paste(im.resize((im.width * Z, im.height * Z), Image.NEAREST), (16 + 160 + i * (cw + 12), y))
    o.save(OUT / f"folhas/avaliacao/{g}.png"); print(g, o.size)
