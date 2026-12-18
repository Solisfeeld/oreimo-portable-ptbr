#!/usr/bin/env python3
"""Folha (29/11): D2 et_bg — JP × EN × PT de 17/11 × nova candidata (padrão de 20/11). 1× (imagem inteira), cabeçalho a 3× e lettering a 6×;
referências do padrão aprovado (et_bg do D1 e et_bg2 do D2) a 3×."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
V = [("JP D2", R / "build/imagens/disco2/jp/image_title__image_title__et_bg.gim.gz.png"),
     ("EN D2", R / "build/imagens/disco2/en/image_title__image_title__et_bg.gim.gz.png"),
     ("PT de 17/11 (fora do padrão)", IF / "candidatas/d2/et_bg.gim.gz.png"),
     ("NOVA — padrão de 20/11", IF / "candidatas/d2/et_bg_D2_padrao20nov_29nov.png")]
REF = [("referência: et_bg D1 APROVADO", IF / "candidatas/d1/et_bg.gim.gz.png"), ("referência: et_bg2 D2 (tipografia aprovada)", IF / "candidatas/d2/et_bg2.gim.gz.png")]


def z(p, box, e):
    im = Image.open(p).convert("RGBA"); c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, (255, 255, 255, 255)); b.alpha_composite(c); return b.convert("RGB")


W = 2 * 512 + 40; can = Image.new("RGB", (W, 3000), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "D2 image_title/et_bg.gim.gz — correção no padrão tipográfico aprovado em 20/11 (29/11)", font=FB, fill="black")
d.text((10, 32), "Base = JP do D2 (arte intacta); só o trecho do texto JP na placa foi limpo (cor de cada linha da própria placa)", font=F, fill="black")
d.text((10, 52), "e recebeu o lettering de pixel do padrão (mesmo alfabeto, núcleo e sombra do D1/et_bg2; '…nai_omake').", font=F, fill="black")
y = 82
for i in range(0, 4, 2):
    for k in range(2):
        rot, p = V[i + k]; x = 10 + k * (512 + 20)
        d.text((x, y), rot + " — 1×", font=FB if "NOVA" in rot else F, fill="black"); can.paste(z(p, None, 1), (x, y + 24))
    y += 24 + 272 + 16
d.text((10, y), "Cabeçalho a 3× (x 60–420, linhas 156–178)", font=F, fill="black"); y += 24
for rot, p in V + REF:
    box = (60, 156, 420, 178) if p not in [q for _, q in REF] else ((100, 156, 386, 178) if "d1" in str(p) else (44, 156, 404, 178))
    d.text((10, y), rot, font=FB if "NOVA" in rot else F, fill="black"); im = z(p, box, 3); can.paste(im, (10, y + 22)); y += 22 + im.height + 8
d.text((10, y + 6), "Lettering a 6× (início da frase: x 74–244, linhas 160–176)", font=F, fill="black"); y += 30
for rot, p in V:
    d.text((10, y), rot, font=FB if "NOVA" in rot else F, fill="black"); im = z(p, (74, 160, 244, 176), 6); can.paste(im, (10, y + 22)); y += 22 + im.height + 8
out = IF / "folhas/D2_et_bg_padrao20nov_29nov.png"; can.crop((0, 0, W, y + 10)).save(out); print(out, can.crop((0, 0, W, y + 10)).size)
