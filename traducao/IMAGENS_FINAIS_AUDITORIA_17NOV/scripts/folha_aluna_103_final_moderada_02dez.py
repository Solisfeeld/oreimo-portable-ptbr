#!/usr/bin/env python3
"""Folha (02/12): ORN103 — JP × PT atual (cor pelo JP) × clareamento moderado × PT nova final; ícone, pequeno, marca d'água isolada (o quanto
a marca escurece o fundo, ×3, na cor do fundo; JP: kanji fora da coluna de texto) e fundo isolado sem textos, em 1×/3×/6×.
Fundo isolado: JP = fundo do JP reconstruído; PT atual, moderado e nova = o mesmo fundo (idêntico nas três).
  build/venv/bin/python folha_aluna_103_final_moderada_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402

L = C / "aluna_en"; BASE = L / "fundo_jp_r2_cor_01dez"; REF = L / "clareamento_01dez/moderada"; X = L / "orn103_final_moderada_02dez"; R1 = L / "fundo_jp_01dez"
AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True); k = 103
val = json.load(open(M.SAI / "validacao_EN.json")); F, info = FJ.fundo_jp(k); Cj = info["C_jp"]
mw = np.load(L / "fundo_jp_r2_01dez/camada_marca_103_ENSINO_MEDIO.npy"); f = val["103"]["marca_EN"]["alfa_constante_letras"] / 255
Fen = np.load(M.SAI / "spray_EN103.npy"); delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)
jp = np.array(Image.open(B / "jp/image_ornament__ORN103.gim.png").convert("RGBA")).astype(float)


def png_marca(esc, nome):
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = Cj.astype(np.uint8); a[..., 3] = (esc * 255 * 3).clip(0, 255).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(AUX / nome); return AUX / nome


cols = [("JP", {"o": B / "jp/image_ornament__ORN103.gim.png", "m": B / "jp/image_main__ORN103.gim.png",
                "c": png_marca(np.clip(F - jp[..., 3] / 255, 0, 1) * (info["marca"] & ~info["txt"]), "marca_jp.png"), "f": R1 / "fundo_isolado_103_jp.png"}),
        ("PT atual (cor pelo JP)", {"o": BASE / "ORN103_ornament_fundo_jp_r2_cor.png", "m": BASE / "ORN103_main_fundo_jp_r2_cor.png",
                                    "c": png_marca(mw * delta, "marca_atual.png"), "f": R1 / "fundo_isolado_103_nova.png"}),
        ("clareamento moderado (referência)", {"o": REF / "ORN103_ornament_moderada.png", "m": REF / "ORN103_main_moderada.png",
                                           "c": png_marca(np.load(REF / "escurecimento_marca_103.npy"), "marca_moderada.png"), "f": R1 / "fundo_isolado_103_nova.png"}),
        ("PT nova final", {"o": X / "ORN103_ornament_final_moderada.png", "m": X / "ORN103_main_final_moderada.png",
                           "c": png_marca(np.load(X / "escurecimento_marca_103.npy"), "marca_final.png"), "f": R1 / "fundo_isolado_103_nova.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("marca isolada 1× (escurec. ×3)", "c", 1, None), ("marca isolada 3×", "c", 3, None), ("marca isolada 6×", "c", 6, None),
       ("fundo isolado 1×", "f", 1, None), ("fundo isolado 3×", "f", 3, None), ("fundo isolado 6×", "f", 6, None)]
folha(cols, lin, "ORN103 — JP × PT atual × clareamento moderado × PT nova final", IF / "folhas/ORN103_final_moderada_02dez.png")
