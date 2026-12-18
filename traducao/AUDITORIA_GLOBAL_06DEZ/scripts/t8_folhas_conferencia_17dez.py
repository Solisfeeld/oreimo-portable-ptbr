#!/usr/bin/env python3
"""T-8 (17/12/2026): folhas de conferência ANTES × DEPOIS com capturas REAIS do PPSSPP (software 1×, PNG sem perda).

* pares 1:1 (960×300): à esquerda ANTES (ISO vigente: entrega do D1 / EXP do D2), à direita DEPOIS (ISO de teste T8), com rótulo;
* folhas gerais 0,5× de todas as páginas DEPOIS (D1 87, D2 78) e de todas as ANTES (diagnóstico).
Uso: t8_folhas_conferencia_17dez.py <dir_ANTES_D1> <dir_DEPOIS_D1> <dir_ANTES_D2> <dir_DEPOIS_D2> <saída>
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

from PIL import ImageFont
FONTE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)  # rótulos com acentos e travessão

DESTAQUES = {  # (disco, página): motivo
    **{("1", p): "título longo em 2 linhas (aprovado 16/12)" for p in
       ["No06_p1", "No06_p2", "No06_p3", "No08_p1", "No08_p2", "No18_p1", "No18_p2", "No46_p1", "No64_p1"]},
    ("1", "No21_p1"): "Tratar como estranho", ("1", "No22_p1"): "Irmão mais velho da Kirino, não é?",
    ("2", "No50_p1"): "ORN149 (PODRE)",
    **{dp: "REDAÇÃO E4 — texto alterado (não cabia em 7 linhas); AGUARDA DECISÃO DO MIKE" for dp in
       [("1", "No05_p1"), ("2", "No08_p1"), ("2", "No08_p2"), ("2", "No09_p1"), ("2", "No34_p2")]},
    ("1", "No61_p1"): "nota ※ na última linha, como no JP (3 linhas em branco → 2)"}


def par(da, dd, d, p, rot, out):
    a = Image.open(da / f"ANTES_D{d}_{p}_a.png").convert("RGB")
    b = Image.open(dd / f"DEPOIS_D{d}_{p}_a.png").convert("RGB")
    img = Image.new("RGB", (960, 300), (30, 30, 30))
    img.paste(a, (0, 28)); img.paste(b, (480, 28))
    dr = ImageDraw.Draw(img)
    dr.text((6, 4), f"ANTES (vigente) — D{d} {p}", fill=(255, 120, 120), font=FONTE)
    dr.text((486, 4), f"DEPOIS (ISO de teste T8) — D{d} {p}", fill=(120, 255, 120), font=FONTE)
    if rot:
        dr.text((6, 16), rot, fill=(255, 255, 0), font=FONTE)
    img.save(out)


def geral(pasta, padrao, out, rot):
    fs = sorted(pasta.glob(padrao))
    col, w, h = 6, 240, 136
    lin = (len(fs) + col - 1) // col
    img = Image.new("RGB", (col * w, 20 + lin * (h + 14)), (30, 30, 30))
    dr = ImageDraw.Draw(img)
    dr.text((4, 4), rot, fill=(255, 255, 0), font=FONTE)
    for i, f in enumerate(fs):
        x, y = (i % col) * w, 20 + (i // col) * (h + 14)
        img.paste(Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS), (x, y + 14))
        dr.text((x + 3, y + 1), f.stem[:-2], fill=(220, 220, 220), font=FONTE)
    img.save(out)


def main():
    da1, dd1, da2, dd2, out = (Path(x) for x in sys.argv[1:6])
    (out / "pares_1x").mkdir(parents=True, exist_ok=True)
    pastas = {"1": (da1, dd1), "2": (da2, dd2)}
    for (d, p), rot in DESTAQUES.items():
        par(*pastas[d], d, p, rot, out / "pares_1x" / f"D{d}_{p}_ANTES_x_DEPOIS.png")
    for d in "12":
        for p in sorted(x.name[len(f"DEPOIS_D{d}_"):-6] for x in pastas[d][1].glob(f"DEPOIS_D{d}_No*_a.png")):
            alvo = out / "pares_1x" / f"D{d}_{p}_ANTES_x_DEPOIS.png"
            if not alvo.exists():
                par(*pastas[d], d, p, "", alvo)
        geral(pastas[d][1], f"DEPOIS_D{d}_No*_a.png", out / f"GERAL_D{d}_DEPOIS_todas_as_paginas.png",
              f"D{d} — DEPOIS (ISO de teste T8), todas as páginas das Dicas — capturas reais PPSSPP sw 1x")
        geral(pastas[d][0], f"ANTES_D{d}_No*_a.png", out / f"DIAGNOSTICO_D{d}_ANTES_todas_as_paginas.png",
              f"D{d} — ANTES (vigente) — DIAGNÓSTICO, NÃO é resultado")
    print("ok")


if __name__ == "__main__":
    main()
