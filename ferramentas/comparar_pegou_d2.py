#!/usr/bin/env python3
"""Folha JP × PT do "Pegou!" do Disco 2 → testes/visuais/disco2/imagens/pegou_jp_pt.png.

Colunas: JP 1:1, PT anterior 1:1 (se --antes DIR), PT atual 1:1, as mesmas ampliadas ×4 na região do letreiro, e as
faixas do degradê (mediana de cada linha do interior das letras: JP medido na camada comum | anterior | atual).
Imprime a diferença máxima por linha entre o degradê do PT e o do JP em todos os 56 cut-ins.
Uso: build/venv/bin/python ferramentas/comparar_pegou_d2.py [--antes DIR] [--cuts 102 110 ...]
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import disco2_imagens as d  # noqa: E402
import ornamentos  # noqa: E402


def faixa(arr, inter, y):
    m = inter[y]
    return tuple(int(v) for v in np.median(arr[y][m], 0)) if m.sum() >= 4 else None


def main():
    import cv2
    ap = argparse.ArgumentParser()
    ap.add_argument("--antes")
    ap.add_argument("--cuts", type=int, nargs="*", default=[102, 110, 117, 125, 140, 153])
    a = ap.parse_args()
    _, (ytop, ybot), tab = d.perfil_get_jp()
    ref = {r[0]: np.array(r[1:4]) for r in tab}
    atual = lambda k: Image.open(d.SAIDA / f"CUT_ORN{k}.gim.png").convert("RGBA")
    antes = (lambda k: Image.open(Path(a.antes) / f"CUT_ORN{k}.gim.png").convert("RGBA")) if a.antes else None
    inters = {}
    for k in d.CUTS:
        _e, cl, _cf = ornamentos.camada_pegou(k)
        inters[k] = cv2.erode((cl > 0.95).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    for nome, fn in (("anterior", antes), ("atual", atual)):
        if fn is None:
            continue
        difs = []
        for k in d.CUTS:
            arr = np.array(fn(k).convert("RGB")).astype(int)
            difs += [np.abs(np.array(faixa(arr, inters[k], y)) - ref[y]).max() for y in ref if faixa(arr, inters[k], y)]
        print(f"degradê PT {nome} × JP: diferença por linha máx {max(difs)}, média {np.mean(difs):.1f} (0–255, 56 cut-ins)")
    cols = [("JP", lambda k: ornamentos._png(f"image_cutin__CUT_ORN{k}.gim.png"))] + \
           ([("PT anterior", antes)] if antes else []) + [("PT corrigido", atual)]
    Z, cw, ch = 4, 116 * 4, 54 * 4
    n = len(cols)
    W = Image.new("RGB", (20 + n * 136 + n * (cw + 10) + 30 * n + 20, 30 + len(a.cuts) * (ch + 12)), (48, 48, 48))
    dr = ImageDraw.Draw(W)
    x1 = [10 + i * 136 for i in range(n)]
    xz = [10 + n * 136 + i * (cw + 10) for i in range(n)]
    xg = xz[-1] + cw + 16
    for i, (t, _f) in enumerate(cols):
        dr.text((x1[i], 8), f"{t} 1:1", fill="white")
        dr.text((xz[i], 8), f"{t} x4", fill="white")
    dr.text((xg, 8), "degradê", fill="white")
    for r, k in enumerate(a.cuts):
        y = 26 + r * (ch + 12)
        for i, (_t, fn) in enumerate(cols):
            bg = Image.new("RGBA", (128, 128), (48, 48, 48, 255))
            bg.alpha_composite(fn(k).convert("RGBA"))
            W.paste(bg.convert("RGB"), (x1[i], y))
            W.paste(bg.crop((6, 74, 122, 128)).resize((cw, ch), Image.NEAREST).convert("RGB"), (xz[i], y))
            arr = np.array(fn(k).convert("RGB"))
            for yy in range(ytop, ybot + 1):
                c = (tuple(int(v) for v in ref[yy]) if yy in ref else None) if i == 0 else faixa(arr, inters[k], yy)
                if c:
                    dr.rectangle((xg + i * 24, y + (yy - 74) * Z, xg + i * 24 + 20, y + (yy - 74) * Z + Z - 1), fill=c)
        dr.text((x1[0], y + 130), f"ORN{k}", fill=(255, 255, 0))
    out = ROOT / "testes" / "visuais" / "disco2" / "imagens" / "pegou_jp_pt.png"
    W.save(out)
    print("->", out)


if __name__ == "__main__":
    main()
