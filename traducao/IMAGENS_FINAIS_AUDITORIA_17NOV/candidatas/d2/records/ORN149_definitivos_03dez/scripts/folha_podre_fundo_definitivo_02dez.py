#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE sobre o FUNDO DEFINITIVO — JP × EN (ROTTEN) × PT anterior (híbrida com o E ajustado) × PT nova; ícone 1×/3×/6×;
camadas isoladas (fundo limpo, lettering, contorno + fumaça; o contorno do EN só é separável onde o fundo é escuro); detalhes 12× (P–O, D–R–E)
e 24× (perna do R, E). Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_fundo_definitivo_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_fundo_definitivo_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
VIS = X / "contorno_fumaca_visivel.png"                     # só a parte visível (sob o branco das letras não aparece)
if not VIS.exists():
    h = np.array(Image.open(X / "contorno_fumaca.png").convert("RGBA")).astype(float); l = np.array(Image.open(X / "lettering_isolado.png").convert("RGBA")).astype(float)
    h[..., 3] *= 1 - l[..., 3] / 255; Image.fromarray(h.round().astype(np.uint8), "RGBA").save(VIS); VIS.chmod(0o444)
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "f": V, "l": V, "h": V}),
        ("EN (ROTTEN)", {"o": B / "en/image_ornament__ORN149.gim.png", "f": V, "l": X / "EN_lettering.png", "h": X / "EN_contorno_fumaca.png"}),
        ("PT anterior (híbrida, E ajustado)", {"o": C / "podre_hibrida_E_02dez/ORN149_ornament_hibrida_E.png", "f": V, "l": X / "anterior_lettering.png", "h": V}),
        ("PT nova (fundo definitivo)", {"o": X / "ORN149_ornament_nova.png", "f": X / "fundo_limpo.png", "l": X / "lettering_isolado.png", "h": VIS})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("fundo limpo 3×", "f", 3, None), ("lettering isolado 4×", "l", 4, (40, 0, 128, 72)), ("contorno + fumaça 4×", "h", 4, (40, 0, 128, 72)),
       ("P–O 12×", "o", 12, (40, 0, 88, 46)), ("D–R–E 12×", "o", 12, (76, 16, 126, 70)),
       ("perna do R 24×", "o", 24, (94, 40, 110, 60)), ("E 24×", "o", 24, (100, 36, 126, 66))]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT anterior × PT nova (fundo definitivo do Mike; letras independentes; contorno e fumaça pelo ROTTEN)",
      IF / "folhas/ORN149_PODRE_fundo_definitivo_02dez.png")
