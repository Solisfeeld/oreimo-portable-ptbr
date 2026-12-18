#!/usr/bin/env python3
"""Folha (02/12): ORN103 — JP × PT atual (final moderada) × PT corrigida (marca clareada no centro da luz); ícone e pequeno 1×/3×/6× e marca
d'água isolada 1×/3×/6× (o quanto a marca escurece o fundo, ×3, na cor do fundo; JP: kanji fora da coluna de texto). Mesmo fundo de
visualização (40/40/40) em todas as células.  build/venv/bin/python folha_aluna_103_centro_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402

L = C / "aluna_en"; AT = L / "orn103_final_moderada_02dez"; X = L / "orn103_centro_02dez"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
F, info = FJ.fundo_jp(103); Cj = info["C_jp"]; jp = np.array(Image.open(B / "jp/image_ornament__ORN103.gim.png").convert("RGBA")).astype(float)


def png_marca(esc, nome):
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = Cj.astype(np.uint8); a[..., 3] = (esc * 255 * 3).clip(0, 255).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(AUX / nome); return AUX / nome


cols = [("JP", {"o": B / "jp/image_ornament__ORN103.gim.png", "m": B / "jp/image_main__ORN103.gim.png",
                "c": png_marca(np.clip(F - jp[..., 3] / 255, 0, 1) * (info["marca"] & ~info["txt"]), "marca_jp.png")}),
        ("PT atual (final moderada)", {"o": AT / "ORN103_ornament_final_moderada.png", "m": AT / "ORN103_main_final_moderada.png",
                                       "c": png_marca(np.load(AT / "escurecimento_marca_103.npy"), "marca_atual.png")}),
        ("PT corrigida (marca clareada no centro)", {"o": X / "ORN103_ornament_centro.png", "m": X / "ORN103_main_centro.png",
                                                     "c": png_marca(np.load(X / "escurecimento_marca_103.npy"), "marca_corrigida.png")})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("marca isolada 1× (escurec. ×3)", "c", 1, None), ("marca isolada 3×", "c", 3, None), ("marca isolada 6×", "c", 6, None)]
folha(cols, lin, "ORN103 — marca d'água clareada no centro da luz — JP × PT atual × PT corrigida", IF / "folhas/ORN103_centro_02dez.png")
