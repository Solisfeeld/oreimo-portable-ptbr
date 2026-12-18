#!/usr/bin/env python3
"""Folha (01/12): ORN102 e ORN103 — acabamento cromático da tipografia pelo JP: JP × PT rodada 2 × PT corrigida; ícone e pequeno 1×/3×/6×,
marca d'água isolada 1×/3×/6× (o quanto a marca escurece o fundo, ×3, na cor do fundo — JP: fundo reconstruído − JP fora do texto; PT: F − alfa na letra) e detalhe 12× da sombra
do texto. Tabela de cores = medidas.json da pasta fundo_jp_r2_cor_01dez.  build/venv/bin/python folha_aluna_r2_cor_01dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402

L = C / "aluna_en"; R2 = L / "fundo_jp_r2_01dez"; X = L / "fundo_jp_r2_cor_01dez"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
MW = {102: np.load(L / "linha_unica_C_peso_01dez/camada_marca_102_C_peso.npy"), 103: np.load(R2 / "camada_marca_103_ENSINO_MEDIO.npy")}
DET = {102: (14, 34, 70, 64), 103: (14, 34, 70, 64)}          # detalhe da sombra: "ALUNA" (linha 1, y ~40–58)
DET_JP = (36, 4, 92, 34)                  # 高/中 (topo da coluna de kanji)
for k in (102, 103):
    F, info = FJ.fundo_jp(k); Cj = info["C_jp"]
    jp = np.array(Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
    # marca JP isolada: quanto o kanji escurece o fundo reconstruído (fora do texto), na cor do fundo
    esc = np.clip(F - jp[..., 3] / 255, 0, 1) * (info["marca"] & ~info["txt"])
    a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = Cj.astype(np.uint8); a[..., 3] = (esc * 255 * 3).clip(0, 255).astype(np.uint8)
    Image.fromarray(a, "RGBA").save(AUX / f"marca_{k}_jp.png")
    import json
    import aluna_en as M
    val = json.load(open(M.SAI / "validacao_EN.json")); f = val[str(k)]["marca_EN"]["alfa_constante_letras"] / 255; Fen = np.load(M.SAI / f"spray_EN{k}.npy")
    letra = np.clip(F - (Fen - np.minimum(f, 0.5 * np.clip(Fen, 0, 1))), 0, F)          # regra da R2 (= da corrigida: a marca não muda)
    esc_pt = MW[k] * (F - letra)                                                          # quanto a marca PT escurece o fundo (mesma escala do JP)
    for nome in ("r2", "cor"):
        a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = Cj.astype(np.uint8); a[..., 3] = (esc_pt * 255 * 3).clip(0, 255).astype(np.uint8)
        Image.fromarray(a, "RGBA").save(AUX / f"marca_{k}_{nome}.png")
    Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").crop(DET_JP).save(AUX / f"det_{k}_jp.png")
    Image.open(R2 / f"ORN{k}_ornament_fundo_jp_r2.png").crop(DET[k]).save(AUX / f"det_{k}_r2.png")
    Image.open(X / f"ORN{k}_ornament_fundo_jp_r2_cor.png").crop(DET[k]).save(AUX / f"det_{k}_cor.png")
    cols = [("JP", {"o": B / f"jp/image_ornament__ORN{k}.gim.png", "m": B / f"jp/image_main__ORN{k}.gim.png", "c": AUX / f"marca_{k}_jp.png", "d": AUX / f"det_{k}_jp.png"}),
            ("PT rodada 2", {"o": R2 / f"ORN{k}_ornament_fundo_jp_r2.png", "m": R2 / f"ORN{k}_main_fundo_jp_r2.png", "c": AUX / f"marca_{k}_r2.png", "d": AUX / f"det_{k}_r2.png"}),
            ("PT corrigida (cor da tipografia pelo JP)", {"o": X / f"ORN{k}_ornament_fundo_jp_r2_cor.png", "m": X / f"ORN{k}_main_fundo_jp_r2_cor.png",
                                                          "c": AUX / f"marca_{k}_cor.png", "d": AUX / f"det_{k}_cor.png"})]
    lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
           ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
           ("marca isolada 1× (escurecimento ×3)", "c", 1, None), ("marca isolada 3×", "c", 3, None), ("marca isolada 6×", "c", 6, None),
           ("sombra do texto 12×", "d", 12, None)]
    folha(cols, lin, f"ORN{k} — acabamento cromático da tipografia pelo JP — JP × PT rodada 2 × PT corrigida", IF / f"folhas/ORN{k}_cor_tipografia_01dez.png")
