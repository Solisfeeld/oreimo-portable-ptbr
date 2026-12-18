#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — três propostas: JP × EN (ROTTEN) × PT aprovada 18/11 × A × B × C; ícone 1×/3×/6× e lettering isolado 12×
(x 48–128, y 0–70; A/B/C = camada exata branco + auréola; EN e 18/11 = estimado contra o fundo limpo; JP sem lettering latino).
  build/venv/bin/python folha_podre_composicao_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_composicao_02dez"; AUX0 = C / "podre_reconstrucao_02dez/folha_aux"
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "l": AUX0 / "vazio.png"}),
        ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png", "l": AUX0 / "en.png"}),
        ("PT aprovada 18/11", {"o": C / "ORN149_ornament.png", "l": AUX0 / "anterior.png"})]
for k, rot in (("A", "A — arco do ROTTEN"), ("B", "B — estável (18/11)"), ("C", "C — trêmula")):
    cols.append((rot, {"o": X / k / f"ORN149_ornament_proposta_{k}.png", "l": X / k / f"lettering_isolado_{k}.png"}))
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("lettering isolado 12×", "l", 12, (48, 0, 128, 70))]
folha(cols, lin, "ORN149 PODRE — três propostas de lettering (peças do ROTTEN) — JP × EN × PT 18/11 × A × B × C", IF / "folhas/ORN149_PODRE_propostas_02dez.png")
