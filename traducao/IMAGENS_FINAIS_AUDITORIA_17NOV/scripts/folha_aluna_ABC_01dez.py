#!/usr/bin/env python3
"""Folha (01/12): ORN102 — JP × EN × A (aprovada, FUNDA / MENTAL) × B (FUNDAMENTAL, Saira wdth 74) × C (FUNDAMENTAL, Saira ExtraCondensed);
ícone 128×128 e pequeno 64×48 em 1×/3×/6×. Só leitura.  build/venv/bin/python folha_aluna_ABC_01dez.py"""
from folha_podre_aluna_01dez import folha, C, B, IF

L = C / "aluna_en"
ref = lambda lg: {"o": B / f"{lg}/image_ornament__ORN102.gim.png", "m": B / f"{lg}/image_main__ORN102.gim.png"}
cols = [("JP", ref("jp")), ("EN", ref("en")),
        ("A — aprovada (FUNDA / MENTAL)", {"o": C / "ORN102_ornament.png", "m": C / "ORN102_main.png"}),
        ("B — 1 linha, 17,1 px", {"o": L / "linha_unica_01dez/ORN102_ornament_B_linha_unica.png", "m": L / "linha_unica_01dez/ORN102_main_B_linha_unica.png"}),
        ("C — 1 linha condensada, 23,0 px", {"o": L / "linha_unica_C_01dez/ORN102_ornament_C_linha_unica.png", "m": L / "linha_unica_C_01dez/ORN102_main_C_linha_unica.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None)]
folha(cols, lin, "ORN102 ALUNA DO FUNDAMENTAL — marca d'água — JP × EN × A × B × C", IF / "folhas/ORN102_marca_A_B_C_01dez.png")
