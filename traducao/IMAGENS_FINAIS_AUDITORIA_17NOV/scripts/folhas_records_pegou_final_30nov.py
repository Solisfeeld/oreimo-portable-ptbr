#!/usr/bin/env python3
"""Folhas (30/11) dos Records do D2 com o 'Pegou!' DEFINITIVO nos cut-ins (para avaliação sem versões antigas do lettering).
Para cada Record: JP | EN | PT do ícone (image_ornament 128×128, 3×), do pequeno (image_main 64×48, 3×) e do cut-in (CUT_ORN 128×128, 3×; PT = lote final).
Arquivos PT = os do manifesto 22NOV_l. Gera 3 folhas: LOTE1 (123, 124, 146, 155 — aguardam aprovação), DERIVADOS (102, 103, 120, 149 — ícones aprovados;
pequenos e cut-ins aguardam formalização), ORN126 (decisão: recuo da linha; as variantes de recuo existentes entram como referência)."""
import csv, io
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
JP = R / "build/imagens/disco2/jp"; EN = R / "build/imagens/disco2/en"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 18); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)
man = {(r["disco"], r["recurso"]): r for r in csv.DictReader(io.StringIO((IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_l.tsv").read_text(encoding="utf-8")), delimiter="\t")}


def xadrez(w, h, k=4):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def img(p, k=3):
    if p is None or not Path(p).exists():
        return None
    im = Image.open(p).convert("RGBA"); bg = xadrez(*im.size); bg.alpha_composite(im)
    return bg.convert("RGB").resize((im.width * k, im.height * k), Image.NEAREST)


def pt(rec):
    r = man.get(("2", rec)); return (R / r["candidata_escolhida"], r["aprovacao_visual"]) if r else (None, "sem linha no manifesto")


def folha(nome, titulo, notas, ks, extra=None):
    W = 3400; can = Image.new("RGB", (W, 12000), "white"); d = ImageDraw.Draw(can); y = 10
    d.text((10, y), titulo, font=FB, fill="black"); y += 32
    for t in notas: d.text((10, y), t, font=F, fill="black"); y += 24
    y += 10
    for k in ks:
        d.text((10, y), f"ORN{k}", font=FB, fill="black"); y += 30; x = 10; hmax = 0
        for tipo, jp_n, rec in (("ícone 128×128", f"image_ornament__ORN{k}.gim.png", f"image_ornament/ORN{k}.gim"),
                                ("pequeno 64×48", f"image_main__ORN{k}.gim.png", f"image_main/ORN{k}.gim"),
                                ("cut-in 128×128 ('Pegou!' final)", f"image_cutin__CUT_ORN{k}.gim.png", f"CUT_ORN{k}.gim")):
            ptp, est = pt(rec)
            for rot, p in (("JP", JP / jp_n), ("EN", EN / jp_n), ("PT", ptp)):
                im = img(p)
                if im is None: continue
                d.text((x, y), f"{tipo} — {rot}", font=F, fill="black"); can.paste(im, (x, y + 22)); x += im.width + 14; hmax = max(hmax, im.height)
            x += 30
        y += hmax + 30
        for tipo, rec in (("ícone", f"image_ornament/ORN{k}.gim"), ("pequeno", f"image_main/ORN{k}.gim"), ("cut-in", f"CUT_ORN{k}.gim")):
            d.text((10, y), f"   {tipo}: {pt(rec)[1][:190]}", font=F, fill=(60, 60, 60)); y += 22
        y += 20
    if extra:
        d.text((10, y), extra[0], font=FB, fill="black"); y += 30
        x = 10
        for rot, p in extra[1]:
            im = img(p)
            if im is None: continue
            d.text((x, y), rot, font=F, fill="black"); can.paste(im, (x, y + 22)); x += im.width + 20
        y += 128 * 3 + 40
    out = IF / "folhas" / nome; assert not out.exists(), out
    can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)


folha("RECORDS_LOTE1_123_124_146_155_pegou_final_30nov.png", "Records D2 — lote 1 (aguardam aprovação): JP | EN | PT — cut-ins com o 'Pegou!' DEFINITIVO (30/11)",
      ["Substitui a folha LOTE1_records_123_124_146_155_22nov.png, que mostrava o 'Pegou!' antigo nos cut-ins. PT = arquivos do manifesto 22NOV_l.",
       "Ícones 123/124/146 = cópia do EN (decisão do Mike); 155 = candidata 'GOLPE ESPECIAL'. Pequenos e cut-ins derivados dos ícones."], (123, 124, 146, 155))
folha("RECORDS_DERIVADOS_102_103_120_149_pegou_final_30nov.png", "Records D2 — derivações que aguardam FORMALIZAÇÃO (8): pequenos 64×48 + cut-ins — 'Pegou!' DEFINITIVO (30/11)",
      ["Ícones 102/103/120/149 já APROVADOS (18/11); faltam só os derivados: image_main/ORN102, 103, 120, 149 e CUT_ORN102, 103, 120, 149 (o lettering do 'Pegou!'",
       "desses cut-ins já foi aprovado no lote final). Substitui a parte dos derivados da folha FORMALIZACOES_22nov.png (cujo et_bg2 já está encerrado)."], (102, 103, 120, 149))
folha("ORN126_decisao_pegou_final_30nov.png", "ORN126 (D2) — DECISÃO do Mike: recuo da linha 'Garotas otaku, unidas!' — com o 'Pegou!' DEFINITIVO no cut-in (30/11)",
      ["Texto aprovado (uma linha); falta decidir a posição. Variantes de recuo existentes abaixo (a escolhida vale para o ícone, o pequeno e o cut-in).",
       "A folha ORN126_recuo.png (18/11) continua válida para comparar as variantes."], (126,),
      ("Variantes de recuo do ícone (arquivos existentes)", [("atual (manifesto)", IF / "candidatas/d2/records/ORN126_ornament.png"),
                                                             ("recuo EN x23,8", IF / "candidatas/d2/records/ORN126_ornament_recuo_EN_x23.8.png"),
                                                             ("recuo EN x24,3", IF / "candidatas/d2/records/ORN126_ornament_recuo_EN_x24.3.png")]))
