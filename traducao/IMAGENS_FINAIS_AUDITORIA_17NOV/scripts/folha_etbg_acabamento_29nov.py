#!/usr/bin/env python3
"""Folha (29/11): et_bg D1, et_bg D2, et_bg2 D2 — EN × candidata/aprovado atual × acabamento do EN (v3). 1× inteiro; cabeçalho 6×; 12×;
lado a lado dos dois discos (consistência); medidas de cor."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; C = IF / "candidatas"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
REC = [("et_bg D1", R / "build/imagens/en/image_title__image_title__et_bg.gim.gz.png", C / "d1/et_bg.gim.gz.png", "aprovado (20/11)", C / "d1/et_bg_acabamentoEN_v3_29nov.png", 104, 164),
       ("et_bg D2", R / "build/imagens/disco2/en/image_title__image_title__et_bg.gim.gz.png", C / "d2/et_bg_D2_padrao20nov_29nov.png", "candidata (29/11)", C / "d2/et_bg_acabamentoEN_v3_29nov.png", 74, 164),
       ("et_bg2 D2", R / "build/imagens/disco2/en/image_title__image_title__et_bg2.gim.gz.png", C / "d2/et_bg2.gim.gz.png", "tipografia aprovada (20/11)", C / "d2/et_bg2_acabamentoEN_v3_29nov.png", 50, 164)]
med = json.loads((C / "medidas_etbg_acabamentoEN_29nov.json").read_text(encoding="utf-8"))


def z(p, box, e):
    im = Image.open(p).convert("RGBA"); im = im.crop(box) if box else im; im = im.resize((im.width * e, im.height * e), Image.NEAREST)
    b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); return b.convert("RGB")


W = 3 * (512 + 20) + 20; can = Image.new("RGB", (W, 6000), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "et_bg (D1 e D2) e et_bg2 (D2) — acabamento do lettering com o tratamento do EN (v3), mesma geometria do padrão de 20/11 — 29/11", font=FB, fill="black")
d.text((10, 30), "Tratamento medido no EN do D2 (igual em et_bg e et_bg2): núcleo rosado-acinzentado (100,93,97) com cobertura < 1, meio-tom nas bordas, sombra creme "
       "(249,231,225) graduada (+1,+1 0,66 · 0,+1 0,44 · +1,0 0,36…); massa de tinta e de sombra = a do EN.", font=F, fill="black")
y = 60
for nome, en, at, rot_at, nv, x0, y0 in REC:
    d.text((10, y), f"{nome} — EN  |  atual: {rot_at}  |  NOVA: acabamento do EN (v3)", font=FB, fill="black"); y += 26
    for i, p in enumerate((en, at, nv)): can.paste(z(p, None, 1), (10 + i * 532, y))
    y += 272 + 10
    for i, p in enumerate((en, at, nv)):
        can.paste(z(p, (x0, 158, x0 + 85, 178), 6), (10 + i * 532, y))
    y += 20 * 6 + 4
    for i, p in enumerate((en, at, nv)):
        can.paste(z(p, (x0 + 2, 162, x0 + 44, 175), 12), (10 + i * 532, y))
    y += 13 * 12 + 6
    m = med[nome.replace("et_bg2 D2", "D2 et_bg2").replace("et_bg D2", "D2 et_bg").replace("et_bg D1", "D1 et_bg")]
    d.text((10, y), f"v3: cobertura do núcleo {m['cobertura_nucleo']} · meio-tom borda {m['w4']}/{m['wd']} · escala da sombra {m['escala_sombra']} · luminância da tinta p10/p50/p90 "
           f"{m['L_tinta_p10_p50_p90']} · arte fora do texto: {m['fora_px_alterados']} px com Δ ≤ {m['fora_dif_max']} (paleta 256) · alfa = JP", font=F, fill="black")
    y += 34
d.text((10, y), "Consistência entre os discos — cabeçalho a 3×: D1 et_bg v3 | D2 et_bg v3 | D2 et_bg2 v3", font=FB, fill="black"); y += 26
for nome, en, at, rot_at, nv, x0, y0 in REC:
    can.paste(z(nv, (x0 - 6, 156, x0 + 330, 178), 3), (10, y)); y += 22 * 3 + 8
out = IF / "folhas/ETBG_acabamento_EN_D1_D2_29nov.png"; can.crop((0, 0, W, y + 10)).save(out); print(out, y)
