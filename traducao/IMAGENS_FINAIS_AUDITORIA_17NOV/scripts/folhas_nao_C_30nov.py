#!/usr/bin/env python3
"""Folhas do NÃO C (30/11): NO × NÃO A × NÃO B × NÃO C em 1×, 6×, 12×, 24× + DESTAQUE (C com os pixels do Ã/til recompostos em azul e os resíduos
brancos removidos em vermelho; B × C ampliados no Ã). Uma folha por tamanho (≤ 8000 px). Recusa sobrescrever."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import folhas_simnao_v3_30nov as FV  # noqa: E402

V3 = FV.V3; B = FV.B
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)


def marcado(tipo, k, caixa=None):
    im = Image.open(V3 / f"ORN101_{tipo}_NAO_C.png").convert("RGBA")
    res = np.load(V3 / ("residuos_C_128.npy" if tipo == "ornament" else "residuos_C_64.npy"))
    mud = np.load(V3 / "mudanca_A_til_C_128.npy") if tipo == "ornament" else None
    g = FV.ampliar(im, k, caixa); d = ImageDraw.Draw(g); x0, y0 = (caixa[0], caixa[1]) if caixa else (0, 0)
    if mud is not None:
        for y, x in zip(*np.where(mud)):
            d.rectangle(((x - x0) * k, (y - y0) * k, (x - x0 + 1) * k - 1, (y - y0 + 1) * k - 1), outline=(0, 90, 255), width=max(1, k // 8))
    for y, x in zip(*np.where(res)):
        d.rectangle(((x - x0) * k - 2, (y - y0) * k - 2, (x - x0 + 1) * k + 1, (y - y0 + 1) * k + 1), outline=(255, 0, 0), width=max(2, k // 5))
    return g


def residuos_antes(tipo, k, caixa=None):
    """B com os resíduos (que a C remove) marcados em vermelho"""
    im = Image.open(V3 / f"ORN101_{tipo}_NAO_B_centro_NO.png").convert("RGBA")
    res = np.load(V3 / ("residuos_C_128.npy" if tipo == "ornament" else "residuos_C_64.npy"))
    g = FV.ampliar(im, k, caixa); d = ImageDraw.Draw(g); x0, y0 = (caixa[0], caixa[1]) if caixa else (0, 0)
    for y, x in zip(*np.where(res)):
        d.rectangle(((x - x0) * k - 2, (y - y0) * k - 2, (x - x0 + 1) * k + 1, (y - y0 + 1) * k + 1), outline=(255, 0, 0), width=max(2, k // 5))
    return g


def main():
    ab = Image.open
    for tipo, dim in (("ornament", "128x128"), ("main", "64x48")):
        cols = [("NO (EN original)", ab(B / f"en/image_{tipo}__ORN101.gim.png")), ("NAO A (Figma)", ab(V3 / f"ORN101_{tipo}_NAO_figma.png")),
                ("NAO B (centro do NO)", ab(V3 / f"ORN101_{tipo}_NAO_B_centro_NO.png")), ("NAO C (nova)", ab(V3 / f"ORN101_{tipo}_NAO_C.png"))]
        linhas = [(f"{dim} - {r}", [(c, FV.ampliar(im, k, cx)) for c, im in cols]) for r, k, cx in
                  (("1x", 1, None), ("6x", 6, None), ("12x", 12, None), ("24x" + (" (lettering)" if tipo == "ornament" else ""), 24, FV.CORTE[tipo]))]
        kd = 24 if tipo == "ornament" else 36; cx = (48, 34, 82, 72) if tipo == "ornament" else (10, 10, 40, 34)
        linhas.append((f"DESTAQUE {kd}x — vermelho = residuos brancos removidos; azul = pixels do A/til recompostos",
                       [("B (residuos marcados)", residuos_antes(tipo, kd, cx)), ("C (mudancas marcadas)", marcado(tipo, kd, cx))]))
        notas = ["C = B com: A 1 px mais baixo (escala uniforme 0,957 no meio da altura; til acompanha o apice) + residuos do EN removidos (voltam ao verde da faixa).",
                 "N e O identicos a B. Margens: til ate a parte transparente 1 -> 2 px; pes do A abaixo da margem do EN 5 -> 2 px; vao til-A 1,0 px.",
                 "Residuos removidos: 128 = 4 px (75,41) (70,52) (72,59) (40,74); 64x48 = 7 px. 64x48 = reducao 0,375 do 128."]
        W = max(sum(max(i.width, 320) + 24 for _, i in l) for _, l in linhas) + 20
        H = 60 + 26 * len(notas) + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
        can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
        d.text((10, y), f"ORN101 NAO ({dim}) — NO original x NAO A x NAO B x NAO C", font=FB, fill="black"); y += 42
        for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
        for rot, l in linhas:
            d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 320) + 24
            y += max(i.height for _, i in l) + 40
        assert max(can.size) <= 8000, can.size
        out = FV.OUT / f"NAO_C_{dim}_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
