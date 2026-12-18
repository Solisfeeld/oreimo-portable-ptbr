#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE reconstruído — só o ícone 128×128: JP × EN × PT anterior (aprovado 18/11) × PT reconstruída; ícone 1×/3×/6×,
lettering isolado 3×/6× (PT reconstruída: camada exata branco + auréola; EN e PT anterior: estimado — cobertura branca + auréola = (α − α_fundo)/(1 − α_fundo)
contra o fundo limpo; JP: sem lettering latino) e letras 12× (x 50–128, y 0–72).  build/venv/bin/python folha_podre_reconstrucao_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_reconstrucao_02dez"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
fundo = np.array(Image.open(X / "fundo_limpo.png").convert("RGBA")).astype(float); b = fundo[..., 3] / 255


def isolado_estimado(p, nome):
    a = np.array(Image.open(p).convert("RGBA")).astype(float); A = a[..., 3] / 255; cw = np.clip(np.minimum(a[..., 1], a[..., 2]) / 255 * A, 0, 1)
    reg = np.zeros((128, 128), bool); reg[0:72, 50:128] = True; reg[42:66, 58:88] = False; cw *= reg
    h = np.clip((A - b) / np.maximum(1 - b, 1e-3), 0, 1) * reg * (b < 0.9)
    o = np.zeros((128, 128, 4)); o[..., :3] = 255 * cw[..., None] + np.array([244, 0, 0]) * (h * (1 - cw))[..., None]; o[..., 3] = 255 * (cw + h * (1 - cw))
    o[..., :3] = np.where(o[..., 3:] > 0, o[..., :3] * 255 / np.maximum(o[..., 3:], 1e-6), 255)
    Image.fromarray(o.round().clip(0, 255).astype(np.uint8), "RGBA").save(AUX / nome); return AUX / nome


vazio = AUX / "vazio.png"; Image.fromarray(np.zeros((128, 128, 4), np.uint8), "RGBA").save(vazio)
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "l": vazio}),
        ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png", "l": isolado_estimado(B / "en/image_ornament__ORN149.gim.png", "en.png")}),
        ("PT anterior (aprovado 18/11)", {"o": C / "ORN149_ornament.png", "l": isolado_estimado(C / "ORN149_ornament.png", "anterior.png")}),
        ("PT reconstruída", {"o": X / "ORN149_ornament_reconstruido.png", "l": X / "lettering_isolado.png"})]
cx = (50, 0, 128, 72)
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("lettering isolado 3×", "l", 3, cx), ("lettering isolado 6×", "l", 6, cx), ("letras 12×", "o", 12, cx)]
folha(cols, lin, "ORN149 PODRE — lettering reconstruído do zero (arte limpa do Mike; O e E do ROTTEN; P, D, R da referência) — só o ícone",
      IF / "folhas/ORN149_PODRE_reconstruido_02dez.png")
