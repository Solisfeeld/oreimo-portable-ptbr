#!/usr/bin/env python3
"""Folhas do FUNDO LIMPO das faixas CG30x (20/11) — por enquanto CG302A. Vizinho mais próximo, sem suavização.
  folhas/CG30x_CG302A_1_comparacao.png — JP | EN | PT anterior | FUNDO LIMPO: textura 1:1 e as faixas 8× (sem marcações);
  folhas/CG30x_CG302A_2_bordas_12x.png  — as 4 bordas da região reconstruída 12× (JP × fundo limpo), sem marcações;
  folhas/CG30x_CG302A_3_diagnostico.png — folha SEPARADA com marcações: mapa dos pixels alterados, caixas reconstruídas e
      colunas de referência, e o mapa de defeitos da PT anterior (|PT anterior − fundo limpo| fora das letras PT).
  build/venv/bin/python folhas_cg30x_fundo_limpo.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundo_limpo as C  # noqa: E402

OUT, F = C.OUT, FL.F
rot, pilha, lado, z = FL.rot, FL.pilha, FL.lado, FL.z


def img(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 0, 255, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def main(nome="CG302A"):
    info = json.load(open(C.TST / f"medidas_{nome}.json"))
    V = [("JP ORIGINAL", C.JP2 / f"image_event__{nome}.gim.png"), ("EN ORIGINAL (D2)", C.EN2 / f"image_event__{nome}.gim.png"),
         ("PT ANTERIOR (candidata atual = Fase 14)", OUT / f"candidatas/d2/{nome}.gim.png"), ("FUNDO RECONSTRUÍDO (sem letras)", OUT / info["saida"])]
    # 1. comparação
    nat = lado([pilha([rot(n, 512), img(p)], 0) for n, p in V])
    tiras = []
    for x0, x1 in ((0, 256), (256, 480)):
        for n, p in V:
            tiras.append(pilha([rot(f"{n} — faixas 8× (x {x0}–{x1 - 1}, y 204–255)", (x1 - x0) * 8), z(img(p), (x0, 204, x1, 256), 8)], 0))
    pilha([rot(f"{nome} (image_event, Disco 2) — JP | EN | PT anterior | FUNDO RECONSTRUÍDO — 1:1 (magenta = transparente) e faixas 8×, vizinho mais próximo",
               2100, FL.FB, 30), nat] + tiras, 8).save(F / f"CG30x_{nome}_1_comparacao.png")
    # 2. bordas 12×
    jp, lim = img(V[0][1]), img(V[3][1]); cel = []
    for t, cx in (("faixa superior — início do texto (x 88–119)", (88, 212, 120, 234)), ("faixa superior — fim do texto e curva (x 240–271)", (240, 212, 272, 234)),
                  ("faixa inferior — diagonal e início do texto (x 300–339)", (300, 226, 340, 252)), ("faixa inferior — fim do texto (x 448–479)", (448, 226, 480, 252))):
        cel.append(pilha([rot(t + " — 12×", 800), lado([pilha([rot("JP ORIGINAL", 400), z(jp, cx, 12)], 0), pilha([rot("FUNDO RECONSTRUÍDO", 400), z(lim, cx, 12)], 0)], 16)], 0))
    pilha([rot(f"{nome} — bordas da região reconstruída, 12×: a parte refeita encosta nos pixels intactos do JP (mesma cor por linha)", 1900, FL.FB, 30),
           lado(cel[:2], 30), lado(cel[2:], 30)], 14).save(F / f"CG30x_{nome}_2_bordas_12x.png")
    # 3. diagnóstico (com marcações)
    jpa = C.rgba(V[0][1]); lima = C.rgba(V[3][1]); ant = C.rgba(V[2][1])
    mud = (jpa != lima).any(-1)
    m1 = img(V[3][1]).copy(); d = ImageDraw.Draw(m1)
    for y, x in zip(*np.where(mud)):
        d.point((int(x), int(y)), fill=(255, 0, 0))
    m1z = m1.crop((0, 204, 480, 256)).resize((480 * 4, 52 * 4), Image.NEAREST); dz = ImageDraw.Draw(m1z)
    for r in info["faixas"]:
        (y0, y1), (x0, x1) = r["linhas"], r["caixa_x"]
        dz.rectangle([x0 * 4, (y0 - 204) * 4, (x1 + 1) * 4 - 1, (y1 + 1 - 204) * 4 - 1], outline=(0, 160, 255), width=2)
        for a, b in r["colunas_ref"]:
            dz.rectangle([a * 4, (y0 - 204) * 4, (b + 1) * 4 - 1, (y1 + 1 - 204) * 4 - 1], outline=(0, 200, 0), width=2)
    # defeitos da PT anterior: dentro das caixas, pixels da PT que não são a cor da linha; separa letra (≥ 60 níveis de diferença,
    # ou vizinho de letra) de desvio fraco (1–59) = borrão/resíduo da limpeza anterior
    dif = np.abs(ant - lima).max(-1); caixa = np.zeros(mud.shape, bool)
    for r in info["faixas"]:
        caixa[r["linhas"][0]:r["linhas"][1] + 1, r["caixa_x"][0]:r["caixa_x"][1] + 1] = True
    forte = (dif >= 60) & caixa
    from scipy.ndimage import binary_dilation
    perto = binary_dilation(forte, iterations=1)
    fraco = (dif > 0) & (dif < 60) & caixa & ~perto
    m2 = img(V[2][1]).copy(); d2 = ImageDraw.Draw(m2)
    for y, x in zip(*np.where(fraco)):
        d2.point((int(x), int(y)), fill=(0, 220, 255))
    m2z = m2.crop((0, 204, 480, 256)).resize((480 * 4, 52 * 4), Image.NEAREST)
    fora_ant = int(((ant != jpa).any(-1) & ~caixa).sum())
    pilha([rot(f"{nome} — DIAGNÓSTICO (marcações só nesta folha)", 1920, FL.FB, 30),
           rot(f"Fundo reconstruído, 4×: vermelho = {int(mud.sum())} px alterados (letras e sombras JP); azul = caixa refeita; verde = colunas de referência "
               f"(limpas no JP, mesma cor por linha). Fora das caixas: {info['px_alterados_fora_das_caixas']} px alterados.", 1920), m1z,
           rot(f"PT anterior, 4×: ciano = {int(fraco.sum())} px dentro das caixas, longe das letras PT, que não têm a cor da faixa (resíduo/borrão da limpeza "
               f"anterior). PT anterior × JP fora das caixas: {fora_ant} px.", 1920), m2z], 8).save(F / f"CG30x_{nome}_3_diagnostico.png")
    print("ok", int(mud.sum()), "alterados;", int(fraco.sum()), "px de resíduo fraco na PT anterior;", fora_ant, "px da PT anterior fora das caixas")


if __name__ == "__main__":
    main()
