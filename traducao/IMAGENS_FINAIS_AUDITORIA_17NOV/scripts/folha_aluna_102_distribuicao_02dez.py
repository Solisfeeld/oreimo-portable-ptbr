#!/usr/bin/env python3
"""Folha (02/12): ORN102 — distribuição tonal do fundo central (calibrada para o 102): JP × PT atual × leve × moderada × forte; ícone, pequeno e fundo isolado 1×/3×/6×,
marca isolada 3×/6× (escurecimento ×3; idêntico nas PT), detalhe 8× da região central (x 24–104, y 30–98) e mapa tonal 3× (fraco < 51,4 azul,
médio 51,4–62,8 âmbar, intenso > 62,8 vermelho, sobre #282828 — mesmas opacidades das faixas do 103). Mesmo fundo de visualização em todas as células.
  build/venv/bin/python folha_aluna_102_distribuicao_02dez.py"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402

L = C / "aluna_en"; AT = L / "orn102_final_leve_02dez"; X = L / "orn102_distribuicao_02dez"; R1 = L / "fundo_jp_01dez"
F, info = FJ.fundo_jp(102); jp = np.array(Image.open(B / "jp/image_ornament__ORN102.gim.png").convert("RGBA")).astype(float)
a = np.zeros((128, 128, 4), np.uint8); a[..., :3] = info["C_jp"].astype(np.uint8)
a[..., 3] = (np.clip(F - jp[..., 3] / 255, 0, 1) * (info["marca"] & ~info["txt"]) * 255 * 3).clip(0, 255).astype(np.uint8)
Image.fromarray(a, "RGBA").save(X / "marca_isolada_jp.png")
cols = [("JP", {"o": B / "jp/image_ornament__ORN102.gim.png", "m": B / "jp/image_main__ORN102.gim.png", "f": R1 / "fundo_isolado_102_jp.png",
                "c": X / "marca_isolada_jp.png", "t": X / "mapa_tonal_jp.png"}),
        ("PT atual (final leve)", {"o": AT / "ORN102_ornament_final_leve.png", "m": AT / "ORN102_main_final_leve.png", "f": X / "fundo_isolado_atual.png",
                      "c": X / "marca_isolada.png", "t": X / "mapa_tonal_atual.png"})]
for n, rot in (("leve", "leve (−6%)"), ("moderada", "moderada (−10%)"), ("forte", "forte (−15%)")):
    cols.append((f"fundo central {rot}", {"o": X / n / f"ORN102_ornament_dist_{n}.png", "m": X / n / f"ORN102_main_dist_{n}.png",
                                          "f": X / n / "fundo_isolado.png", "c": X / "marca_isolada.png", "t": X / n / "mapa_tonal.png"}))
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("detalhe central 8×", "o", 8, (24, 30, 104, 98)),
       ("pequeno 1×", "m", 1, None), ("pequeno 3×", "m", 3, None), ("pequeno 6×", "m", 6, None),
       ("fundo isolado 1×", "f", 1, None), ("fundo isolado 3×", "f", 3, None), ("fundo isolado 6×", "f", 6, None),
       ("marca isolada 3× (escurec. ×3)", "c", 3, None), ("marca isolada 6×", "c", 6, None),
       ("mapa tonal 3×", "t", 3, None)]
folha(cols, lin, "ORN102 — distribuição tonal do fundo central — JP × PT atual × leve × moderada × forte", IF / "folhas/ORN102_distribuicao_02dez.png")
