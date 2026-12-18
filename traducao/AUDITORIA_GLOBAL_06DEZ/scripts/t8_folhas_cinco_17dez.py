#!/usr/bin/env python3
"""T-8 (17/12/2026): folha de conferência de cada uma das 5 páginas da redação revisada — capturas REAIS do PPSSPP.
Linha 1 (software 1×, 1:1): ANTES (vigente) | COMPACTADA E4 (ISO de teste v1) | REVISADA (ISO de teste v2).
Linha 2: REVISADA em OpenGL 2× (quadro do vídeo, 960×544, sem redução). PNG sem perda.
Saída: T8_CORRECAO_COMPLETA_17DEZ/cinco_paginas_17dez/CONFERENCIA_D<d>_<pág>.png"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
V = ROOT / "testes/visuais/T8_17dez"
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_CORRECAO_COMPLETA_17DEZ/cinco_paginas_17dez"
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
PAST = {"1": ("s16_D1_ANTES_estavel_sw1x", "s17_D1_DEPOIS_estavel_sw1x", "s18_D1_v2_sw1x"),
        "2": ("s15_D2_ANTES_estavel_sw1x", "s14_D2_DEPOIS_teste_sw1x", "s19_D2_v2_sw1x")}
PAGS = [("1", "No05_p1", "2533", "REVISADA"), ("2", "No08_p1", "2610", "REVISADA"), ("2", "No08_p2", "2611", "REVISADA"),
        ("2", "No09_p1", "2614", "REVISADA"), ("2", "No34_p2", "2700", "= COMPACTADA (mantida)")]


def main():
    for d, p, tok, rot3 in PAGS:
        a, c, v = PAST[d]
        ims = [Image.open(V / a / "capturas" / f"ANTES_D{d}_{p}_a.png").convert("RGB"),
               Image.open(V / c / "capturas" / f"DEPOIS_D{d}_{p}_a.png").convert("RGB"),
               Image.open(V / v / "capturas" / f"V2_D{d}_{p}_a.png").convert("RGB")]
        gl = Image.open(OUT / f"gl2x_D{d}" / f"GL2x_V2_D{d}_{p}.png").convert("RGB")
        W, H = 3 * 480 + 40, 34 + 24 + 272 + 30 + 24 + 544 + 10
        o = Image.new("RGB", (W, H), (28, 28, 28))
        dr = ImageDraw.Draw(o)
        dr.text((10, 8), f"D{d} {p} (token {tok}) — capturas reais PPSSPP, ISO de TESTE (nada promovido)", fill=(255, 255, 255), font=FB)
        rots = [("ANTES — vigente (sw 1×)", (255, 120, 120)), ("COMPACTADA E4 — ISO de teste v1 (sw 1×)", (255, 200, 90)),
                (f"{rot3} — ISO de teste v2 (sw 1×)", (120, 255, 120))]
        for k, (im, (t, cor)) in enumerate(zip(ims, rots)):
            x = 10 + k * 490
            dr.text((x, 38), t, fill=cor, font=F)
            o.paste(im, (x, 58))
        dr.text((10, 58 + 272 + 8), f"{rot3} — ISO de teste v2 em OpenGL 2× (quadro do vídeo, 960×544)", fill=(120, 255, 120), font=F)
        o.paste(gl, ((W - 960) // 2, 58 + 272 + 30))
        o.save(OUT / f"CONFERENCIA_D{d}_{p}.png")
        print(OUT / f"CONFERENCIA_D{d}_{p}.png")


if __name__ == "__main__":
    main()
