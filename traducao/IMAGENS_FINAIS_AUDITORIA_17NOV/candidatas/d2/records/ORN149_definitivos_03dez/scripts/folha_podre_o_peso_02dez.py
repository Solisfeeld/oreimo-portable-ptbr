#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN (ROTTEN) × PT refinada × candidata A (O na altura do anexo 5) × candidata B (A + branco encorpado);
ícone 1×/3×/6× e detalhes do lettering 12× (P-O: x 46–90, y 2–46; D-R-E: x 78–126, y 18–68). Fundo da folha = (40, 40, 40).
  build/venv/bin/python folha_podre_o_peso_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_o_peso_02dez"
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png"}), ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png"}),
        ("PT refinada", {"o": C / "podre_borda_en_02dez/ORN149_ornament_borda_en.png"}),
        ("Candidata A (O)", {"o": X / "A/ORN149_ornament_A.png"}), ("Candidata B (O + peso)", {"o": X / "B/ORN149_ornament_B.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("detalhe P-O 12×", "o", 12, (46, 2, 90, 46)), ("detalhe D-R-E 12×", "o", 12, (78, 18, 126, 68))]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT refinada × candidata A (O na altura do anexo) × candidata B (A + branco mais encorpado)",
      IF / "folhas/ORN149_PODRE_O_peso_02dez.png")
