#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (acabamento) × PT corrigida (vórtice e fumaça pelo ROTTEN); ícone 1×/3×/6×; vórtice
isolado; lettering isolado; contorno + fumaça isolados; fumaça do EN (R, T, N) × fumaça aplicada (P, D, E) lado a lado; detalhes 12×/24×.
Fundo da folha = (40, 40, 40).  build/venv/bin/python folha_podre_vortice_en_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_vortice_en_02dez"; A = C / "podre_vortice_acabamento_02dez"; FD = C / "podre_fundo_definitivo_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
def recorte(src, box, nome, tam=(26, 22)):
    p = AUX / nome
    if not p.exists():
        a = Image.open(src).convert("RGBA").crop(box); out = Image.new("RGBA", tam, (0, 0, 0, 0)); out.paste(a, (0, 0)); out.save(p); p.chmod(0o444)
    return p
EN = B / "en/image_ornament__ORN149.gim.png"; ATU = A / "ORN149_ornament_acabamento.png"; NOVA = X / "ORN149_ornament_en.png"
# fumaça: R (EN) × P; T (EN) × D; N (EN) × E   — recortes do topo de cada letra (mesmo tamanho)
f1 = {"EN": recorte(EN, (50, 0, 76, 22), "fum_EN_R.png"), "ATU": recorte(ATU, (48, 0, 74, 22), "fum_ATU_P.png"), "NOVA": recorte(NOVA, (48, 0, 74, 22), "fum_NOVA_P.png")}
f2 = {"EN": recorte(EN, (80, 2, 106, 24), "fum_EN_T.png"), "ATU": recorte(ATU, (76, 8, 102, 30), "fum_ATU_D.png"), "NOVA": recorte(NOVA, (76, 8, 102, 30), "fum_NOVA_D.png")}
f3 = {"EN": recorte(EN, (102, 26, 128, 48), "fum_EN_N.png"), "ATU": recorte(ATU, (100, 28, 126, 50), "fum_ATU_E.png"), "NOVA": recorte(NOVA, (100, 28, 126, 50), "fum_NOVA_E.png")}
VP = AUX / "vazio_26x22.png"
if not VP.exists():
    Image.new("RGBA", (26, 22), (0, 0, 0, 0)).save(VP); VP.chmod(0o444)
cols = [("JP", {"o": B / "jp/image_ornament__ORN149.gim.png", "v": V, "l": V, "h": V, "f1": VP, "f2": VP, "f3": VP}),
        ("EN (ROTTEN)", {"o": EN, "v": V, "l": FD / "EN_lettering.png", "h": X / "fumaca_en_origem.png", "f1": f1["EN"], "f2": f2["EN"], "f3": f3["EN"]}),
        ("PT atual", {"o": ATU, "v": A / "fundo_limpo.png", "l": A / "lettering_isolado.png", "h": A / "contorno_fumaca_visivel.png", "f1": f1["ATU"], "f2": f2["ATU"], "f3": f3["ATU"]}),
        ("PT corrigida", {"o": NOVA, "v": X / "vortice_isolado.png", "l": X / "lettering_isolado.png", "h": X / "contorno_fumaca_visivel.png", "f1": f1["NOVA"], "f2": f2["NOVA"], "f3": f3["NOVA"]})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("vórtice isolado 3×", "v", 3, None), ("lettering isolado 4×", "l", 4, (40, 0, 128, 72)), ("contorno + fumaça 4×", "h", 4, (40, 0, 128, 72)),
       ("fumaça R (EN) × P 12×", "f1", 12, None), ("fumaça T (EN) × D 12×", "f2", 12, None), ("fumaça N (EN) × E 12×", "f3", 12, None),
       ("vórtice inf. dir. 12×", "o", 12, (84, 74, 128, 112)), ("vórtice inf. dir. 24×", "o", 24, (98, 84, 122, 106)),
       ("acima da caveira 12×", "o", 12, (52, 14, 100, 48)), ("caveira e mão 12×", "o", 12, (58, 36, 106, 72)),
       ("miolos P/O/D 12×", "o", 12, (50, 4, 98, 46)), ("R–E 24×", "o", 24, (96, 36, 116, 60))]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × PT corrigida (vórtice e fumaça pelo próprio ROTTEN)", IF / "folhas/ORN149_PODRE_vortice_EN_02dez.png")
