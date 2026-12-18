#!/usr/bin/env python3
"""Folha (01/12): ORN103 — JP × EN × PT atual (ENSINO / MÉDIO, aprovada) × PT nova (MÉDIO): ícone e pequeno 1×/3×/6×, marca d'água isolada
1×/3×/6× (camada; EN = camada do modelo do EN, reconstrução; JP: não tem marca em letras latinas → vazio) e detalhe 12× da palavra.
  build/venv/bin/python folha_aluna_103_medio_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_en as M  # noqa: E402

L = C / "aluna_en"; X = L / "medio_103_01dez"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
cam = {"jp": np.zeros((128, 128), np.float32), "en": M.marca("HIGH", [30.24, 0.99, 52.28, 2.0, 123.0, 1.007, 839.0], k=8),
       "atual": np.load(L / "entrelinha/camada_marca_103_A.npy"), "nova": np.load(X / "camada_marca_103_MEDIO.npy")}
det = {"jp": (34, 44, 94, 82), "en": (0, 44, 128, 90), "atual": (14, 62, 114, 108), "nova": (34, 44, 94, 82)}
for k, m in cam.items():
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = 255; a[..., 3] = (m * 255).round().clip(0, 255); im = Image.fromarray(a, "RGBA")
    im.save(AUX / f"camada_{k}.png"); im.crop(det[k]).save(AUX / f"detalhe_{k}.png")
col = lambda lg_o, lg_m, k: {"o": lg_o, "m": lg_m, "c": AUX / f"camada_{k}.png", "d": AUX / f"detalhe_{k}.png"}
cols = [("JP", col(B / "jp/image_ornament__ORN103.gim.png", B / "jp/image_main__ORN103.gim.png", "jp")),
        ("EN", col(B / "en/image_ornament__ORN103.gim.png", B / "en/image_main__ORN103.gim.png", "en")),
        ("PT atual (ENSINO / MÉDIO)", col(C / "ORN103_ornament.png", C / "ORN103_main.png", "atual")),
        ("PT nova (MÉDIO)", col(X / "ORN103_ornament_MEDIO.png", X / "ORN103_main_MEDIO.png", "nova"))]
cx = (0, 22, 128, 112)                    # ENSINO (atual) começa em y 28
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("marca isolada 1×", "c", 1, cx), ("marca isolada 3×", "c", 3, cx), ("marca isolada 6×", "c", 6, cx),
       ("detalhe da palavra 12×", "d", 12, None)]
folha(cols, lin, "ORN103 — marca d'água: JP × EN × PT atual (ENSINO / MÉDIO) × PT nova (MÉDIO, padrão da marca C do ORN102)",
      IF / "folhas/ORN103_marca_MEDIO_01dez.png")
