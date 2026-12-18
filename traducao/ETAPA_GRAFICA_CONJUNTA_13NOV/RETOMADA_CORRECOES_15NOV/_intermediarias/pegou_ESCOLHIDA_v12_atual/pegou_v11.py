#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v11: palavra inteira como na referência do Mike (ref5) + posição medida pelo "Get!".

Diagnóstico (v10 × ref5, medidas ÷ altura do P): na ref5 as letras são as do desenho do Figma em escala UNIFORME (IoU 0,92,
mesma razão largura/altura) + o "o" novo; na v10 a palavra era espremida a 86 % na horizontal para caber na caixa do
"Get!" → todas as letras mais estreitas (o 0,58 × 0,67; u 0,57 × 0,63), hastes mais finas (0,20 × 0,22), palavra 3,51 ×
3,91 da altura. A v11:
  * letras: P, e, g, u, ! = contornos do desenho do Figma (alta resolução, os mesmos da ref5); "o" = o da ref5 (v10);
  * encaixe SEM compressão (COND = 1: mesma escala na horizontal e na vertical, como na ref5) na largura útil da v9
    (caixa do "Get!" + ALARGA px/lado); a altura sai da largura;
  * espaçamento: o da ref5 (vãos ≈ 4–5 px do desenho), aberto só o necessário para ≥ 1 px entre letras a 1×;
  * posição: horizontal — o centro visual (média do meio da caixa com o centroide da letra) igual ao do "Get!" do
    mesmo cut-in; vertical — centroide da letra igual ao do "Get!". Deslocamento em ¼ px (camada a 4×).

  pegou_v11.py SAIDA [--ks D1:5,D1:10,D2:113] [--alarga 7,7] [--cond 1.0]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_v9 as v9, pegou_v10 as v10  # noqa: E402
rp = v9.rp

COND = 1.0
GAPS = {("P", "e"): 2, ("e", "g"): 4, ("g", "o"): 4.7, ("o", "u"): 4.7, ("u", "!"): 7}   # vãos do desenho (px do Figma)
O_NOVO = None
MEDIDAS = {}
AJUSTE = Path(__file__).resolve().parents[1] / "_intermediarias/pegou_v11/ajuste_ref5.json"   # ajuste_letras_ref5.py
F = 8            # resolução da montagem: 8 px por px da ref5
MODO = "ref5"    # "ref5": medidas/posições de cada letra = as da ref5; "figma": vãos do desenho (1ª tentativa)
ESPACOS = {"ref5": range(0, 81, 2), "figma": range(-60, 61, 2)}


def palavra_ref5(espaco, corte_haste, gancho, texto="Pegou!"):
    """cada letra (contorno de alta resolução) com a escala h/v e a posição ajustadas à mesma letra da ref5; `espaco`
    (px da montagem) abre só o vão e–g (as duas se tocam na ref5)"""
    import json
    aj = json.loads(AJUSTE.read_text())
    S0 = 1 / 1.930
    pP = aj["P"]
    base = int(round((pP["ty"] + v9.GLIFOS["P"][0].shape[0] * S0 * pP["sy"]) * F))
    big = np.zeros((74 * F + 8 * F, 210 * F + 100 * F), np.float32)
    desloc = 0
    for ch in texto:
        g = O_NOVO[0] if ch == "o" else v9.GLIFOS[ch][0]
        p = aj[ch]
        if ch == "g":
            desloc = espaco
        w = max(1, int(round(g.shape[1] * S0 * p["sx"] * F))); h = max(1, int(round(g.shape[0] * S0 * p["sy"] * F)))
        gs = cv2.resize(g, (w, h), interpolation=cv2.INTER_AREA)
        x = p["tx"] * F + desloc; y = p["ty"] * F
        M = np.float32([[1, 0, x - int(x)], [0, 1, y - int(y)]])
        gs = cv2.warpAffine(gs, M, (w + 1, h + 1), flags=cv2.INTER_LINEAR)
        xi, yi = int(x), int(y)
        big[yi:yi + h + 1, xi:xi + w + 1] = np.maximum(big[yi:yi + h + 1, xi:xi + w + 1], gs)
    return big, base, {}


def palavra_v11(espaco, corte_haste, gancho, texto="Pegou!"):
    PT = rp.PT
    s = 0.70 * PT / 88.0
    base = PT * 3 // 2
    x = PT // 4
    big = np.zeros((PT * 2, int(PT * 4.5 + espaco * 8)), np.float32)
    ant = None
    for ch in texto:
        g, gx0, gy0 = O_NOVO if ch == "o" else v9.GLIFOS[ch]
        if ant is not None:
            x += GAPS.get((ant, ch), 4) * s + espaco
        gs = cv2.resize(g, (max(1, int(round(g.shape[1] * s))), max(1, int(round(g.shape[0] * s)))), interpolation=cv2.INTER_CUBIC)
        gs = np.clip(cv2.GaussianBlur(gs, (0, 0), s * 0.35), 0, 1)
        y = int(round(base - (v9.BASE_SRC - gy0) * s))
        xi = int(round(x))
        big[y:y + gs.shape[0], xi:xi + gs.shape[1]] = np.maximum(big[y:y + gs.shape[0], xi:xi + gs.shape[1]], gs)
        x += gs.shape[1]
        ant = ch
    return big, base, {}


def centro_visual(m):
    """(x, y): x = média do meio da caixa com o centroide (horizontal); y = centroide — em px de 1× (m 128×128 ou 4×)"""
    ys, xs = np.where(m)
    return ((xs.min() + xs.max() + 1) / 2 + xs.mean() + 0.5) / 2, ys.mean() + 0.5


def camada_v11(est, ESP_MIN, corte_haste, gancho, desce, K=4):
    mx0, my0, mx1, my1 = est["caixa_miolo"]
    X0, X1 = mx0 - rp.ALARGA[0], mx1 + rp.ALARGA[1]
    Wk = (X1 - X0) * K
    pal = palavra_ref5 if MODO == "ref5" else palavra_v11
    for espaco in ESPACOS[MODO]:
        big, base, _ = pal(espaco, corte_haste, gancho)
        ys_, xs_ = np.where(big > 0.5)
        topo, pe = ys_.min(), ys_.max() + 1
        mm = big[topo:pe, xs_.min():xs_.max() + 1]
        sx = Wk / mm.shape[1]
        alt = int(round(mm.shape[0] * sx / COND))
        mm = cv2.resize(mm, (Wk, alt), interpolation=cv2.INTER_AREA)
        um = cv2.resize(mm, (Wk // K, max(1, alt // K)), interpolation=cv2.INTER_AREA) > 0.35
        n, lab = cv2.connectedComponents(um.astype(np.uint8), connectivity=8)
        if n - 1 < 7:
            continue
        dmin = 99.0
        for i in range(1, n):
            di = cv2.distanceTransform((lab != i).astype(np.uint8), cv2.DIST_L2, 3)
            dmin = min(dmin, float(di[(lab > 0) & (lab != i)].min()))
        if dmin >= ESP_MIN:
            break
    # posição: centro visual do "Get!" (máscara da letra JP medida pelo estilo)
    gx, gy = centro_visual(est["miolo"])
    m4 = mm > 0.5
    ys4, xs4 = np.where(m4)
    px = (((xs4.min() + xs4.max() + 1) / 2 + xs4.mean() + 0.5) / 2) / K       # relativo ao canto do bloco, em px de 1×
    py = (ys4.mean() + 0.5) / K
    x0k = int(round((gx - px) * K))
    y0k = int(round((gy - py) * K))
    # limites: contorno + sombra dentro do quadro
    marg = int(np.ceil(est["espessura"] + 1)) * K
    x0k = min(max(x0k, marg), 128 * K - marg - Wk)
    y0k = min(y0k, 128 * K - marg - alt)
    letra = np.zeros((128 * K, 128 * K), np.float32)
    letra[y0k:y0k + alt, x0k:x0k + Wk] = mm
    dist = cv2.distanceTransform(((letra < 0.5) * 255).astype(np.uint8), cv2.DIST_L2, 5)
    forma = np.maximum(np.clip(est["espessura"] * K - dist + 0.5, 0, 1), letra)
    reduz = lambda m: cv2.resize(m, (128, 128), interpolation=cv2.INTER_AREA)
    cl = reduz(letra)
    cx, cy = centro_visual(cl > 0.5)
    cap = (base - topo) * sx / K
    info = dict(espaco=espaco, dmin=round(dmin, 2), cond=COND, cap=round(cap, 1), alt_palavra=round(alt / K, 1),
                desloc_x=round(x0k / K - X0, 2), centro_get=(round(gx, 2), round(gy, 2)), centro_pegou=(round(cx, 2), round(cy, 2)))
    MEDIDAS[est["k"]] = info
    return cl, reduz(forma), info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--ks", default="D1:5,D1:10,D2:113")
    ap.add_argument("--alarga", default="7,7"); ap.add_argument("--cond", type=float, default=1.0)
    ap.add_argument("--modo", default="ref5", choices=["ref5", "figma"])
    a = ap.parse_args()
    global COND, O_NOVO, MODO
    COND, MODO = a.cond, a.modo
    v9.GLIFOS.update(v9._extrai())
    al, ox, oy, _ = v10.o_novo()
    O_NOVO = (al, ox, oy)
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    rp.camada = camada_v11
    for item in a.ks.split(","):
        disco, k = item.split(":")
        sys.argv = ["refazer_pegou.py", disco[1], str(sai / disco), "--ks", k, "--fonte", "nunito", "--alarga", a.alarga]
        rp.main()


if __name__ == "__main__":
    main()
