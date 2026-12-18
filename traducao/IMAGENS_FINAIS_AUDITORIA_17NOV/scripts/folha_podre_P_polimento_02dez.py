#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — JP × EN × PT atual (letras + cabinhos, aprovada visualmente) × anexo 16 do Mike (P vertical) × PT refinada
(P vertical + letras em 8× + borda/cabinhos). Ícone 1×/3×/6×/12×; P 12×/24×; letras 12×; contorno+fumaça; cabinhos; detalhes 24×; região alterada.
O anexo 16 aparece registrado na grade 128×128 (amostra no centro de cada px; escala 3,5975).
  build/venv/bin/python folha_podre_P_polimento_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_P_polimento_02dez"; A = C / "podre_letras_cabinhos_02dez"; FD = C / "podre_fundo_definitivo_02dez"
V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
JP = B / "jp/image_ornament__ORN149.gim.png"; EN = B / "en/image_ornament__ORN149.gim.png"
ATU = A / "ORN149_ornament_cabinhos.png"; NOVA = X / "ORN149_ornament_polimento.png"
ANEXO = IF / "referencias_mike/ORN149_ref_P_vertical_anexo16_02dez.png"; REG16 = (3.5975, 8.75, 6.25)


def salva(im, nome):
    p = AUX / nome
    if not p.exists():
        im.save(p); p.chmod(0o444)
    return p


a = np.array(Image.open(ANEXO).convert("RGB")); s, ox, oy = REG16; ii = np.arange(128)
ys = (oy + (ii + 0.5) * s).astype(int); xs = (ox + (ii + 0.5) * s).astype(int)
AN = salva(Image.fromarray(np.dstack([a[ys][:, xs], np.full((128, 128), 255, np.uint8)]), "RGBA"), "anexo16_128.png")
reg = np.array(Image.open(X / "regiao_editada.png"))[..., 0] > 0; nv = np.array(Image.open(NOVA).convert("RGBA")).astype(float)
al = nv[..., 3:] / 255; rgb = nv[..., :3] * al + 40 * (1 - al); rgb[reg] = rgb[reg] * 0.45 + np.array([0, 120, 255]) * 0.55
RG = salva(Image.fromarray(rgb.astype(np.uint8)), "regiao_alterada.png")
cols = [("JP", {"o": JP, "l": V, "h": V, "c": V, "r": V}),
        ("EN (ROTTEN)", {"o": EN, "l": FD / "EN_lettering.png", "h": A / "plumas_en_origem.png", "c": A / "plumas_en_origem.png", "r": V}),
        ("PT atual (aprovada)", {"o": ATU, "l": A / "lettering_isolado.png", "h": A / "contorno_fumaca_visivel.png", "c": A / "cabinhos_isolados.png", "r": ATU}),
        ("anexo 16 (Mike, registrado)", {"o": AN, "l": V, "h": V, "c": V, "r": V}),
        ("PT refinada", {"o": NOVA, "l": X / "lettering_isolado.png", "h": X / "contorno_fumaca_visivel.png", "c": X / "cabinhos_isolados.png", "r": RG})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("P 12×", "o", 12, (44, 2, 80, 44)), ("P haste 24×", "o", 24, (48, 24, 64, 42)),
       ("letras 12×", "o", 12, (48, 0, 128, 66)), ("lettering isolado 6×", "l", 6, (44, 0, 128, 68)),
       ("contorno + fumaça 6×", "h", 6, (44, 0, 128, 68)), ("cabinhos isolados 6× (EN: camada vermelha)", "c", 6, (44, 0, 128, 68)),
       ("topo P/O 24× (cabinho R→P)", "o", 24, (52, 0, 74, 16)), ("topo D 24× (cabinho T→D)", "o", 24, (76, 8, 98, 26)),
       ("R–E 24× (cabinhos T→R, N→E)", "o", 24, (88, 22, 124, 52)), ("contorno O/D 24×", "o", 24, (66, 20, 98, 46)),
       ("região alterada (azul) 4×", "r", 4, None)]
folha(cols, lin, "ORN149 PODRE — JP × EN × PT atual × anexo 16 × PT refinada (P vertical + polimento das letras, bordas e cabinhos)",
      IF / "folhas/ORN149_PODRE_P_polimento_02dez.png")
