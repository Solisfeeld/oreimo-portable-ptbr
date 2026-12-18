#!/usr/bin/env python3
"""Folha (29/11): os 9 balões reservados do D2 — balão JP × balão EN × proposta PT (texto; nada composto), com a fala portuguesa
registrada a que o balão corresponde. Fonte das propostas: BALOES_RESERVADOS_PROPOSTAS_29nov.tsv (não importado em lugar nenhum)."""
import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; AQUI = Path(__file__).resolve().parent
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 17)
FG = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
rows = list(csv.DictReader(open(AQUI / "BALOES_RESERVADOS_PROPOSTAS_29nov.tsv", encoding="utf-8"), delimiter="\t"))
E = 0.5; BW, BH = int(512 * E), int(128 * E)


def bal(v, nome):
    im = Image.open(R / f"build/imagens/disco2/{v}/image_tukkomi__{nome}.gim.png").convert("RGBA"); im = im.resize((BW, BH), Image.LANCZOS)
    b = Image.new("RGBA", im.size, (150, 150, 150, 255)); b.alpha_composite(im); return b.convert("RGB")


W = 1500; H = 70 + len(rows) * (BH + 70); can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "D2 — 9 balões de réplica reservados: propostas PT para escolha (29/11). Nada composto; revisão humana mantida.", font=FB, fill="black")
d.text((10, 30), "Balões a 50 % (fundo cinza = transparência). 'Fala PT registrada' = tradução existente da fala citada (externa; não importada).", font=F, fill="black")
y = 64
for r in rows:
    d.text((10, y), r["balao"], font=FB, fill="black")
    can.paste(bal("jp", r["balao"]), (10, y + 24)); can.paste(bal("en", r["balao"]), (10 + BW + 10, y + 24))
    x = 10 + 2 * (BW + 10) + 10
    d.text((x, y + 20), f"Proposta: {r['proposta_balao']}", font=FG, fill=(0, 110, 0))
    if r["alternativa"] not in ("—", ""): d.text((x, y + 50), f"alternativa: {r['alternativa']}", font=F, fill=(60, 60, 60))
    d.text((x, y + 72), f"Fala PT registrada: {r['pt_registrada_da_fala (tradução externa; não importada)']}", font=F, fill="black")
    y += BH + 70
out = AQUI / "BALOES_RESERVADOS_PROPOSTAS_29nov.png"; can.save(out); print(out, can.size)
