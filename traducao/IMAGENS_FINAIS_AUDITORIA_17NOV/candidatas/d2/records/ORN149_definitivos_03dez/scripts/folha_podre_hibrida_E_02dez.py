#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — EN (ROTTEN) × híbrida atual (rabinho do R) × híbrida com o E ajustado (anexo 6); ícone 1×/3×/6×; E 12× e 24×;
junção R–E 12× e 24×. Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_hibrida_E_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

cols = [("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png"}),
        ("Híbrida atual (rabinho do R)", {"o": C / "podre_hibrida_rabinho_02dez/ORN149_ornament_hibrida_rabinho.png"}),
        ("Híbrida com o E ajustado", {"o": C / "podre_hibrida_E_02dez/ORN149_ornament_hibrida_E.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("E 12×", "o", 12, (96, 30, 128, 72)), ("junção R–E 12×", "o", 12, (88, 32, 118, 64)),
       ("E 24×", "o", 24, (100, 36, 127, 66)), ("junção R–E 24×", "o", 24, (98, 38, 114, 60))]
folha(cols, lin, "ORN149 PODRE — EN × híbrida atual × híbrida com o E ajustado (tamanho/posição do anexo; vórtice reconstruído; borda pelo ROTTEN)",
      IF / "folhas/ORN149_PODRE_hibrida_E_02dez.png")
