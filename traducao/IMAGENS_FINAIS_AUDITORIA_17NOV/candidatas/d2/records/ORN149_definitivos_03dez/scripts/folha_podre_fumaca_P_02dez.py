#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — EN × PT atual (refino) × anexo com a marcação azul (arte definitiva convertida para 128 na mesma posição
do ícone) × PT corrigida (brilho recolhido ao círculo + perna do P); ícone 1×/3×/6×, fumaça/brilho 12× e 24×, P 12× e 24×.
Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_fumaca_P_02dez.py"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_fumaca_P_02dez"; AN = X / "anexo11_em_128.png"
if not AN.exists():       # anexo 11 = arte definitiva 1:1 recortada em (12, 58); arte → ícone: escala 7,13, origem (25, 30); sobre branco → RGBA opaco
    r = np.array(Image.open(IF / "referencias_mike/ORN149_ref_fumaca_circulo_anexo11_02dez.webp").convert("RGB")).astype(np.float32)
    s, x0, y0, K = 7.13, 25.0 - 12, 30.0 - 58, 8
    Mi = np.float32([[s / K, 0, x0 + s / (2 * K) - 0.5], [0, s / K, y0 + s / (2 * K) - 0.5]])
    big = cv2.warpAffine(r, Mi, (128 * K, 128 * K), flags=cv2.INTER_AREA | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255))
    m = big.reshape(128, K, 128, K, 3).mean((1, 3)).round().astype(np.uint8)
    Image.fromarray(np.dstack([m, np.full((128, 128), 255, np.uint8)]), "RGBA").save(AN); AN.chmod(0o444)
cols = [("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png"}), ("PT atual (refino)", {"o": C / "podre_refino_vortice_02dez/ORN149_ornament_refino.png"}),
        ("anexo com a marcação azul", {"o": AN}), ("PT corrigida (brilho no círculo + P)", {"o": X / "ORN149_ornament_fumaca_P.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("fumaça/brilho 12×", "o", 12, (40, 6, 104, 70)), ("fumaça/brilho 24×", "o", 24, (54, 18, 86, 46)),
       ("P 12×", "o", 12, (40, 4, 76, 44)), ("P 24×", "o", 24, (46, 18, 64, 42))]
folha(cols, lin, "ORN149 PODRE — EN × PT atual × anexo (limite azul) × PT corrigida (brilho vermelho recolhido ao círculo; perna do P)",
      IF / "folhas/ORN149_PODRE_fumaca_P_02dez.png")
