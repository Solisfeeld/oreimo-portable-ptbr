#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — só o ícone 128×128: JP × EN × PT anterior (aprovado 18/11) × PT corrigida (branco das letras aumentado,
D = 0,75 px); 1×/3×/6× e tipografia 12× (x 50–128, y 0–72).  build/venv/bin/python folha_podre_contorno_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png"}), ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png"}),
        ("PT anterior (aprovado)", {"o": C / "ORN149_ornament.png"}), ("PT corrigida (branco +0,75 px)", {"o": C / "podre_contorno_02dez/ORN149_ornament_contorno.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("tipografia 12×", "o", 12, (50, 0, 128, 72))]
folha(cols, lin, "ORN149 PODRE — contorno vermelho: JP × EN × PT anterior × PT corrigida (só o ícone 128×128)", IF / "folhas/ORN149_PODRE_contorno_02dez.png")
