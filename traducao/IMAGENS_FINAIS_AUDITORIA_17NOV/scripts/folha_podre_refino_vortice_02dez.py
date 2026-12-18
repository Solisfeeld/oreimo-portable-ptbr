#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (P/O/cabelo) × último anexo do Mike (captura retocada, convertida para 128; cobre y 0–78)
× PT corrigida (refino: vórtice por trás e por dentro das letras); ícone 1×/3×/6×; camadas (fundo, letras brancas, borda + fumaça);
P, O, R, E, cabelo e R–E em 12× e 24×. Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_refino_vortice_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_refino_vortice_02dez"; A = C / "podre_P_O_cabelo_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
AN = X / "anexo10_em_128.png"
if not AN.exists():                                   # anexo 10 registrado no ícone (escala 3, origem (8, 7)); fora da captura: escuro
    r = np.array(Image.open(IF / "referencias_mike/ORN149_ref_P_topo_anexo10_02dez.png").convert("RGB")).astype(np.float32)
    a = np.full((384, 384, 3), 40, np.float32); sub = r[7:7 + 384, 8:8 + 384]; a[:sub.shape[0], :sub.shape[1]] = sub
    hh = sub.shape[0] // 3 * 3; m = a.reshape(128, 3, 128, 3, 3).mean((1, 3)); m[hh // 3:] = 40
    Image.fromarray(np.dstack([m.round().astype(np.uint8), np.full((128, 128), 255, np.uint8)]), "RGBA").save(AN); AN.chmod(0o444)
FD = C / "podre_fundo_definitivo_02dez"
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "f": V, "l": V, "h": V}),
        ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png", "f": V, "l": FD / "EN_lettering.png", "h": FD / "EN_contorno_fumaca.png"}),
        ("PT atual (P / O / cabelo)", {"o": A / "ORN149_ornament_PO.png", "f": A / "fundo_limpo.png", "l": A / "lettering_isolado.png", "h": A / "contorno_fumaca_visivel.png"}),
        ("último anexo do Mike", {"o": AN, "f": V, "l": V, "h": V}),
        ("PT corrigida (refino)", {"o": X / "ORN149_ornament_refino.png", "f": X / "fundo_limpo.png", "l": X / "lettering_isolado.png", "h": X / "contorno_fumaca_visivel.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("fundo 3×", "f", 3, None), ("letras brancas 3×", "l", 3, (36, 0, 128, 72)), ("borda + fumaça 3×", "h", 3, (36, 0, 128, 72)),
       ("P 12×", "o", 12, (44, 2, 76, 44)), ("P 24×", "o", 24, (50, 4, 72, 26)),
       ("O 12×", "o", 12, (60, 16, 90, 46)), ("O 24×", "o", 24, (64, 20, 84, 42)),
       ("R 12×", "o", 12, (86, 30, 112, 60)), ("R 24×", "o", 24, (92, 34, 110, 58)),
       ("E 12×", "o", 12, (98, 34, 126, 68)), ("E 24×", "o", 24, (102, 38, 124, 66)),
       ("R–E 12×", "o", 12, (94, 34, 116, 62)), ("R–E 24×", "o", 24, (100, 38, 112, 58)),
       ("cabelo 12×", "o", 12, (34, 18, 64, 52)), ("cabelo 24×", "o", 24, (44, 28, 60, 46))]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × último anexo × PT corrigida (vórtice por trás e por dentro das letras; borda e fumaça pelo ROTTEN)",
      IF / "folhas/ORN149_PODRE_refino_vortice_02dez.png")
