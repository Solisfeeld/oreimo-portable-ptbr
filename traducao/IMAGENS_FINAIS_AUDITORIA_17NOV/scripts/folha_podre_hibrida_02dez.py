#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — PT refinada × candidata A (O na altura do anexo) × candidata B (A + branco encorpado em todas as letras) ×
HÍBRIDA (O da A; P, O, R encorpados; D e E da refinada); ícone 1×/3×/6× e detalhes do lettering 12× (P-O: x 46–92, y 2–46; D-R-E: x 78–126,
y 18–68). Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_hibrida_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, IF  # noqa: E402

X = C / "podre_o_peso_02dez"
cols = [("PT refinada", {"o": C / "podre_borda_en_02dez/ORN149_ornament_borda_en.png"}), ("Candidata A (O)", {"o": X / "A/ORN149_ornament_A.png"}),
        ("Candidata B (O + peso em tudo)", {"o": X / "B/ORN149_ornament_B.png"}),
        ("Híbrida (O; peso em P/O/R; D/E anteriores)", {"o": C / "podre_hibrida_02dez/ORN149_ornament_hibrida.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("detalhe P-O 12×", "o", 12, (46, 2, 92, 46)), ("detalhe D-R-E 12×", "o", 12, (78, 18, 126, 68))]
folha(cols, lin, "ORN149 PODRE — PT refinada × A × B × híbrida (O da A; branco encorpado só em P, O e R; D e E da refinada)",
      IF / "folhas/ORN149_PODRE_hibrida_02dez.png")
