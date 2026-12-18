#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (podre_fumaca_P_02dez) × PT reconstruída (fundo refeito do zero a partir da arte limpa);
ícone 1×/3×/6×; fundo isolado; detalhes 12× e 24× (acima e em volta da caveira, mão, atrás das letras, miolos, R–E). Fundo da folha = (40, 40, 40).
  build/venv/bin/python folha_podre_fundo_reconstruido_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_fundo_reconstruido_02dez"; A = C / "podre_fumaca_P_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "f": V}), ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png", "f": V}),
        ("PT atual", {"o": A / "ORN149_ornament_fumaca_P.png", "f": A / "fundo_limpo.png"}),
        ("PT reconstruída", {"o": X / "ORN149_ornament_reconstruido.png", "f": X / "fundo_limpo.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("fundo isolado 3×", "f", 3, None),
       ("caveira 12×", "o", 12, (56, 34, 100, 72)), ("caveira 24×", "o", 24, (62, 38, 88, 64)),
       ("acima da caveira 12×", "o", 12, (52, 14, 100, 48)), ("acima da caveira 24×", "o", 24, (60, 22, 86, 42)),
       ("mão 12×", "o", 12, (76, 44, 106, 72)), ("mão 24×", "o", 24, (82, 48, 100, 66)),
       ("miolos P/O/D 12×", "o", 12, (50, 4, 98, 46)), ("R–E 12×", "o", 12, (88, 30, 124, 66)), ("R–E 24×", "o", 24, (96, 36, 116, 60))]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × PT reconstruída (vórtice geométrico pela arte limpa; brilho no círculo; letras atuais)",
      IF / "folhas/ORN149_PODRE_fundo_reconstruido_02dez.png")
