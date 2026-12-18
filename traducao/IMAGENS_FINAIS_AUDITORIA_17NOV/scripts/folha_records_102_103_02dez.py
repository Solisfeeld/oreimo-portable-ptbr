#!/usr/bin/env python3
"""Folha conjunta (02/12): Records ORN102 (JP × EN × PT final — clareamento leve) e ORN103 (JP × EN × PT moderada −25%): ícone 128×128,
pequeno 64×48 e cut-in com o "Pegou!" definitivo, em 1×/3×/6×; mesmo fundo de visualização.  build/venv/bin/python folha_records_102_103_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

L = C / "aluna_en"; X = L / "records_102_103_conferencia_02dez"
ref = lambda lg, k: {"o": B / f"{lg}/image_ornament__ORN{k}.gim.png", "m": B / f"{lg}/image_main__ORN{k}.gim.png", "c": B / f"{lg}/image_cutin__CUT_ORN{k}.gim.png"}
cols = [("ORN102 JP", ref("jp", 102)), ("ORN102 EN", ref("en", 102)),
        ("ORN102 PT final", {"o": L / "orn102_final_leve_02dez/ORN102_ornament_final_leve.png", "m": L / "orn102_final_leve_02dez/ORN102_main_final_leve.png", "c": X / "CUT_ORN102.png"}),
        ("ORN103 JP", ref("jp", 103)), ("ORN103 EN", ref("en", 103)),
        ("ORN103 PT moderada (−25%)", {"o": L / "orn103_distribuicao_02dez/moderada/ORN103_ornament_dist_moderada.png",
                                       "m": L / "orn103_distribuicao_02dez/moderada/ORN103_main_dist_moderada.png", "c": X / "CUT_ORN103.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("cut-in 1×", "c", 1, None), ("cut-in 3×", "c", 3, None), ("cut-in 6×", "c", 6, None)]
folha(cols, lin, "Records ORN102 e ORN103 — conferência final: JP × EN × PT (ícone, pequeno e cut-in com o 'Pegou!' definitivo)", IF / "folhas/RECORDS_ORN102_ORN103_conferencia_02dez.png")
