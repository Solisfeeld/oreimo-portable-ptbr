#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — perna direita do R. EN × PT atual (fumaça D/R) × anexo 18 do Mike (registrado) × PT corrigida.
1×, 6×, 12×, 24×; contorno; px alterados. EN: detalhe = perna do R do ROTTEN.
  build/venv/bin/python folha_podre_R_perna_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_R_perna_02dez"; A = C / "podre_fumaca_DR_02dez"; V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"
EN = B / "en/image_ornament__ORN149.gim.png"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
ANEXO = IF / "referencias_mike/ORN149_ref_R_perna_anexo18_02dez.png"; REG18 = (5.99, 18.25, 80.75)
def salva(im, nome):
    p = AUX / nome
    if not p.exists():
        im.save(p); p.chmod(0o444)
    return p
a = np.array(Image.open(ANEXO).convert("RGB")).astype(float); s, Y0, X0 = REG18; Y, Xg = np.mgrid[0:128, 0:128]
cy, cx = (Y + 0.5 - Y0) * s - 0.5, (Xg + 0.5 - X0) * s - 0.5; den = (cy >= 0) & (cy <= a.shape[0] - 1) & (cx >= 0) & (cx <= a.shape[1] - 1)
an = np.stack([ndi.map_coordinates(a[..., ch], [cy, cx], order=0) for ch in range(3)], -1)
AN = salva(Image.fromarray(np.dstack([np.where(den[..., None], an, 70).astype(np.uint8), np.full((128, 128), 255, np.uint8)]), "RGBA"), "anexo18_128.png")
def rec(src, box, nome):
    im = Image.open(src).convert("RGBA").crop(box); out = Image.new("RGBA", (box[2] - box[0], box[3] - box[1]), (0, 0, 0, 0)); out.paste(im, (0, 0)); return salva(out, nome)
BP = (88, 42, 108, 62); BEN = (56, 24, 76, 44)
cols = [("EN (ROTTEN)", {"o": EN, "d": rec(EN, BEN, "EN_R_perna.png"), "h": C / "podre_letras_cabinhos_02dez/plumas_en_origem.png", "m": V}),
        ("PT atual (fumaça D/R)", {"o": A / "ORN149_ornament_micro_fumaca.png", "d": rec(A / "ORN149_ornament_micro_fumaca.png", BP, "ant_perna.png"),
                                   "h": A / "contorno_fumaca_micro_fumaca.png", "m": V}),
        ("anexo 18 (Mike, registrado)", {"o": AN, "d": rec(AN, BP, "anexo_perna.png"), "h": V, "m": V}),
        ("PT corrigida (perna do R)", {"o": X / "ORN149_ornament_micro_fumaca_perna.png", "d": rec(X / "ORN149_ornament_micro_fumaca_perna.png", BP, "nova_perna.png"),
                                       "h": X / "contorno_fumaca_micro_perna.png", "m": X / "px_alterados_micro_perna.png"})]
lin = [("1×", "o", 1, None), ("6×", "o", 6, None), ("R/E 12×", "o", 12, (84, 28, 124, 64)),
       ("perna do R 24× (EN: perna do R do ROTTEN)", "d", 24, None), ("contorno + fumaça 12×", "h", 12, (84, 28, 124, 64)),
       ("px alterados 4×", "m", 4, None)]
folha(cols, lin, "ORN149 PODRE — perna direita do R (anexo 18) — EN × PT atual × anexo × PT corrigida", IF / "folhas/ORN149_PODRE_R_perna_02dez.png")
