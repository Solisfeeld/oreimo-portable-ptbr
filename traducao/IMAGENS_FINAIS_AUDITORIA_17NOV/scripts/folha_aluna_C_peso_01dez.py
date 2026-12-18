#!/usr/bin/env python3
"""Folha (01/12): ORN102 — EN × C atual (M corrigido) × C refinada (peso do D e do A): ícone, pequeno e marca d'água ISOLADA (camada, sem o
texto branco) em 1×/3×/6×. A marca do EN isolada = camada do modelo do EN (reconstrução; na textura original ela só existe composta).
  build/venv/bin/python folha_aluna_C_peso_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_en as M  # noqa: E402
import aluna_102_marca_C_01dez as C0  # noqa: E402

L = C / "aluna_en"; X1 = L / "linha_unica_C_M_01dez"; X2 = L / "linha_unica_C_peso_01dez"; AUX = X2 / "folha_aux"; AUX.mkdir(exist_ok=True)
E = C0.EN
cam = {"en": M.marca("MIDDLE", [E["cap"], E["x"], E["topo"], E["track"], E["wd"], E["sx"], E["wg"]], k=8),
       "cm": np.load(X1 / "camada_marca_102_C_M.npy"), "cp": np.load(X2 / "camada_marca_102_C_peso.npy")}
for k, m in cam.items():
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = 255; a[..., 3] = (m * 255).round().clip(0, 255); Image.fromarray(a, "RGBA").save(AUX / f"camada_{k}.png")
cols = [("EN", {"o": B / "en/image_ornament__ORN102.gim.png", "m": B / "en/image_main__ORN102.gim.png", "c": AUX / "camada_en.png"}),
        ("C atual (M corrigido)", {"o": X1 / "ORN102_ornament_C_M.png", "m": X1 / "ORN102_main_C_M.png", "c": AUX / "camada_cm.png"}),
        ("C refinada (peso D e A)", {"o": X2 / "ORN102_ornament_C_peso.png", "m": X2 / "ORN102_main_C_peso.png", "c": AUX / "camada_cp.png"})]
cx = (0, 44, 128, 90)
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("marca isolada 1×", "c", 1, cx), ("marca isolada 3×", "c", 3, cx), ("marca isolada 6×", "c", 6, cx)]
folha(cols, lin, "ORN102 — marca d'água C: EN × C atual × C refinada (peso do D e do A)", IF / "folhas/ORN102_marca_C_peso_01dez.png")
