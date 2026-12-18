#!/usr/bin/env python3
"""Folha (01/12): ORN102 e ORN103 — clareamento da tipografia: JP × PT atual (cor pelo JP) × leve × moderada × forte; ícone e pequeno
1×/3×/6×, marca d'água isolada 1×/3×/6× (o quanto a marca escurece o fundo, ×3, na cor do fundo; JP: kanji fora da coluna de texto) e
detalhe 12× de "ALUNA" (JP: 中/高).  build/venv/bin/python folha_aluna_clareamento_01dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402

L = C / "aluna_en"; BASE = L / "fundo_jp_r2_cor_01dez"; X = L / "clareamento_01dez"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
val = json.load(open(M.SAI / "validacao_EN.json"))
MW = {102: np.load(L / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy"), 103: np.load(L / "fundo_jp_r2_01dez/camada_marca_103_ENSINO_MEDIO.npy")}
DET, DET_JP = (14, 34, 70, 64), (36, 4, 92, 34)
NIV = ("leve", "moderada", "forte")


def png_marca(esc, Cj, nome):
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = Cj.astype(np.uint8); a[..., 3] = (esc * 255 * 3).clip(0, 255).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(AUX / nome); return AUX / nome


for k in (102, 103):
    F, info = FJ.fundo_jp(k); Cj = info["C_jp"]
    jp = np.array(Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
    f = val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255; Fen = np.load(M.SAI / f"spray_EN{k}.npy")
    delta = F - np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)
    col = lambda o, m, c, dsrc, crop: {"o": o, "m": m, "c": c, "d": (lambda p: (Image.open(dsrc).crop(crop).save(p), p)[1])(AUX / f"det_{k}_{Path(dsrc).stem}.png")}
    cols = [("JP", col(B / f"jp/image_ornament__ORN{k}.gim.png", B / f"jp/image_main__ORN{k}.gim.png",
                       png_marca(np.clip(F - jp[..., 3] / 255, 0, 1) * (info["marca"] & ~info["txt"]), Cj, f"marca_{k}_jp.png"),
                       B / f"jp/image_ornament__ORN{k}.gim.png", DET_JP)),
            ("PT atual (cor pelo JP)", col(BASE / f"ORN{k}_ornament_fundo_jp_r2_cor.png", BASE / f"ORN{k}_main_fundo_jp_r2_cor.png",
                                           png_marca(MW[k] * delta, Cj, f"marca_{k}_atual.png"), BASE / f"ORN{k}_ornament_fundo_jp_r2_cor.png", DET))]
    for n in NIV:
        cols.append((f"clareamento {n}", col(X / n / f"ORN{k}_ornament_{n}.png", X / n / f"ORN{k}_main_{n}.png",
                                             png_marca(np.load(X / n / f"escurecimento_marca_{k}.npy"), Cj, f"marca_{k}_{n}.png"), X / n / f"ORN{k}_ornament_{n}.png", DET)))
    lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
           ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
           ("marca isolada 1× (escurec. ×3)", "c", 1, None), ("marca isolada 3×", "c", 3, None), ("marca isolada 6×", "c", 6, None),
           ("detalhe 12×", "d", 12, None)]
    folha(cols, lin, f"ORN{k} — clareamento da tipografia — JP × PT atual × leve × moderada × forte", IF / f"folhas/ORN{k}_clareamento_01dez.png")
