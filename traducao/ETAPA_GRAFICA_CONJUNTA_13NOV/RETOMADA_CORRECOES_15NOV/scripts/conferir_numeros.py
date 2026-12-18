#!/usr/bin/env python3
"""Retomada 16/11: conferência objetiva dos algarismos dos HUDs (D1 e D2) contra o JP, algarismo por algarismo.
Classificação: IDÊNTICO (mesmos pixels e alfas; só deslocamento inteiro dx,dy) · ESCALA (desenho JP reduzido — tamanho
diferente; mede-se a correlação com o JP reamostrado ao mesmo tamanho) · ALTERADO."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402
R = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos")


def caixa(a):
    ys, xs = np.where(a > 0)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], (xs.min(), ys.min())


def conferir(disco, nome, cand, n, ch, cw):
    jp = np.array(textura(disco, f"image_block/game_sharing/{nome}.gim"))[..., 3]
    pt = np.array(Image.open(cand))[..., 3]
    out = []
    for d in range(n):
        gj, pj = caixa(jp[ch * d:ch * d + ch, :cw]); gp, pp = caixa(pt[ch * d:ch * d + ch, :])
        if gj.shape == gp.shape and (gj == gp).all():
            out.append((d, "IDÊNTICO", f"dx {pp[0] - pj[0]:+d}, dy {pp[1] - pj[1]:+d}", gj.shape[::-1], gp.shape[::-1]))
        else:
            r = np.array(Image.fromarray(gj.astype(np.uint8)).resize(gp.shape[::-1], Image.BOX)).astype(float)
            c = np.corrcoef(r.ravel(), gp.astype(float).ravel())[0, 1]
            out.append((d, "ESCALA" if c > 0.85 else "ALTERADO", f"correlação {c:.2f} com o JP reduzido", gj.shape[::-1], gp.shape[::-1]))
    return out


CASOS = [("D1 contador azul v18", 1, "bd_blno", R / "d1_bd_blno_v4.png", 10, 12, 10),
         ("D1 vidas v14", 1, "bd_zano", R / "d1_bd_zano_v14.png", 6, 20, 16),
         ("D2 contador azul (JP, sem mudança)", 2, "bd_blno", None, 10, 12, 10),
         ("D2 vidas v1", 2, "bd_zano", R / "d2_bd_zano_v1.png", 6, 20, 16)]
if __name__ == "__main__":
    for rot, disco, nome, cand, n, ch, cw in CASOS:
        print("==", rot)
        if cand is None:
            print("   textura JP sem candidata (o HUD do D2 usa o bd_blno original)"); continue
        for d, cls, det, sj, sp in conferir(disco, nome, cand, n, ch, cw):
            print(f"   {d}: {cls:9s} {det} | JP {sj[0]}×{sj[1]} → PT {sp[0]}×{sp[1]}")
    for disco in (1, 2):
        g = np.array(textura(disco, "image_block/game_sharing/bd_gbg.gim")); s = np.array(textura(disco, "image_block/select/bd_sbg.gim"))
        print(f"D{disco}: bd_sbg (escolha de personagem) {'IDÊNTICO' if g.shape == s.shape and (g == s).all() else 'DIFERENTE'} ao bd_gbg no JP", g.shape, s.shape)
