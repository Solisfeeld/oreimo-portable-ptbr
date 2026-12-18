#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN (ROTTEN) × primeira versão do PODRE × PT atual (E) × nova candidata (letras da 1ª versão).
Ícone 1×/3×/6×; lettering isolado; contorno + fumaça; detalhes 12×/24× (P sem o escorrido, O–D, R com a perna curta, E); px alterados × E.
  build/venv/bin/python folha_podre_letras_v1_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

N = C / "podre_letras_v1_02dez"; X = C / "podre_experimental_02dez"; FD = C / "podre_fundo_definitivo_02dez"
LCd = C / "podre_letras_cabinhos_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
JP = B / "jp/image_ornament__ORN149.gim.png"; EN = B / "en/image_ornament__ORN149.gim.png"
cols = [("JP", {"o": JP, "l": V, "h": V, "m": V}),
        ("EN (ROTTEN)", {"o": EN, "l": FD / "EN_lettering.png", "h": LCd / "plumas_en_origem.png", "m": V}),
        ("1ª versão do PODRE", {"o": C / "ORN149_ornament.png", "l": N / "lettering_primeira_versao.png", "h": V, "m": V}),
        ("PT atual (E)", {"o": X / "ORN149_ornament_E.png", "l": N / "lettering_E.png", "h": X / "contorno_fumaca_E.png", "m": V}),
        ("nova: letras da 1ª versão", {"o": N / "ORN149_ornament_letras_v1.png", "l": N / "lettering_letras_v1.png",
                                        "h": N / "contorno_fumaca_letras_v1.png", "m": N / "px_alterados_letras_v1.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("letras 12×", "o", 12, (44, 0, 128, 66)),
       ("P (escorrido) 24×", "o", 24, (48, 4, 76, 44)), ("O–D 24×", "o", 24, (62, 20, 96, 46)),
       ("R (perna curta) 24×", "o", 24, (86, 32, 108, 62)), ("E 24×", "o", 24, (100, 36, 124, 64)),
       ("lettering isolado 6×", "l", 6, (44, 0, 128, 68)), ("contorno + fumaça 6×", "h", 6, (44, 0, 128, 68)),
       ("px alterados × E 4×", "m", 4, None)]
folha(cols, lin, "ORN149 PODRE — JP × EN × 1ª versão × PT atual (E) × nova (letras da 1ª versão)", IF / "folhas/ORN149_PODRE_letras_v1_02dez.png")
