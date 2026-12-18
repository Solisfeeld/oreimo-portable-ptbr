#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (fundo definitivo) × anexo do Mike (Paint, convertido para 128) × PT corrigida (P / O / cabelo);
ícone 1×/3×/6×; P, O e cabelo em 12× e 24×. Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_P_O_cabelo_02dez.py"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_P_O_cabelo_02dez"; AN = X / "anexo_em_128.png"
if not AN.exists():                                       # anexo registrado no ícone (escala 3, origem (10, 2)), média de área 3×3
    r = np.array(Image.open(IF / "referencias_mike/ORN149_ref_P_O_cabelo_anexo9_02dez.png").convert("RGB")).astype(np.float32)
    a = r[2:2 + 384, 10:10 + 384]; a = np.pad(a, ((0, 384 - a.shape[0]), (0, 384 - a.shape[1]), (0, 0)), constant_values=40)
    m = a.reshape(128, 3, 128, 3, 3).mean((1, 3)).round().astype(np.uint8)
    Image.fromarray(np.dstack([m, np.full((128, 128), 255, np.uint8)]), "RGBA").save(AN); AN.chmod(0o444)
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png"}), ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png"}),
        ("PT atual (fundo definitivo)", {"o": C / "podre_fundo_definitivo_02dez/ORN149_ornament_nova.png"}),
        ("anexo do Mike (Paint)", {"o": AN}), ("PT corrigida (P / O / cabelo)", {"o": X / "ORN149_ornament_PO.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("P 12×", "o", 12, (44, 2, 76, 44)), ("P (perna) 24×", "o", 24, (48, 24, 62, 44)),
       ("O 12×", "o", 12, (60, 14, 90, 46)), ("O 24×", "o", 24, (64, 18, 84, 44)),
       ("cabelo 12×", "o", 12, (34, 18, 64, 52)), ("cabelo 24×", "o", 24, (44, 28, 60, 46))]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × anexo do Mike × PT corrigida (perna do P, O mais baixo, cabelo do JP/EN)",
      IF / "folhas/ORN149_PODRE_P_O_cabelo_02dez.png")
