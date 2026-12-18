#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN (ROTTEN) × primeira proposta (PT aprovada 18/11, base escolhida) × PT refinada (sem escorrido; borda
vermelha pelo ROTTEN); ícone 1×/3×/6× e detalhes do lettering 12× (P: x 44–86, y 0–46; D-R-E: x 76–126, y 16–70). Fundo da folha = (40, 40, 40).
  build/venv/bin/python folha_podre_borda_en_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_borda_en_02dez"
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png"}), ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png"}),
        ("1ª proposta (PT 18/11)", {"o": C / "ORN149_ornament.png"}), ("PT refinada", {"o": X / "ORN149_ornament_borda_en.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("detalhe P 12×", "o", 12, (44, 0, 86, 46)), ("detalhe D-R-E 12×", "o", 12, (76, 16, 126, 70))]
folha(cols, lin, "ORN149 PODRE — JP × EN × 1ª proposta (PT 18/11) × PT refinada (sem escorrido; borda vermelha pelo ROTTEN)",
      IF / "folhas/ORN149_PODRE_borda_EN_02dez.png")
