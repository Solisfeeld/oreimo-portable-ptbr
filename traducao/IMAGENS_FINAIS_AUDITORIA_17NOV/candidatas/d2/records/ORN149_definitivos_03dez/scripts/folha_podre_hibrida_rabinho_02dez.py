#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — EN (ROTTEN) × PT refinada × híbrida × híbrida corrigida (rabinho do R recuperado); ícone 1×/3×/6×, R 12×
(x 86–112, y 30–60) e R 24× (x 98–110, y 36–50, ponta da barriga). Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_hibrida_rabinho_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

cols = [("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png"}), ("PT refinada", {"o": C / "podre_borda_en_02dez/ORN149_ornament_borda_en.png"}),
        ("Híbrida atual", {"o": C / "podre_hibrida_02dez/ORN149_ornament_hibrida.png"}),
        ("Híbrida corrigida (rabinho do R)", {"o": C / "podre_hibrida_rabinho_02dez/ORN149_ornament_hibrida_rabinho.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("R 12×", "o", 12, (86, 30, 112, 60)), ("R 24× (ponta)", "o", 24, (98, 36, 110, 50))]
folha(cols, lin, "ORN149 PODRE — EN × PT refinada × híbrida × híbrida corrigida (rabinho do R recuperado da refinada)",
      IF / "folhas/ORN149_PODRE_hibrida_rabinho_02dez.png")
