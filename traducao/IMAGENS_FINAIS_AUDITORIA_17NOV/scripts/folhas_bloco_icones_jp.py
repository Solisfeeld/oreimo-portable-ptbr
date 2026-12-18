#!/usr/bin/env python3
"""Folha da VARIANTE "ÍCONES JP" de bd_thelp01 (20/11): JP | EN | PT atual (candidata, 182 px de ícone alterados) | PT nova (ícones = JP).
Vizinho mais próximo, sem suavização. Saídas: folhas/BLOCO_ICONES_JP_1_geral_e_icones.png, folhas/BLOCO_ICONES_JP_2_textos_8x.png,
tabela BLOCO_ICONES_JP_tons.tsv; ciclo PNG→GIM→PNG da variante no formato da textura JP.
  build/venv/bin/python folhas_bloco_icones_jp.py
"""
import csv, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import bloco_variante_icones_jp as VI  # noqa: E402

OUT, T, F, ROOT = FL.OUT, FL.T, FL.F, FL.ROOT
rot, pilha, lado, z, img = FL.rot, FL.pilha, FL.lado, FL.z, FL.img
V = [("JP ORIGINAL", T / "D1_JP.png"), ("EN ORIGINAL (D2)", T / "D2_EN.png"),
     ("PT ATUAL (candidata: tons EN exatos, 182 px de ícone alterados)", VI.CAND), ("PT NOVA (ícones = JP; tons das letras adaptados)", VI.SAIDA)]


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(int)


def mapa_dif(a, b, caixa, s, mult=20):
    d = np.clip(np.abs(a - b).max(-1) * mult, 0, 255).astype(np.uint8)
    return Image.fromarray(np.dstack([d, d, d])).crop(caixa).resize(((caixa[2] - caixa[0]) * s, (caixa[3] - caixa[1]) * s), Image.NEAREST)


def main():
    jp, en, pa, pn = (rgba(p) for _, p in V)
    txt = VI.regioes(jp.shape)
    # 1. geral + ícones
    nat = lado([pilha([rot(n, 512), img(p)], 0) for n, p in V])
    caixas = [("bola e barra", (84, 20, 148, 52))] + [(f"ícone {k + 1}", (92, 85 + 24 * k - 20, 132, 85 + 24 * k + 6)) for k in range(8)]
    tiras = []
    for nome, cx in caixas:
        na = int(((pa != jp).any(-1) & ~txt)[cx[1]:cx[3], cx[0]:cx[2]].sum()); nn = int(((pn != jp).any(-1) & ~txt)[cx[1]:cx[3], cx[0]:cx[2]].sum())
        cel = [pilha([rot(n.split(" (")[0] + " 8×", (cx[2] - cx[0]) * 8), z(img(p), cx, 8)], 0) for n, p in V]
        cel += [pilha([rot(f"PT ATUAL × JP: {na} px", (cx[2] - cx[0]) * 8), mapa_dif(pa, jp, cx, 8)], 0),
                pilha([rot(f"PT NOVA × JP: {nn} px", (cx[2] - cx[0]) * 8), mapa_dif(pn, jp, cx, 8)], 0)]
        tiras.append(pilha([rot(f"{nome} — x {cx[0]}–{cx[2] - 1}, y {cx[1]}–{cx[3] - 1} (diferença × 20; preto = idêntico ao JP)", 1900), lado(cel, 12)], 0))
    pilha([rot("BLOCK KUZUSHI — bd_thelp01: JP | EN | PT atual | PT nova — textura 1:1 e bola/barra/8 ícones 8× com mapa de diferenças em relação ao JP",
               2100, FL.FB, 30), nat] + tiras, 10).save(F / "BLOCO_ICONES_JP_1_geral_e_icones.png")
    # 2. textos 8×: comandos e itens, + diferença de tom PT nova × PT atual (= tons do EN) ×20
    blocos = [("comandos", (150, 12, 480, 62))] + [(f"item {k + 1}", (150, 85 + 24 * k - 11, 470, 85 + 24 * k + 5)) for k in range(8)]
    tiras = []
    for nome, cx in blocos:
        for n, p in V[1:]:
            tiras.append(pilha([rot(f"{nome} — {n} — 8×", (cx[2] - cx[0]) * 8), z(img(p), cx, 8)], 0))
        tiras.append(pilha([rot(f"{nome} — |PT nova − PT atual (tons EN)| × 20 (preto = tom igual ao EN)", (cx[2] - cx[0]) * 8), mapa_dif(pn, pa, cx, 8)], 0))
    pilha([rot("BLOCK KUZUSHI — textos 8×: EN | PT atual | PT nova, e onde o tom das letras mudou", 2640, FL.FB, 30)] + tiras, 6) \
        .save(F / "BLOCO_ICONES_JP_2_textos_8x.png")
    # tabela de tons e ciclo GIM
    info = json.load(open(T / "medidas_variante_icones_jp.json"))
    with open(OUT / "BLOCO_ICONES_JP_tons.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(["tom EN (RGBA)", "tom PT nova (RGBA)", "pixels", "origem", "dif RGB máx", "dif alfa", "dif visível (RGB×alfa)"])
        for t in info["tons"]:
            w.writerow([tuple(t["EN"]), tuple(t["PT"]), t["px"], t["origem"], t["dif_RGB_max"], t["dif_alfa"], t["dif_visivel"]])
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = FL.imagens_pt._formatos((ROOT / "build/extraido/disco1_jp/RES.DAT").read_bytes(), {"image_block/bd_thelp01.gim"})["image_block/bd_thelp01.gim"]
    gim, aviso = encode_to_gim(VI.SAIDA.read_bytes(), fmt)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    ciclo = dict(formato=fmt, px_diferentes=int((dd != pn).any(-1).sum()), aviso=bool(aviso), cores=len(np.unique(pn.reshape(-1, 4), axis=0)),
                 fora_texto_dif_JP_depois_do_GIM=int(((dd != jp).any(-1) & ~txt).sum()), tamanho_gim=len(gim))
    info["ciclo_gim"] = ciclo; json.dump(info, open(T / "medidas_variante_icones_jp.json", "w"), indent=1, ensure_ascii=False)
    print("ciclo GIM:", ciclo)
    print("fora do texto: PT atual × JP", int(((pa != jp).any(-1) & ~txt).sum()), "px | PT nova × JP", int(((pn != jp).any(-1) & ~txt).sum()), "px")


if __name__ == "__main__":
    main()
