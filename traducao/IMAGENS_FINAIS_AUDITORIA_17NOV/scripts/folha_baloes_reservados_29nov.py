#!/usr/bin/env python3
"""Folha (29/11): 9 balões reservados do D2 — JP × EN × PT (candidatas finais, cadeia aprovada) a 1× + ampliações 2× dos 3 que saem do balão;
referência: balão aprovado mais longo (CKUR_0005TB)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; FIN = IF / "candidatas/d2/baloes_reservados_29nov/final"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 17)
med = json.loads((FIN / "medidas_final.json").read_text(encoding="utf-8"))
BG = (120, 130, 150)


def c(p, e=1, box=None):
    im = Image.open(p).convert("RGBA"); im = im.crop(box) if box else im; im = im.resize((im.width * e, im.height * e), Image.NEAREST)
    b = Image.new("RGBA", im.size, BG + (255,)); b.alpha_composite(im); return b.convert("RGB")


W = 3 * 512 + 40; can = Image.new("RGB", (W, 4000), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "D2 — 9 balões de réplica reservados: candidatas PT (29/11) no padrão dos balões aprovados — JP × EN × PT, 1×", font=FB, fill="black")
d.text((10, 30), "Cadeia aprovada: tukkomi.py (Noto Sans CJK Bold 25 px, 1 linha, centro no □) → GIM P8 → anel laranja do D2 → degradê do miolo. "
       "Fundo azul-acinzentado = transparência. Revisão humana das falas: pendência à parte.", font=F, fill="black")
y = 60
for k, x in (("JP", 10), ("EN", 10 + 512 + 10), ("PT (candidata)", 10 + 2 * 522)): d.text((x, y), k, font=FB, fill="black")
y += 24
ref = [("CKUR_0005TB (APROVADO — referência)", R / "build/imagens/disco2/jp/image_tukkomi__CKUR_0005TB.gim.png", R / "build/imagens/disco2/en/image_tukkomi__CKUR_0005TB.gim.png",
        R / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/imagens/baloes_degrade/d2/CKUR_0005TB_v1.png", "Vamos numa loja de eletrônicos? (409 px)")]
linhas = ref + [(n, R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png", R / f"build/imagens/disco2/en/image_tukkomi__{n}.gim.png", FIN / f"{n}_v1.png",
                 f"{m['pt']} ({m['largura_tinta']} px{'; sai do balão' if m['letra_fora_do_balao_px'] > 50 else ''})") for n, m in med.items()]
for rot, pj, pe, pp, txt in linhas:
    d.text((10, y), f"{rot} — {txt}", font=FB if "APROVADO" not in rot else F, fill=(0, 100, 0) if "APROVADO" not in rot else (90, 90, 90))
    for i, p in enumerate((pj, pe, pp)): can.paste(c(p), (10 + i * 522, y + 22))
    y += 22 + 128 + 12
d.text((10, y + 4), "Ampliação 2× (linhas 16–112) dos que passam da borda do balão (anel laranja como no JP e nos aprovados):", font=FB, fill="black"); y += 30
for n in ("GSEN_0001TC", "CKUR_0016TC", "GSEN_0005TA"):
    d.text((10, y), f"{n} — JP (em cima) × PT (embaixo), 2×", font=F, fill="black")
    a = c(R / f"build/imagens/disco2/jp/image_tukkomi__{n}.gim.png", 2, (0, 16, 512, 112)); b = c(FIN / f"{n}_v1.png", 2, (0, 16, 512, 112))
    can.paste(a, (10, y + 20)); can.paste(b, (10, y + 20 + a.height + 6)); y += 20 + 2 * a.height + 18          # JP em cima, PT embaixo, 2× real
nota = ["GSEN_0001TC: o JP já transborda o balão (428 px de texto); o PT tem 454 px (x 32–485), dentro dos 512 px da imagem, sem compressão — é 26 px mais largo",
        "que o JP e 45 px mais largo que o maior balão aprovado (CKUR_0005TB, 409 px). Legível a 1×; se preferir mais folga, a redação pode encurtar (decisão sua).",
        "Todos: 146–230 cores; GIM no formato do JP sem quantização, ciclo 0; nenhum verde residual; 2 entradas no RES.DAT por balão (global + cópia por cena)."]
for k, t in enumerate(nota): d.text((10, y + 6 + k * 22), t, font=F, fill="black")
out = IF / "folhas/BALOES_RESERVADOS_D2_29nov.png"; can.crop((0, 0, W, y + 6 + len(nota) * 22 + 10)).save(out); print(out)
