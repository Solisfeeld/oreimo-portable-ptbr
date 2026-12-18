#!/usr/bin/env python3
"""Folha (02/12): ORN103 — iluminação central: JP × PT atual (marca clareada no centro) × leve × moderada × forte; ícone e pequeno
1×/3×/6× e fundo isolado sem textos 1×/3×/6× (JP: fundo do JP reconstruído). Mesmo fundo de visualização em todas as células.
  build/venv/bin/python folha_aluna_103_luz_central_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

L = C / "aluna_en"; AT = L / "orn103_centro_02dez"; X = L / "orn103_luz_central_02dez"; R1 = L / "fundo_jp_01dez"
cols = [("JP", {"o": B / "jp/image_ornament__ORN103.gim.png", "m": B / "jp/image_main__ORN103.gim.png", "f": R1 / "fundo_isolado_103_jp.png"}),
        ("PT atual", {"o": AT / "ORN103_ornament_centro.png", "m": AT / "ORN103_main_centro.png", "f": X / "fundo_isolado_atual.png"})]
for n, rot in (("leve", "leve (+12)"), ("moderada", "moderada (+24)"), ("forte", "forte (+36)")):
    cols.append((f"luz central {rot}", {"o": X / n / f"ORN103_ornament_luz_{n}.png", "m": X / n / f"ORN103_main_luz_{n}.png", "f": X / n / "fundo_isolado.png"}))
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("fundo isolado 1×", "f", 1, None), ("fundo isolado 3×", "f", 3, None), ("fundo isolado 6×", "f", 6, None)]
folha(cols, lin, "ORN103 — iluminação central — JP × PT atual × leve × moderada × forte", IF / "folhas/ORN103_luz_central_02dez.png")
