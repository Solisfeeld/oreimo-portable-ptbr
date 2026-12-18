#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (polimento, aprovada) × PT refinada (R mais alto + contorno polido).
Ícone 1×/3×/6×/12×; R 12×/24×; espaçamento D–R e R–E 24×; lettering, contorno+fumaça e cabinhos isolados; topo das letras 24×; região alterada.
  build/venv/bin/python folha_podre_R_final_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_R_final_02dez"; A = C / "podre_P_polimento_02dez"; LC = C / "podre_letras_cabinhos_02dez"; FD = C / "podre_fundo_definitivo_02dez"
V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
JP = B / "jp/image_ornament__ORN149.gim.png"; EN = B / "en/image_ornament__ORN149.gim.png"
ATU = A / "ORN149_ornament_polimento.png"; NOVA = X / "ORN149_ornament_final.png"
reg = np.array(Image.open(X / "regiao_editada.png"))[..., 0] > 0; nv = np.array(Image.open(NOVA).convert("RGBA")).astype(float)
al = nv[..., 3:] / 255; rgb = nv[..., :3] * al + 40 * (1 - al); rgb[reg] = rgb[reg] * 0.45 + np.array([0, 120, 255]) * 0.55
RG = AUX / "regiao_alterada.png"
if not RG.exists():
    Image.fromarray(rgb.astype(np.uint8)).save(RG); RG.chmod(0o444)
cols = [("JP", {"o": JP, "l": V, "h": V, "c": V, "r": V}),
        ("EN (ROTTEN)", {"o": EN, "l": FD / "EN_lettering.png", "h": LC / "plumas_en_origem.png", "c": LC / "plumas_en_origem.png", "r": V}),
        ("PT atual (polimento, aprovada)", {"o": ATU, "l": A / "lettering_isolado.png", "h": A / "contorno_fumaca_visivel.png", "c": A / "cabinhos_isolados.png", "r": ATU}),
        ("PT refinada (R mais alto)", {"o": NOVA, "l": X / "lettering_isolado.png", "h": X / "contorno_fumaca_visivel.png", "c": X / "cabinhos_isolados.png", "r": RG})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None), ("letras 12×", "o", 12, (48, 0, 128, 66)),
       ("R 12×", "o", 12, (84, 26, 116, 64)), ("R 24×", "o", 24, (88, 30, 112, 58)),
       ("D–R 24×", "o", 24, (82, 22, 106, 50)), ("R–E 24×", "o", 24, (96, 28, 122, 58)),
       ("lettering isolado 6×", "l", 6, (44, 0, 128, 68)), ("contorno + fumaça 6×", "h", 6, (44, 0, 128, 68)),
       ("cabinhos isolados 6× (EN: camada vermelha)", "c", 6, (44, 0, 128, 68)),
       ("topo D/R/E 24× (cabinhos)", "o", 24, (84, 14, 120, 40)), ("contorno P/O 24×", "o", 24, (50, 4, 80, 34)),
       ("região alterada (azul) 4×", "r", 4, None)]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × PT refinada (R mais alto + polimento final do contorno)", IF / "folhas/ORN149_PODRE_R_final_02dez.png")
