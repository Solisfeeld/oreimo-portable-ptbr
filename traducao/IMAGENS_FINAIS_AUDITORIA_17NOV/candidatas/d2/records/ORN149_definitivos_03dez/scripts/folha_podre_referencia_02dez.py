#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE a partir das letras da REFERÊNCIA do Mike — JP × EN × PT 18/11 × referência (captura convertida para 128; só a área
capturada, x 52–127, y 0–65; o resto fica escuro) × propostas 1 (fiel), 2 (fiel + acabamento), 3 (fiel + encaixe do E); ícone 1×/3×/6× e lettering
isolado 12× (x 48–128, y 0–70; referência = a própria captura na área das letras).  build/venv/bin/python folha_podre_referencia_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_referencia_02dez"; AUX0 = C / "podre_reconstrucao_02dez/folha_aux"
ref = np.array(Image.open(X / "referencia_captura_em_128.png").convert("RGB")); a = np.dstack([ref, np.full(ref.shape[:2], 255, np.uint8)])
Image.fromarray(a, "RGBA").save(X / "referencia_rgba_folha.png")
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "l": AUX0 / "vazio.png"}),
        ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png", "l": AUX0 / "en.png"}),
        ("PT aprovada 18/11", {"o": C / "ORN149_ornament.png", "l": AUX0 / "anterior.png"}),
        ("Referência do Mike (captura)", {"o": X / "referencia_rgba_folha.png", "l": X / "referencia_rgba_folha.png"})]
for k, rot in (("1", "1 — fiel"), ("2", "2 — fiel + acabamento"), ("3", "3 — fiel + E encaixado")):
    cols.append((rot, {"o": X / k / f"ORN149_ornament_ref_{k}.png", "l": X / k / f"lettering_isolado_{k}.png"}))
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("lettering isolado 12×", "l", 12, (48, 0, 128, 70))]
folha(cols, lin, "ORN149 PODRE — propostas a partir das letras da referência do Mike — JP × EN × PT 18/11 × referência × 1 × 2 × 3",
      IF / "folhas/ORN149_PODRE_referencia_Mike_02dez.png")
