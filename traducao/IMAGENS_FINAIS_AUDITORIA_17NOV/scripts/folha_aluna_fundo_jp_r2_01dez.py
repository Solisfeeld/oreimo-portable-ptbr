#!/usr/bin/env python3
"""Folha (01/12): ORN102 e ORN103 — rodada 2 do fundo JP: JP × EN × PT anterior (fundo EN) × rodada 1 (fundo JP) × PT nova (rodada 2);
ícone e pequeno 1×/3×/6× e fundo isolado sem textos 1×/3×/6×.  build/venv/bin/python folha_aluna_fundo_jp_r2_01dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

L = C / "aluna_en"; R1 = L / "fundo_jp_01dez"; R2 = L / "fundo_jp_r2_01dez"
ANT = {102: (L / "linha_unica_C_peso_01dez/ORN102_ornament_C_peso.png", L / "linha_unica_C_peso_01dez/ORN102_main_C_peso.png", "FUNDAMENTAL", "FUNDAMENTAL"),
       103: (L / "medio_103_01dez/ORN103_ornament_MEDIO.png", L / "medio_103_01dez/ORN103_main_MEDIO.png", "MÉDIO", "ENSINO MÉDIO")}
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("fundo isolado 1×", "f", 1, None), ("fundo isolado 3×", "f", 3, None), ("fundo isolado 6×", "f", 6, None)]
for k in (102, 103):
    o, m, pa, pn = ANT[k]
    cols = [("JP", {"o": B / f"jp/image_ornament__ORN{k}.gim.png", "m": B / f"jp/image_main__ORN{k}.gim.png", "f": R1 / f"fundo_isolado_{k}_jp.png"}),
            ("EN", {"o": B / f"en/image_ornament__ORN{k}.gim.png", "m": B / f"en/image_main__ORN{k}.gim.png", "f": R1 / f"fundo_isolado_{k}_en.png"}),
            (f"PT anterior (fundo EN, {pa})", {"o": o, "m": m, "f": R1 / f"fundo_isolado_{k}_atual.png"}),
            (f"rodada 1 (fundo JP, {pa})", {"o": R1 / f"ORN{k}_ornament_fundo_jp.png", "m": R1 / f"ORN{k}_main_fundo_jp.png", "f": R1 / f"fundo_isolado_{k}_nova.png"}),
            (f"PT nova (fundo JP, {pn})", {"o": R2 / f"ORN{k}_ornament_fundo_jp_r2.png", "m": R2 / f"ORN{k}_main_fundo_jp_r2.png", "f": R2 / f"fundo_isolado_{k}_nova.png"})]
    folha(cols, lin, f"ORN{k} — fundo JP, rodada 2 — JP × EN × PT anterior × rodada 1 × PT nova", IF / f"folhas/ORN{k}_fundo_jp_r2_01dez.png")
