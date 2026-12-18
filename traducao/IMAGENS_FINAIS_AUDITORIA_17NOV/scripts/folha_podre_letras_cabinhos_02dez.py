#!/usr/bin/env python3
"""Folha (02/12): ORN149 PODRE — EN × PT anterior escolhida (acabamento) × anexo 15 do Mike × PT corrigida (letras reposicionadas +
cabinhos de fumaça do ROTTEN). Ícone 1×/3×/6×; lettering e contorno+fumaça isolados; cabinhos isolados; cabinhos R/T/N do EN × P/D/R/E 12×;
letras 12×; R–E 24×; região alterada em relação à base (conferência pixel a pixel).
O anexo 15 aparece registrado na grade 128×128 (amostra no centro de cada px da 6×; as marcações brancas do Mike continuam visíveis).
  build/venv/bin/python folha_podre_letras_cabinhos_02dez.py"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from folha_podre_aluna_01dez import folha, C, B, IF  # noqa: E402

X = C / "podre_letras_cabinhos_02dez"; A = C / "podre_vortice_acabamento_02dez"; FD = C / "podre_fundo_definitivo_02dez"
V = C / "podre_reconstrucao_02dez/folha_aux/vazio.png"; AUX = X / "folha_aux"; AUX.mkdir(exist_ok=True)
EN = B / "en/image_ornament__ORN149.gim.png"; ANT = A / "ORN149_ornament_acabamento.png"; NOVA = X / "ORN149_ornament_cabinhos.png"
ANEXO = IF / "referencias_mike/ORN149_ref_letras_posicao_anexo15_02dez.png"; REG15 = (5.9775, 8.75, 2.0)   # escala, x0, y0 (registro pelo personagem)


def salva(im, nome):
    p = AUX / nome
    if not p.exists():
        im.save(p); p.chmod(0o444)
    return p


a = np.array(Image.open(ANEXO).convert("RGB")); s, ox, oy = REG15; ii = np.arange(128)
ys = (oy + (ii + 0.5) * s).astype(int); xs = (ox + (ii + 0.5) * s).astype(int)
AN = salva(Image.fromarray(np.dstack([a[ys][:, xs], np.full((128, 128), 255, np.uint8)]), "RGBA"), "anexo15_128.png")
VP = salva(Image.new("RGBA", (26, 22), (0, 0, 0, 0)), "vazio_26x22.png")
reg = np.array(Image.open(X / "regiao_editada.png"))[..., 0] > 0; nv = np.array(Image.open(NOVA).convert("RGBA")).astype(float)
al = nv[..., 3:] / 255; rgb = nv[..., :3] * al + 40 * (1 - al); rgb[reg] = rgb[reg] * 0.45 + np.array([0, 120, 255]) * 0.55
RG = salva(Image.fromarray(rgb.astype(np.uint8)), "regiao_alterada.png")
def rec(src, box, nome):
    im = Image.open(src).convert("RGBA").crop(box); out = Image.new("RGBA", (26, 22), (0, 0, 0, 0)); out.paste(im, (0, 0)); return salva(out, nome)
# topo de cada letra: base (anterior) e posição nova (anexo e corrigida usam a mesma caixa, já deslocada)
CX = {"P": ((48, 0, 74, 22), (48, 0, 74, 22)), "D": ((76, 8, 102, 30), (74, 10, 100, 32)), "R": ((88, 20, 114, 42), (85, 24, 111, 46)),
      "E": ((100, 26, 126, 48), (99, 25, 125, 47))}
CEN = {"P": (50, 0, 76, 22), "D": (80, 2, 106, 24), "R": (80, 2, 106, 24), "E": (102, 26, 128, 48)}   # R, T, T, N do ROTTEN
cel = {k: {"EN": rec(EN, CEN[k], f"cab_EN_{k}.png"), "ANT": rec(ANT, CX[k][0], f"cab_ANT_{k}.png"),
           "AN": rec(AN, CX[k][1], f"cab_AN_{k}.png"), "NOVA": rec(NOVA, CX[k][1], f"cab_NOVA_{k}.png")} for k in CX}
cols = [("EN (ROTTEN)", {"o": EN, "l": FD / "EN_lettering.png", "h": X / "plumas_en_origem.png", "c": X / "plumas_en_origem.png", "r": V,
                         **{f"f{k}": cel[k]["EN"] for k in CX}}),
        ("PT anterior escolhida (acabamento)", {"o": ANT, "l": A / "lettering_isolado.png", "h": A / "contorno_fumaca_visivel.png", "c": V, "r": ANT,
                                                **{f"f{k}": cel[k]["ANT"] for k in CX}}),
        ("anexo 15 (Mike, registrado)", {"o": AN, "l": V, "h": V, "c": V, "r": V, **{f"f{k}": cel[k]["AN"] for k in CX}}),
        ("PT corrigida", {"o": NOVA, "l": X / "lettering_isolado.png", "h": X / "contorno_fumaca_visivel.png", "c": X / "cabinhos_isolados.png", "r": RG,
                          **{f"f{k}": cel[k]["NOVA"] for k in CX}})]
lin = [("ícone 1×", "o", 1, None), ("ícone 3×", "o", 3, None), ("ícone 6×", "o", 6, None),
       ("lettering isolado 4×", "l", 4, (40, 0, 128, 72)), ("contorno + fumaça 4×", "h", 4, (40, 0, 128, 72)),
       ("cabinhos isolados 4× (EN: camada vermelha)", "c", 4, (40, 0, 128, 72)),
       ("cabinho R (EN) × P 12×", "fP", 12, None), ("cabinho T (EN) × D 12×", "fD", 12, None), ("cabinho T (EN) × R 12×", "fR", 12, None),
       ("cabinho N (EN) × E 12×", "fE", 12, None), ("letras 12×", "o", 12, (48, 0, 128, 66)), ("R–E 24×", "o", 24, (88, 30, 124, 64)),
       ("região alterada (azul) 4×", "r", 4, None)]
folha(cols, lin, "ORN149 PODRE — EN × PT anterior escolhida × anexo 15 × PT corrigida (letras reposicionadas + cabinhos do ROTTEN)",
      IF / "folhas/ORN149_PODRE_letras_cabinhos_02dez.png")
