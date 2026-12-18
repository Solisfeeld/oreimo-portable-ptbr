#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — 1ª versão × variante E × nova (letras da 1ª versão) × nova com a haste do P corrigida.
Ícone 1×/3×/6×; letras 12×; P e P–O 24×; lettering, contorno + fumaça e fundo isolados; mapas: diferenças de fundo e de contorno/fumaça
E → nova (azul/vermelho) e px alterados (laranja: nova × E; P corrigido × nova).
  build/venv/bin/python folha_podre_P_haste_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, IF  # noqa: E402

H = C / "podre_P_haste_02dez"; N = C / "podre_letras_v1_02dez"; X = C / "podre_experimental_02dez"
V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
cols = [("1ª versão do PODRE", {"o": C / "ORN149_ornament.png", "l": N / "lettering_primeira_versao.png", "h": V, "f": V, "a": V, "b": V, "m": V}),
        ("variante E", {"o": X / "ORN149_ornament_E.png", "l": N / "lettering_E.png", "h": H / "conf_contorno_fumaca_E.png", "f": H / "conf_fundo_E.png",
                        "a": V, "b": V, "m": V}),
        ("nova (letras da 1ª versão)", {"o": N / "ORN149_ornament_letras_v1.png", "l": N / "lettering_letras_v1.png",
                                        "h": H / "conf_contorno_fumaca_letras_v1.png", "f": H / "conf_fundo_letras_v1.png",
                                        "a": H / "folha_aux/dif_fundo_E_letras_v1.png", "b": H / "folha_aux/dif_contorno_fumaca_E_letras_v1.png",
                                        "m": N / "px_alterados_letras_v1.png"}),
        ("nova + haste do P corrigida", {"o": H / "ORN149_ornament_P_haste.png", "l": H / "lettering_P_haste.png", "h": H / "contorno_fumaca_P_haste.png",
                                         "f": V, "a": V, "b": V, "m": H / "px_alterados_P_haste.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("letras 12×", "o", 12, (44, 0, 128, 66)),
       ("P 24×", "o", 24, (46, 4, 76, 44)), ("P–O 24×", "o", 24, (54, 18, 82, 46)),
       ("lettering isolado 6×", "l", 6, (44, 0, 128, 68)), ("contorno + fumaça 6×", "h", 6, (44, 0, 128, 68)),
       ("fundo isolado 3×", "f", 3, None), ("dif. fundo E→nova 4× (só contraformas)", "a", 4, None),
       ("dif. contorno+fumaça E→nova 4×", "b", 4, None), ("px alterados 4× (nova×E; P×nova)", "m", 4, None)]
folha(cols, lin, "ORN149 PODRE — 1ª versão × E × nova × nova com a haste do P corrigida", IF / "folhas/ORN149_PODRE_P_haste_02dez.png")
