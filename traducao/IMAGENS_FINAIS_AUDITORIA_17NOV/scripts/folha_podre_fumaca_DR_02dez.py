#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — cabinhos do D e do R pelo T do ROTTEN. EN × PT micro (antes) × PT micro + fumaça D/R ×
PT micro + teste P–O + fumaça D/R. 1×, 6×, 12×; topo do D e do R 24× (EN: T1); camada de contorno/fumaça; cabinhos; px alterados.
  build/venv/bin/python folha_podre_fumaca_DR_02dez.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402
from PIL import Image  # noqa: E402

X = C / "podre_fumaca_DR_02dez"; A = C / "podre_microacabamento_02dez"; LCd = C / "podre_letras_cabinhos_02dez"
V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"; EN = B / "en/image_ornament__ORN149.gim.png"
AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
def rec(src, box, nome, tam):
    p = AUX / nome
    if not p.exists():
        im = Image.open(src).convert("RGBA").crop(box); out = Image.new("RGBA", tam, (0, 0, 0, 0)); out.paste(im, (0, 0)); out.save(p); p.chmod(0o444)
    return p
BD, BR = (76, 8, 102, 30), (88, 20, 114, 42); BT = (82, 2, 108, 24)
cols = [("EN (ROTTEN) — T", {"o": EN, "d": rec(EN, BT, "EN_T_a.png", (26, 22)), "r": rec(EN, BT, "EN_T_b.png", (26, 22)), "h": LCd / "plumas_en_origem.png", "c": LCd / "plumas_en_origem.png", "m": V}),
        ("PT micro (antes)", {"o": A / "ORN149_ornament_micro.png", "d": rec(A / "ORN149_ornament_micro.png", BD, "ant_D.png", (26, 22)),
                              "r": rec(A / "ORN149_ornament_micro.png", BR, "ant_R.png", (26, 22)), "h": A / "contorno_fumaca_micro.png", "c": A / "cabinhos_micro.png", "m": V}),
        ("PT micro + fumaça D/R", {"o": X / "ORN149_ornament_micro_fumaca.png", "d": rec(X / "ORN149_ornament_micro_fumaca.png", BD, "nov_D.png", (26, 22)),
                                   "r": rec(X / "ORN149_ornament_micro_fumaca.png", BR, "nov_R.png", (26, 22)), "h": X / "contorno_fumaca_micro_fumaca.png",
                                   "c": X / "cabinhos_micro_fumaca.png", "m": X / "px_alterados_micro_fumaca.png"}),
        ("PT micro + P–O + fumaça D/R", {"o": X / "ORN149_ornament_micro_PO_fumaca.png", "d": rec(X / "ORN149_ornament_micro_PO_fumaca.png", BD, "novPO_D.png", (26, 22)),
                                         "r": rec(X / "ORN149_ornament_micro_PO_fumaca.png", BR, "novPO_R.png", (26, 22)), "h": X / "contorno_fumaca_micro_PO_fumaca.png",
                                         "c": X / "cabinhos_micro_PO_fumaca.png", "m": X / "px_alterados_micro_PO_fumaca.png"})]
lin = [("1×", "o", 1, None), ("6×", "o", 6, None), ("letras 12×", "o", 12, (48, 0, 128, 66)),
       ("topo do D 24× (EN: T)", "d", 24, None), ("topo do R 24× (EN: T)", "r", 24, None),
       ("contorno + fumaça 6×", "h", 6, (44, 0, 128, 68)), ("cabinhos 6× (EN: camada vermelha)", "c", 6, (44, 0, 128, 68)),
       ("px alterados 4× (cinza: zona; laranja: alterado)", "m", 4, None)]
folha(cols, lin, "ORN149 PODRE — cabinhos do D e do R pelo T do ROTTEN + limpeza", IF / "folhas/ORN149_PODRE_fumaca_DR_02dez.png")
