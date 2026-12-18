#!/usr/bin/env python3
"""Folha (01/12): ORN102 e ORN103 — fundo no acabamento do JP: JP × EN × PT atual × PT nova (ícone e pequeno 1×/3×/6×, fundo isolado sem
textos 1×/3×/6×). Fundo isolado: JP = alfa do fundo JP reconstruído (sem kanji/texto) na cor do JP; EN e PT atual = fundo do EN (o mesmo);
PT nova = fundo JP na cor do ícone PT.  build/venv/bin/python folha_aluna_fundo_jp_01dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

L = C / "aluna_en"; X = L / "fundo_jp_01dez"
ATUAL = {102: (L / "linha_unica_C_peso_01dez/ORN102_ornament_C_peso.png", L / "linha_unica_C_peso_01dez/ORN102_main_C_peso.png", "FUNDAMENTAL"),
         103: (L / "medio_103_01dez/ORN103_ornament_MEDIO.png", L / "medio_103_01dez/ORN103_main_MEDIO.png", "MÉDIO")}
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("fundo isolado 1×", "f", 1, None), ("fundo isolado 3×", "f", 3, None), ("fundo isolado 6×", "f", 6, None)]
for k in (102, 103):
    o_at, m_at, pal = ATUAL[k]
    cols = [("JP", {"o": B / f"jp/image_ornament__ORN{k}.gim.png", "m": B / f"jp/image_main__ORN{k}.gim.png", "f": X / f"fundo_isolado_{k}_jp.png"}),
            ("EN", {"o": B / f"en/image_ornament__ORN{k}.gim.png", "m": B / f"en/image_main__ORN{k}.gim.png", "f": X / f"fundo_isolado_{k}_en.png"}),
            (f"PT atual (fundo EN, {pal})", {"o": o_at, "m": m_at, "f": X / f"fundo_isolado_{k}_atual.png"}),
            (f"PT nova (fundo JP, {pal})", {"o": X / f"ORN{k}_ornament_fundo_jp.png", "m": X / f"ORN{k}_main_fundo_jp.png", "f": X / f"fundo_isolado_{k}_nova.png"})]
    folha(cols, lin, f"ORN{k} — fundo no acabamento do JP — JP × EN × PT atual × PT nova", IF / f"folhas/ORN{k}_fundo_jp_01dez.png")
