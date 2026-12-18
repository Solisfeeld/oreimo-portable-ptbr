#!/usr/bin/env python3
"""Etapa gráfica (lote 8): "Pegou!" dos cut-ins CUT_ORN (Disco 1: 1–64; Disco 2: 100–155) com o "g" compacto.

  build/venv/bin/python refazer_pegou.py DISCO PASTA_SAIDA [--ks 5,130] [--corte-haste U] [--gancho F] [--desce PX]
                                         [--espaco-min PX] [--variante NOME]

Diagnóstico (M+ Rounded 1c Black, a fonte aprovada em 25/10, medida a 400 pt):
  * a descendente do "g" ocupa 91 das 388 unidades de altura da palavra; como a palavra inteira (topo do P até o
    pé do g) é encaixada na altura do "Get!" (que não tem descendente), o P/e/o/u ficam com só 76 % da altura do "Get!"
    e a linha de base sobe ~10 px acima da do "Get!";
  * a descendente = 33 unidades de haste sozinha (entre o fim da barriga e o começo do gancho) + 60 de gancho.
"g" compacto (esta versão): a mesma letra da fonte, sem redesenho livre:
  * remove U unidades da faixa de haste sozinha (a barriga e o gancho não mudam de forma);
  * achata o gancho na vertical pelo fator F (só o gancho; F = 1 mantém);
  * a palavra é encaixada com o topo do P no topo do "Get!" e a linha de base na base do "Get!"; a descendente
    compacta pode passar até PX pixels abaixo da caixa do "Get!" (há espaço livre para contorno e sombra: medido);
  * espaçamento: o menor em que as massas das letras não se tocam (≥ ESPACO_MIN px a 1×; só o contorno branco se
    sobrepõe, regra do Mike de 25/10), o que reduz a condensação horizontal.
Contorno, sombra, degradê e transparência: exatamente os do gerador aprovado (ornamentos.estilo_get / _compor_get e,
no Disco 2, disco2_imagens.estilo_get_d2 / _compor_get_d2), medidos em cada "Get!" do próprio disco.
Exceção: Disco 1 CUT_ORN47 (fonte condensada + edição pixel a pixel do Mike, 25/10) não é gerado aqui.
Saída: PASTA_SAIDA/CUT_ORNk.png (RGBA, 256 cores). Não grava em build/ nem nas pastas oficiais.
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
FONTE = ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf"
# v4 (pedido do Mike, 15/11): fonte do mesmo desenho do "Get!" JP. Medido (sobreposição de "Get!" na mesma caixa):
# Nunito Black 0,742 · Nunito ExtraBold 0,738 · Fredoka Bold 0,704 · … · M+ Rounded Black (v2/v3) 0,525 — OFL,
# em fontes_experimentais/arredondadas/
FONTES_PEGOU = {"mplus": (FONTE, None),
                "nunito": (ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/fontes_experimentais/arredondadas/Nunito[wght].ttf", "Black")}
FONTE_SEL = "mplus"


def abre_fonte(tam):
    p, var = FONTES_PEGOU[FONTE_SEL]
    f = ImageFont.truetype(str(p), tam)
    if var:
        f.set_variation_by_name(var)
    return f
PT = 400          # corpo de desenho (unidades = pixels a 400 pt)
TEXTO = "Pegou!"
CONTRASTE = (0.0, 0.0)   # (px a engrossar na horizontal, px a afinar na vertical) — v3: (1,25; 1,0)


def glifo(ch, f):
    m = Image.new("L", (PT * 2, PT * 2), 0)
    ImageDraw.Draw(m).text((PT // 2, PT * 3 // 2), ch, font=f, fill=255, anchor="ls")
    return np.array(m).astype(np.float32) / 255, PT * 3 // 2          # máscara, linha de base (linha da imagem)


def compactar_g(m, base, corte_haste, gancho):
    """remove `corte_haste` linhas da faixa de haste sozinha e achata o gancho pelo fator `gancho`"""
    b = m > 0.5
    linhas = []
    for y in range(m.shape[0]):
        x = np.flatnonzero(np.diff(np.r_[0, b[y].astype(int), 0]))
        linhas.append(len(x) // 2)
    linhas = np.array(linhas)
    ys = np.where(linhas > 0)[0]
    # faixa de haste sozinha: abaixo da linha de base − 10, linhas com uma só corrida, até o gancho (corrida larga)
    larg = np.array([b[y].sum() for y in range(m.shape[0])])
    haste = int(np.median(larg[base - 2:base + 3]))
    y = base - 8
    while larg[y] > 1.4 * haste or linhas[y] != 1:      # sai do fim da barriga
        y += 1
    h0 = y
    while larg[y] <= 1.25 * haste:
        y += 1
    h1 = y                                              # começo do gancho
    corte = min(corte_haste, h1 - h0 - 2)
    meio = (h0 + h1) // 2
    sup, inf = m[:meio - corte // 2], m[meio - corte // 2 + corte:]
    # gancho: achatado na vertical a partir de h1 (já deslocado)
    h1n = h1 - corte - (meio - corte // 2)
    g_topo, g_baixo = inf[:h1n], inf[h1n:]
    fim = int(np.where(g_baixo.max(1) > 0.02)[0].max()) + 1
    nova = max(1, int(round(fim * gancho)))
    g_baixo = np.concatenate([cv2.resize(g_baixo[:fim], (m.shape[1], nova), interpolation=cv2.INTER_AREA),
                              np.zeros((m.shape[0], m.shape[1]), np.float32)])
    out = np.concatenate([sup, g_topo, g_baixo])[:m.shape[0]]
    return out, dict(haste_sozinha=int(h1 - h0), cortado=int(corte), gancho=int(fim), gancho_novo=nova,
                     pe_antes=int(ys.max() - base), pe_depois=int(np.where(out.max(1) > 0.5)[0].max() - base))


def palavra(espaco, corte_haste, gancho):
    """máscara grande da palavra (float 0–1), linha de base, info do g"""
    f = abre_fonte(PT)
    W = int(f.getlength(TEXTO) + PT + espaco * 8)
    H = PT * 2
    big = np.zeros((H, W), np.float32)
    x = PT // 4
    info = {}
    for ch in TEXTO:
        m, base = glifo(ch, f)
        if ch == "g" and (corte_haste or gancho != 1):
            m, info = compactar_g(m, base, corte_haste, gancho)
        dx = int(round(x - PT // 2))
        src = m[:, max(0, -dx):]
        big[:, max(0, dx):max(0, dx) + src.shape[1]] = np.maximum(big[:, max(0, dx):max(0, dx) + src.shape[1]],
                                                                  src[:, :W - max(0, dx)])
        x += f.getlength(ch) + espaco
    return big, PT * 3 // 2, info


def camada(est, ESP_MIN, corte_haste, gancho, desce, K=4):
    """como ornamentos.camada_pegou, com o g compacto e a linha de base na base do "Get!" """
    mx0, my0, mx1, my1 = est["caixa_miolo"]
    for espaco in range(-60, 61, 4):
        big, base, info = palavra(espaco, corte_haste, gancho)
        b = big > 0.5
        ys_, xs_ = np.where(b)
        topo, pe = ys_.min(), ys_.max() + 1
        alt_cap = base - topo                            # topo do P → linha de base
        esc_y = (my1 - my0) * K / alt_cap                # P/e/o/u na altura do "Get!"
        desc_px = (pe - base) * esc_y / K
        # a descendente cabe até `desce` px abaixo da caixa; se não couber, a palavra encolhe só o necessário
        if desc_px > desce:
            esc_y = (my1 - my0 + desce) * K / (pe - topo)
        alt = int(round((pe - topo) * esc_y)) + 2 * int(round(CONTRASTE[1] * K))   # v3: a erosão vertical come V px em cima e embaixo
        mm = big[topo:pe, xs_.min():xs_.max() + 1]
        mm = cv2.resize(mm, ((mx1 - mx0) * K, alt), interpolation=cv2.INTER_AREA)
        if CONTRASTE != (0.0, 0.0):
            # v3 (pedido do Mike, 15/11): o "Get!" JP tem hastes verticais grossas (~9 px) e traços horizontais finos
            # (4–6 px); a palavra comprimida na horizontal ficava ao contrário (hastes 6, horizontais 8,5). Morfologia
            # direcional a 4×: engrossa só na horizontal (hastes) e afina só na vertical (traços horizontais)
            hx, vy = CONTRASTE
            if hx > 0:
                mm = cv2.dilate(mm, np.ones((1, 2 * int(round(hx * K)) + 1), np.uint8))
            if vy > 0:
                mm = cv2.erode(mm, np.ones((2 * int(round(vy * K)) + 1, 1), np.uint8))
        um = cv2.resize(mm, (mx1 - mx0, max(1, alt // K)), interpolation=cv2.INTER_AREA) > 0.35
        n, lab = cv2.connectedComponents(um.astype(np.uint8), connectivity=8)
        if n - 1 < 7:
            continue
        # distância mínima entre massas de letras diferentes (1×)
        dmin = 99.0
        for i in range(1, n):
            di = cv2.distanceTransform((lab != i).astype(np.uint8), cv2.DIST_L2, 3)
            outros = (lab > 0) & (lab != i)
            dmin = min(dmin, float(di[outros].min()))
        if dmin >= ESP_MIN:
            break
    letra = np.zeros((128 * K, 128 * K), np.float32)
    y0 = my0 * K - int(round(CONTRASTE[1] * K))
    letra[y0:y0 + alt, mx0 * K:mx1 * K] = mm[:128 * K - y0]
    dist = cv2.distanceTransform(((letra < 0.5) * 255).astype(np.uint8), cv2.DIST_L2, 5)
    forma = np.maximum(np.clip(est["espessura"] * K - dist + 0.5, 0, 1), letra)
    reduz = lambda m: cv2.resize(m, (128, 128), interpolation=cv2.INTER_AREA)
    info.update(espaco=espaco, dmin=round(dmin, 2), alt_palavra=round(alt / K, 1), cap=round(alt_cap * esc_y / K, 1),
                desc=round((pe - base) * esc_y / K, 1), cond=round((mx1 - mx0) * K / mm.shape[1] * 0 + ((mx1 - mx0) * K / (xs_.max() - xs_.min() + 1)) / esc_y, 3))
    return reduz(letra), reduz(forma), info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("disco"); ap.add_argument("saida")
    ap.add_argument("--ks"); ap.add_argument("--corte-haste", type=int, default=24)
    ap.add_argument("--gancho", type=float, default=0.85); ap.add_argument("--desce", type=float, default=None)
    ap.add_argument("--espaco-min", type=float, default=1.0)
    ap.add_argument("--fonte", default="mplus", choices=["mplus", "nunito"])
    ap.add_argument("--contraste", default="0,0", help="v3: 'H,V' — engrossa as hastes H px e afina os traços horizontais V px")
    a = ap.parse_args()
    global CONTRASTE, FONTE_SEL
    CONTRASTE = tuple(float(v) for v in a.contraste.split(","))
    FONTE_SEL = a.fonte
    if a.disco == "2":
        import disco2_imagens as d2
        import ornamentos as o
        ks, bases = list(d2.CUTS), {k: d2.sim_nao(k, t)[0] for k, t in d2.SIM_NAO.items()}
        desce = 1.0 if a.desce is None else a.desce
        artes = {}
    else:
        import ornamentos as o
        ks = [k for k in range(1, 65) if k != 47]
        limpa29 = o.novo(so_base=True)
        bases, artes = {29: limpa29}, {29: limpa29}
        desce = 2.0 if a.desce is None else a.desce
    if a.ks:
        ks = [int(k) for k in a.ks.split(",")]
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    for k in ks:
        est = o.estilo_get(k, artes.get(k))
        cl, cf, info = camada(est, a.espaco_min, a.corte_haste, a.gancho, desce)
        P = o._compor_get(est, cl, cf, o._pm(bases.get(k, o.grande(k))) / 255)
        im = Image.fromarray(o._de_pm(P * 255), "RGBA")
        im = im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        nome = f"CUT_ORN{k:02d}.png" if a.disco == "1" else f"CUT_ORN{k}.png"
        im.save(sai / nome)
        print(nome, info)


if __name__ == "__main__":
    main()
