#!/usr/bin/env python3
"""Folha (02/12): ORN102 — JP × PT atual (cor pelo JP) × clareamento leve × PT nova final; ícone, pequeno, marca d'água isolada (o quanto
a marca escurece o fundo, ×3, na cor do fundo; JP: kanji fora da coluna de texto) e fundo isolado sem textos, em 1×/3×/6×.
Fundo isolado: JP = fundo do JP reconstruído; PT atual, leve e nova = o mesmo fundo (idêntico nas três).
  build/venv/bin/python folha_aluna_102_final_leve_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402

L = C / "aluna_en"; BASE = L / "fundo_jp_r2_cor_01dez"; LEVE = L / "clareamento_01dez/leve"; X = L / "orn102_final_leve_02dez"; R1 = L / "fundo_jp_01dez"
AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True); k = 102
val = json.load(open(M.SAI / "validacao_EN.json")); F, info = FJ.fundo_jp(k); Cj = info["C_jp"]
mw = np.load(L / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy"); f = val["102"]["marca_EN"]["alfa_constante_letras"] / 255
Fen = np.load(M.SAI / "spray_EN102.npy"); delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)
jp = np.array(Image.open(B / "jp/image_ornament__ORN102.gim.png").convert("RGBA")).astype(float)


def png_marca(esc, nome):
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = Cj.astype(np.uint8); a[..., 3] = (esc * 255 * 3).clip(0, 255).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(AUX / nome); return AUX / nome


cols = [("JP", {"o": B / "jp/image_ornament__ORN102.gim.png", "m": B / "jp/image_main__ORN102.gim.png",
                "c": png_marca(np.clip(F - jp[..., 3] / 255, 0, 1) * (info["marca"] & ~info["txt"]), "marca_jp.png"), "f": R1 / "fundo_isolado_102_jp.png"}),
        ("PT atual (cor pelo JP)", {"o": BASE / "ORN102_ornament_fundo_jp_r2_cor.png", "m": BASE / "ORN102_main_fundo_jp_r2_cor.png",
                                    "c": png_marca(mw * delta, "marca_atual.png"), "f": R1 / "fundo_isolado_102_nova.png"}),
        ("clareamento leve (referência)", {"o": LEVE / "ORN102_ornament_leve.png", "m": LEVE / "ORN102_main_leve.png",
                                           "c": png_marca(np.load(LEVE / "escurecimento_marca_102.npy"), "marca_leve.png"), "f": R1 / "fundo_isolado_102_nova.png"}),
        ("PT nova final", {"o": X / "ORN102_ornament_final_leve.png", "m": X / "ORN102_main_final_leve.png",
                           "c": png_marca(np.load(X / "escurecimento_marca_102.npy"), "marca_final.png"), "f": R1 / "fundo_isolado_102_nova.png"})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("marca isolada 1× (escurec. ×3)", "c", 1, None), ("marca isolada 3×", "c", 3, None), ("marca isolada 6×", "c", 6, None),
       ("fundo isolado 1×", "f", 1, None), ("fundo isolado 3×", "f", 3, None), ("fundo isolado 6×", "f", 6, None)]
folha(cols, lin, "ORN102 — JP × PT atual × clareamento leve × PT nova final", IF / "folhas/ORN102_final_leve_02dez.png")
