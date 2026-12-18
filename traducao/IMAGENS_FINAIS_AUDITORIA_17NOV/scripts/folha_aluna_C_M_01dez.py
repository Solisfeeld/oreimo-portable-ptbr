#!/usr/bin/env python3
"""Folha (01/12): ORN102 — EN × C atual × C com o "M" corrigido: ícone 1×/6×, pequeno 6×, detalhe do M (imagem 16×) e o M da marca isolado
(camada, 16×). Camadas gravadas como PNG auxiliares em candidatas/.../linha_unica_C_M_01dez/folha_aux/. build/venv/bin/python folha_aluna_C_M_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_en as M  # noqa: E402
import aluna_102_marca_C_01dez as C0  # noqa: E402

L = C / "aluna_en"; X = L / "linha_unica_C_M_01dez"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
E = C0.EN
cam = {"en": M.marca("MIDDLE", [E["cap"], E["x"], E["topo"], E["track"], E["wd"], E["sx"], E["wg"]], k=8),
       "c": np.load(L / "linha_unica_C_01dez/camada_marca_102_C_linha_unica.npy"), "cm": np.load(X / "camada_marca_102_C_M.npy")}
for k, m in cam.items():
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = 255; a[..., 3] = (m * 255).round().clip(0, 255); Image.fromarray(a, "RGBA").save(AUX / f"camada_{k}.png")
CX_EN = (0, 46, 56, 88); CX_C = (54, 50, 78, 82)        # caixas do detalhe do M (x0, y0, x1, y1)
col = lambda o, m, k, cx: {"o": o, "m": m, "camada": AUX / f"camada_{k}.png", "det": o, "cx": cx}
cols = [("EN (M de MIDDLE)", col(B / "en/image_ornament__ORN102.gim.png", B / "en/image_main__ORN102.gim.png", "en", CX_EN)),
        ("C atual", col(L / "linha_unica_C_01dez/ORN102_ornament_C_linha_unica.png", L / "linha_unica_C_01dez/ORN102_main_C_linha_unica.png", "c", CX_C)),
        ("C com o M corrigido", col(X / "ORN102_ornament_C_M.png", X / "ORN102_main_C_M.png", "cm", CX_C))]
# a função folha usa uma caixa por linha; o detalhe do M usa a caixa de cada coluna → uma folha por grupo de linhas, coladas
f1 = IF / "folhas/_aux_C_M_1.png"; f2 = IF / "folhas/_aux_C_M_2.png"
for f in (f1, f2):
    if f.exists():
        f.chmod(0o644); f.unlink()
folha([(n, d) for n, d in cols], [("ícone 1×", "o", 1, None), ("ícone 6×", "o", 6, None), ("pequeno 6×", "m", 6, None)],
      "ORN102 — marca d'água C: EN × C atual × C com o \"M\" corrigido", f1)
det = [(n, {"d": d["det"], "c": d["camada"]}) for n, d in cols]
im_d = []
for i, (n, d) in enumerate(cols):
    pass
# detalhe: caixas diferentes por coluna → monta à mão
from PIL import ImageDraw
from folha_podre_aluna_01dez import sobre, FT, FS
linhas = [("detalhe do M 16× (imagem)", "det"), ("M da marca isolado 16× (camada)", "camada")]
cel = [[sobre(d[ch], 16, d["cx"]) for _, d in cols] for _, ch in linhas]
larg = [max(cel[i][j].width for i in range(2)) for j in range(3)]; alt = [max(c.height for c in r) for r in cel]
Mg = 16; LR = 130; W = LR + sum(larg) + Mg * 4; H = 64 + sum(alt) + Mg * 3
out = Image.new("RGB", (W, H), (70, 70, 70)); dr = ImageDraw.Draw(out); x = LR + Mg
for j, (n, _) in enumerate(cols):
    dr.text((x, 20), n, font=FT, fill=(255, 230, 120)); x += larg[j] + Mg
y = 64
for i, (rot, _) in enumerate(linhas):
    dr.text((Mg, y + 4), rot, font=FS, fill=(220, 220, 220)); x = LR + Mg
    for j in range(3):
        out.paste(cel[i][j], (x, y)); x += larg[j] + Mg
    y += alt[i] + Mg
a = Image.open(f1); W2 = max(a.width, out.width); fin = Image.new("RGB", (W2, a.height + out.height), (70, 70, 70)); fin.paste(a, (0, 0)); fin.paste(out, (0, a.height))
dst = IF / "folhas/ORN102_marca_C_M_corrigido_01dez.png"; fin.save(dst); dst.chmod(0o444); f1.chmod(0o644); f1.unlink(); print(dst, fin.size)
