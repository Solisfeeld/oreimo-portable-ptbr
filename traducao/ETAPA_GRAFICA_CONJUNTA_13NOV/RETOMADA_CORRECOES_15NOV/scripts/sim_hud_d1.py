"""Simulação exata do HUD do quebra-blocos (posições medidas no PPSSPP): bd_gbg + 3 células do bd_blno em x 402/412/422,
y 164 + célula do bd_zano em x 452, y 176 (pixel a pixel, como o jogo desenha).
Correção 16/11 (H21): a célula das vidas é desenhada em x 452 (medido pixel a pixel na captura real: diferença 0 com
x 452; com x 453, como se supunha antes, o número saía 1 px à direita do real). Folhas anteriores a H6 usavam 453."""
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402


ZANO_X = 452


def rgba(p):
    return p.convert("RGBA") if isinstance(p, Image.Image) else Image.open(p).convert("RGBA")


def hud(gbg, blno, zano, blocos, vidas, zano_larg=16, blno_x0=402, blno_passo=10):
    """zano_larg = largura do registro das vidas no envpsp.dat (16 no jogo original; 24 na v13)"""
    im = rgba(gbg).crop((0, 0, 480, 272)).copy()
    b, z = rgba(blno), rgba(zano)
    for k, c in enumerate(f"{blocos:03d}"):
        im.alpha_composite(b.crop((0, 12 * int(c), 10, 12 * int(c) + 12)), (blno_x0 + blno_passo * k, 164))
    im.alpha_composite(z.crop((0, 20 * vidas, zano_larg, 20 * vidas + 20)), (ZANO_X, 176))
    return im.convert("RGB")


JP = (lambda: textura(1, "image_block/game_sharing/bd_gbg.gim"), lambda: textura(1, "image_block/game_sharing/bd_blno.gim"),
      lambda: textura(1, "image_block/game_sharing/bd_zano.gim"))
