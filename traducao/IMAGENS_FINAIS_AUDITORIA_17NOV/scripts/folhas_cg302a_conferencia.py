#!/usr/bin/env python3
"""CG302A — conferência visual final (20/11): JP | EN | PT ANTERIOR | PT NOVA MANUAL, as duas faixas inteiras 1:1 e 12×, sem guias.
+ verificações objetivas da candidata (só leitura). Saída: folhas/CG302A_PT_3_conferencia_final.png
  build/venv/bin/python folhas_cg302a_conferencia.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import label

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402

N = "CG302A"; rot, pilha, lado = FL.rot, FL.pilha, FL.lado
V = [("JP ORIGINAL", C.JP2 / f"image_event__{N}.gim.png"), ("EN ORIGINAL (= JP)", C.EN2 / f"image_event__{N}.gim.png"),
     ("PT ANTERIOR (Fase 14)", C.OUT / f"candidatas/d2/{N}.gim.png"), ("PT NOVA MANUAL", P.SAI / f"{N}_pt_manual.png")]
SUP, INF = (0, 204, 264, 236), (256, 220, 480, 256)          # faixas inteiras (com as bordas suaves)


def img(p, fundo=(255, 255, 255)):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, fundo + (255,)); bg.alpha_composite(im); return bg.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def verificar():
    nova = C.rgba(V[3][1]); limpo = C.rgba(C.SAI / f"{N}_fundo_limpo.png"); jp = C.rgba(V[0][1])
    texto = (nova != limpo).any(-1)
    lab, n = label(texto, structure=np.ones((3, 3)))
    tam = np.bincount(lab.ravel())[1:]
    # faixas fora do texto: cada linha continua com 1 cor só (degradê vertical intacto) nas colunas do corpo da faixa
    linhas_ok = {}
    for nome, (y0, y1, x0, x1) in (("superior", (216, 231, 0, 258)), ("inferior", (230, 249, 317, 479))):
        ruins = [y for y in range(y0, y1 + 1) if len(np.unique(nova[y, x0:x1][~texto[y, x0:x1]], axis=0)) != 1]
        linhas_ok[nome] = ruins
    return dict(px_fora_do_texto_diferentes_do_fundo_limpo=int(((nova != limpo).any(-1) & ~texto).sum()),
                componentes_de_texto=int(n), menores_componentes=sorted(int(t) for t in tam)[:5],
                alfa_igual_JP=bool((nova[..., 3] == jp[..., 3]).all()), x480_511_igual_JP=bool((nova[:, 480:] == jp[:, 480:]).all()),
                linhas_da_faixa_com_mais_de_uma_cor_fora_das_letras=linhas_ok)


def main():
    chk = verificar()
    nat = lado([pilha([rot(t, 512), img(p)], 0) for t, p in V], 14)
    sup = [pilha([rot(f"{t} — faixa superior inteira, 12× (x 0–263, y 204–235)", 3168), z(img(p), SUP, 12)], 0) for t, p in V]
    inf = [pilha([rot(f"{t} — faixa inferior inteira, 12× (x 256–479, y 220–255)", 2688), z(img(p), INF, 12)], 0) for t, p in V]
    tx = (f"Verificações da PT nova: fora das letras = fundo limpo aprovado ({chk['px_fora_do_texto_diferentes_do_fundo_limpo']} px diferentes); "
          f"alfa = JP: {'sim' if chk['alfa_igual_JP'] else 'NÃO'}; enchimento x 480–511 = JP: {'sim' if chk['x480_511_igual_JP'] else 'NÃO'}; "
          f"linhas das faixas com mais de 1 cor fora das letras: {chk['linhas_da_faixa_com_mais_de_uma_cor_fora_das_letras']}; "
          f"o texto forma {chk['componentes_de_texto']} grupos de pixels conectados (menores: {chk['menores_componentes']} px)")
    pilha([rot(f"{N} — CONFERÊNCIA FINAL: JP | EN | PT ANTERIOR | PT NOVA MANUAL — 1:1 e faixas inteiras 12× (vizinho mais próximo, fundo branco = transparente)",
               3168, FL.FB, 30), rot(tx, 3168), nat] + sup + inf, 12).save(FL.F / f"{N}_PT_3_conferencia_final.png")
    print(json.dumps(chk, ensure_ascii=False))


if __name__ == "__main__":
    main()
