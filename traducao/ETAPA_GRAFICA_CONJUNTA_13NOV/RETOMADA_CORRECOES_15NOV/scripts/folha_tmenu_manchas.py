#!/usr/bin/env python3
"""Retomada 16/11 — manchas do bd_tmenu v3: JP × mancha recuperada (sem texto) × v1 (texto JP pintado de preto) × mapa do
contorno (vermelho = era opaco por causa de letra JP e virou transparente; amarelo = pixel trocado pela pincelada real)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV"); E = N.parent
sys.path.insert(0, str(N / "scripts"))
from comparacoes import folha  # noqa: E402
import tmenu_v2 as v2, tmenu_v3 as v3  # noqa: E402
def sobre(a):
    im = Image.fromarray(a, "RGBA"); b = Image.new("RGBA", im.size, (90, 90, 105, 255)); b.alpha_composite(im); return b.convert("RGB")
cel = []
for d in (1, 2):
    jp = v2.jp_tex(d); limpa, _, _ = v3.mancha_v3(jp)
    import cv2
    v1m = jp.copy(); Tj = cv2.dilate(v2.mascaras(jp).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    v1m[Tj & (jp[..., 3] > 0), :3] = 0          # o que o gerador antigo fazia: texto JP pintado da cor da mancha
    mapa = np.array(sobre(limpa)).copy()
    mud = np.abs(limpa.astype(int) - jp.astype(int)).max(-1) > 0
    mapa[mud & (limpa[..., 3] > 12)] = (230, 200, 0)
    mapa[(jp[..., 3] > 12) & (limpa[..., 3] <= 12)] = (255, 0, 0)
    for rot, im in (("JP original", sobre(jp)), ("antes (v1/v2): texto JP pintado de preto", sobre(v1m)),
                    ("v3: mancha recuperada (sem texto)", sobre(limpa)), ("mapa: amarelo = pincelada real; vermelho = saliência removida", Image.fromarray(mapa))):
        cel.append((f"Disco {d} — {rot} (3×)", im.crop((0, 0, 128, 168)).resize((384, 504), Image.NEAREST)))
folha("B3_v3_manchas.png", "bd_tmenu — manchas: JP · v1 · v3 recuperada · mapa do que mudou (coluna branca, 3×)",
      ["v3: cada botão mantém os próprios pixels; onde havia letra JP, entra o pixel da MESMA posição da pincelada nos outros",
       "dois botões (a mesma pincelada deslocada); fora do texto JP nada mudou."], cel, 384, 504, ncol=4)
print("ok")
