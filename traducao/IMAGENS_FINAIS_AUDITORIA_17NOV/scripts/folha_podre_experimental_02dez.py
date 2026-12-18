#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — variantes experimentais. JP × EN × A (atual, intacta) × B (tipografia orgânica) × C (fumaça)
× D (pontas do vórtice) × E (C + D). Ícone 1×/3×/6×; lettering, contorno + fumaça e fundo isolados; detalhes 12×/24× das regiões
modificadas; mapa dos px alterados em relação a A. fundo_A = fundo_C (mesmo cálculo: C não mexe no fundo).
  build/venv/bin/python folha_podre_experimental_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_experimental_02dez"; A = C / "podre_R_perna_02dez"; FD = C / "podre_fundo_definitivo_02dez"
LCd = C / "podre_letras_cabinhos_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
JP = B / "jp/image_ornament__ORN149.gim.png"; EN = B / "en/image_ornament__ORN149.gim.png"
var = lambda k: {"o": X / f"ORN149_ornament_{k}.png", "l": X / f"lettering_{k}.png", "h": X / f"contorno_fumaca_{k}.png",
                 "f": X / f"fundo_{k}.png", "m": X / f"px_alterados_{k}.png"}
cols = [("JP", {"o": JP, "l": V, "h": V, "f": V, "m": V}),
        ("EN (ROTTEN)", {"o": EN, "l": FD / "EN_lettering.png", "h": LCd / "plumas_en_origem.png", "f": V, "m": V}),
        ("A atual (intacta)", {"o": A / "ORN149_ornament_micro_PO_fumaca_perna.png", "l": A / "lettering_micro_PO_perna.png",
                               "h": A / "contorno_fumaca_micro_PO_perna.png", "f": X / "folha_aux/fundo_A.png", "m": V}),
        ("B tipografia D/E", var("B")), ("C fumaça", var("C")), ("D pontas do vórtice", var("D")), ("E = C + D", var("E"))]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("B: E e D 24×", "o", 24, (80, 22, 122, 60)),
       ("C: fumaça acima das letras 12×", "o", 12, (56, 0, 124, 30)),
       ("D: vórtice inf. dir. 12×", "o", 12, (88, 80, 128, 128)), ("D: vórtice sup. dir. 12×", "o", 12, (96, 0, 128, 40)),
       ("D: vórtice inf. esq. 12×", "o", 12, (36, 96, 84, 128)),
       ("lettering isolado 6×", "l", 6, (44, 0, 128, 68)), ("contorno + fumaça 6×", "h", 6, (44, 0, 128, 68)),
       ("fundo isolado 3×", "f", 3, None), ("px alterados × A 4×", "m", 4, None)]
folha(cols, lin, "ORN149 PODRE — experimental: JP × EN × A × B × C × D × E", IF / "folhas/ORN149_PODRE_experimental_02dez.png")
