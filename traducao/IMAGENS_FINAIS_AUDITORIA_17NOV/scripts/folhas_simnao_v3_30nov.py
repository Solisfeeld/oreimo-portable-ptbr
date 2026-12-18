#!/usr/bin/env python3
"""Folhas do SIM/NÃO v3 (30/11, 3ª rodada): 1) YES | SIM atual (v2) | SIM nova (I −1 px) | SIM nova (I −2 px);
2) NO | NÃO atual (v1) | Figma (captura, reamostrada nas coordenadas da textura pelo registro da faixa) | NÃO nova (Figma).
Cada folha: 128×128 (1×, 6×, 12×, 24× do lettering) e 64×48 (1×, 6×, 12×, 24×). Recusa sobrescrever.
Uso: build/venv/bin/python folhas_simnao_v3_30nov.py   (_b: rótulos sem "−", que a fonte não tem; a 1ª geração fica preservada)"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import map_coordinates

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simnao_en_30nov as M  # noqa: E402

IF = M.IF; B = M.B; V1 = IF / "candidatas/d2/simnao_en_30nov"; V3 = IF / "candidatas/d2/simnao_v3_30nov"; OUT = IF / "folhas"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 26)
CORTE = {"ornament": (22, 36, 100, 82), "main": None}


def figma(nome, tipo):
    """captura do Figma reamostrada nas coordenadas da textura (RGB opaco: o cinza é o fundo da captura, não transparência)"""
    x0, sx, sy, ox, oy = M.REG_CAP[nome]; p = np.array(Image.open(M.CAP).convert("RGB")).astype(float)[7:121, x0:x0 + 152]
    if tipo == "main":
        Y, X = np.mgrid[0:48, 0:64]; yy, xx = (Y + 0.5) * sy + oy - 0.5, (X + 0.5) * sx + ox - 0.5
    else:
        Y, X = np.mgrid[0:128, 0:128]; yy, xx = (Y * 0.375 + 0.5) * sy + oy - 0.5, (X * 0.375 + 0.5) * sx + ox - 0.5
    rgb = np.stack([map_coordinates(p[..., c], [yy, xx], order=1, mode="nearest") for c in range(3)], -1)
    return Image.fromarray(np.concatenate([np.clip(rgb, 0, 255), np.full(rgb.shape[:2] + (1,), 255.0)], -1).astype(np.uint8), "RGBA")


def ampliar(im, k, caixa=None):
    im = im.convert("RGBA")
    if caixa: im = im.crop(caixa)
    g = im.resize((im.width * k, im.height * k), Image.NEAREST)
    y, x = np.mgrid[0:g.height, 0:g.width]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(g); return bg.convert("RGB")


def folha(nome, titulo, notas, colunas_por_tipo):
    blocos = []
    for tipo, dim in (("ornament", "128×128"), ("main", "64×48")):
        cols = colunas_por_tipo[tipo]
        for rot, k, cx in (("1×", 1, None), ("6×", 6, None), ("12×", 12, None), ("24×" + (" (lettering, x 22–100, y 36–82)" if tipo == "ornament" else ""), 24, CORTE[tipo])):
            blocos.append((f"{dim} — {rot}", [(c, ampliar(im, k, cx)) for c, im in cols]))
    W = max(sum(max(i.width, 300) + 24 for _, i in l) for _, l in blocos) + 20
    H = 60 + 26 * len(notas) + sum(max(i.height for _, i in l) + 70 for _, l in blocos)
    can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
    d.text((10, y), titulo, font=FB, fill="black"); y += 38
    for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
    for rot, l in blocos:
        y += 8; d.text((10, y), rot, font=FB, fill=(150, 0, 0)); y += 32; x = 10
        for c, im in l:
            d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 300) + 24
        y += max(i.height for _, i in l) + 30
    out = OUT / nome; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


def main():
    ab = lambda p: Image.open(p)
    folha("SIM_v3_YES_atual_nova_30nov_b.png", "ORN100 SIM — YES original | SIM atual (v2) | SIM nova: I -1 px | SIM nova: I -2 px",
          ["S e M = exatamente os da v2 (sem deformar nem achatar). Só o I muda: 1 ou 2 px mais baixo (o pé fica na base; desce o topo) e",
           "centralizado pela aproximação mais próxima de cada lado: vão mínimo S–I / I–M = 6,7 / 12,2 px na v2 -> 9,7 / 9,7 px.",
           "Alturas S / I / M: v2 26,5 / 22,7 / 18,7 -> I -1: 21,7 -> I -2: 20,7. 64×48 = redução 0,375 do 128 (mesmo método do EN)."],
          {t: [("YES (EN)", ab(B / f"en/image_{t}__ORN100.gim.png")), ("SIM atual (v2)", ab(V1 / f"ORN100_{t}_SIM_v2_espaco.png")),
               ("SIM nova (I -1 px)", ab(V3 / f"ORN100_{t}_SIM_v3_I-1px.png")), ("SIM nova (I -2 px)", ab(V3 / f"ORN100_{t}_SIM_v3_I-2px.png"))]
           for t in ("ornament", "main")})
    folha("NAO_v3_NO_atual_figma_nova_30nov_b.png", "ORN101 NÃO — NO original | NÃO atual (v1) | Figma (captura) | NÃO nova (Figma)",
          ["NÃO nova = desenho do Figma: esqueletos de N, Ã (com til) e O AJUSTADOS à sua captura com o modelo de borrão dela (redução para 48 px +",
           "ampliação); erro médio 0,045 no 128. Traço 3,72 px (o mesmo do EN), til 3,49 px. Posição, inclinação, espaçamento, til e relação N/Ã/O = Figma.",
           "Como no Figma, o til encosta na borda de cima da faixa (41 px na borda semitransparente ganham o branco do til).",
           "Coluna Figma = a captura (64×48 ampliado ~2,4×) reamostrada nas coordenadas da textura: é borrada por natureza; no 128 não há original."],
          {t: [("NO (EN)", ab(B / f"en/image_{t}__ORN101.gim.png")), ("NÃO atual (v1)", ab(V1 / f"ORN101_{t}_NAO_v1.png")),
               ("Figma (captura)", figma("NAO", t)), ("NÃO nova (Figma)", ab(V3 / f"ORN101_{t}_NAO_figma.png"))] for t in ("ornament", "main")})


if __name__ == "__main__":
    main()
