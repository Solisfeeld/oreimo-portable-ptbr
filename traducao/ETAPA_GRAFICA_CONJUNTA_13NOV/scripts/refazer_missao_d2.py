#!/usr/bin/env python3
"""Etapa gráfica (lote 7): bd_mclear.gim / bd_mlost.gim do DISCO 2 ("Missão Cumprida!" / "Missão Fracassada!").

  build/venv/bin/python refazer_missao_d2.py RECURSO SAIDA.png --topo FONTE:CORPO --baixo FONTE:CORPO [--incl X] [--dx-baixo N]

Referência = o JP do Disco 2 (256×104). Medido:
  * duas linhas com estilos distintos, alinhadas à esquerda em x ≈ 11: em cima, 「ミッション成功/失敗」 em letreiro
    caligráfico de pincel (y 11–55); embaixo, "Success!"/"Failure!" em letreiro arredondado muito pesado e inclinado
    (y ≈ 57–81);
  * letras brancas (255) sem contorno duro; brilho externo de ~9 px com alfa por distância à letra
    246/218/186/149/103/69/43/24/12/6 (1–10 px) e cor que vai do tom forte junto da letra ao claro na ponta
    (rosa em mclear, azul em mlost; tabela PERFIL abaixo, medida no JP);
PT: "Missão" na linha de cima (fonte de pincel, como o katakana) e "Cumprida!"/"Fracassada!" na de baixo (fonte
arredondada pesada inclinada, como "Success!"/"Failure!") — cada palavra no estilo da linha JP que ocupa.
Superamostragem 4×; cores levadas à paleta do JP (256 cores, P8).
"""
import argparse
import glob
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
FT = Path("/home/mike/Documentos/Oreimo/ferramentas/fontes")
FONTES = {"kaushan": FT / "kaushanscript/KaushanScript-Regular.ttf", "knewave": FT / "knewave/Knewave-Regular.ttf",
          "mpr_black": FT / "mplusrounded1c/MPLUSRounded1c-Black.ttf", "marker": FT / "permanentmarker/PermanentMarker-Regular.ttf",
          # v2 (pedido do Mike, 15/11): a referência é o "Success!"/"Failure!" do próprio JP (Gill Sans Ultra Bold ou similar,
          # fonte comercial ausente). Bowlby One (OFL, Google Fonts) foi a mais próxima entre 13 fontes pesadas medidas
          # (IoU 0,53; tinta 0,98× em "Success!") — arquivo e licença em fontes_experimentais/
          "bowlby": E / "fontes_experimentais/BowlbyOne-Regular.ttf"}
TEXTO = {"bd_mclear": ("Missão", "Cumprida!"), "bd_mlost": ("Missão", "Fracassada!"),
         # lote 8: as 4 faixas do JP do Disco 2 usam a mesma tipografia ("Start!", "Success!", "Failure!", "Complete!") →
         # o mesmo tratamento nas outras duas (textos PT já usados na candidata), cada uma com o brilho do seu JP
         "bd_mstart": ("Missão", "Iniciada!"), "bd_mcomp": ("Missão", "Completa!")}
CAIXA_ALTA_TOPO = False
DIST = [0.5, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
SS = 4


LINHA_INGLESA = False


def perfil(jp):
    """(distância, R, G, B, alfa) do brilho JP, medido em volta das letras brancas (v2: só da linha inglesa, y ≥ 56)"""
    let = (jp[..., :3].min(2) > 235) & (jp[..., 3] > 230)
    if LINHA_INGLESA:
        let[:56] = False
    d = cv2.distanceTransform((~let).astype(np.uint8), cv2.DIST_L2, 5)
    tab = []
    for d0 in DIST:
        sel = (np.abs(d - d0) <= 0.5) & ~let
        if LINHA_INGLESA:
            sel[:56] = False
        px = jp[sel].astype(float)
        op = px[px[:, 3] > 20]
        cor = np.median(op[:, :3], 0) if len(op) else tab[-1][1:4]
        tab.append((d0, *cor, np.median(px[:, 3]) if d0 >= 1 else 255.0))
    tab.append((12.0, *tab[-1][1:4], 0.0))
    return np.array(tab)


def linha(texto, fonte, corpo, incl, x0, ybase, W, H):
    f = ImageFont.truetype(str(FONTES[fonte]), int(corpo * SS))
    m = Image.new("L", (W * SS, H * SS), 0)
    ImageDraw.Draw(m).text((x0 * SS, ybase * SS), texto, font=f, fill=255, anchor="ls")
    if incl:
        m = m.transform(m.size, Image.AFFINE, (1, incl, -incl * ybase * SS, 0, 1, 0), Image.BICUBIC)
    return np.array(m)


APERTO = None      # v4: distância mínima entre letras vizinhas, em corpos (ex.: 0.03 ≈ 1 px no corpo 32)


def linha_apertada(texto, fonte, corpo, x0, ybase, W, H):
    """como linha(), mas cada letra é encaixada na anterior com a distância mínima APERTO entre os traços (medida linha
    a linha, com tolerância vertical de 3 % do corpo), nunca mais aberta que o avanço natural da fonte — as letras não
    são deformadas; só o espaçamento muda (como o "Failure!" do JP, de letras bem juntas)"""
    f = ImageFont.truetype(str(FONTES[fonte]), int(corpo * SS))
    m = np.zeros((H * SS, W * SS), np.uint8)
    x, prev, pch = float(x0 * SS), None, None
    k = max(1, int(corpo * SS * 0.03))
    for ch in texto:
        g = Image.new("L", (W * SS, H * SS), 0)
        ImageDraw.Draw(g).text((0, ybase * SS), ch, font=f, fill=255, anchor="ls")
        g = np.array(g)
        if prev is not None:
            nat = x + f.getlength(pch)
            b = g > 127
            rd = np.array([np.where(r)[0].max() if r.any() else -10 ** 6 for r in prev])
            le = np.array([np.where(r)[0].min() if r.any() else 10 ** 6 for r in b])
            rdm = np.array([rd[max(0, i - k):i + k + 1].max() for i in range(len(rd))])
            x = min(nat, (rdm - le).max() + APERTO * corpo * SS)
        d = int(round(x))
        g = np.roll(g, d, 1)
        g[:, :d] = 0
        m = np.maximum(m, g)
        prev, pch = g > 127, ch
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("recurso"); ap.add_argument("saida")
    ap.add_argument("--topo", required=True); ap.add_argument("--baixo", required=True)
    ap.add_argument("--incl-topo", type=float, default=0.0); ap.add_argument("--incl", type=float, default=0.18)
    ap.add_argument("--base-topo", type=float, default=50); ap.add_argument("--base-baixo", type=float, default=82)
    ap.add_argument("--x", type=float, default=11); ap.add_argument("--dx-baixo", type=float, default=0)
    ap.add_argument("--topo-caixa-alta", action="store_true")
    ap.add_argument("--linha-inglesa", action="store_true", help="v2: brilho medido só em volta de Success!/Failure!")
    ap.add_argument("--aperto", type=float, default=None, help="v4: encaixe das letras com essa distância mínima (em corpos)")
    ap.add_argument("--esquerda", type=float, default=None, help="v5: coluna onde começa a tinta das duas linhas (margem do JP)")
    ap.add_argument("--centro", type=float, default=None, help="v3: centra a caixa de tinta do conjunto nesse x")
    ap.add_argument("--alinhar-esquerda", action="store_true", help="v3: as duas linhas começam na mesma coluna")
    ap.add_argument("--desloc-brilho", type=float, default=0.0, help="soma à distância (px): ajusta o perfil medido ao do JP")
    a = ap.parse_args()
    global LINHA_INGLESA, APERTO, linha
    LINHA_INGLESA = a.linha_inglesa
    APERTO = a.aperto
    if APERTO is not None:
        _l0 = linha
        linha = lambda t, f_, c, incl, x0, yb, W_, H_: linha_apertada(t, f_, c, x0, yb, W_, H_)
    jp = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d2/jp/*__{a.recurso}.gim.png"))[0]).convert("RGBA"))
    H, W = jp.shape[:2]
    tab = perfil(jp)
    t1, t2 = TEXTO[a.recurso]
    if a.topo_caixa_alta:
        t1 = t1.upper()
    ft, ct = a.topo.split(":"); fb, cb = a.baixo.split(":")
    m = np.maximum(linha(t1, ft, float(ct), a.incl_topo, a.x, a.base_topo, W, H),
                   linha(t2, fb, float(cb), a.incl, a.x + a.dx_baixo, a.base_baixo, W, H))
    if a.alinhar_esquerda:
        # v3: as duas linhas começam na MESMA coluna de tinta (como no JP, x ≈ 11 nas duas)
        l1 = linha(t1, ft, float(ct), a.incl_topo, a.x, a.base_topo, W, H)
        l2 = linha(t2, fb, float(cb), a.incl, a.x, a.base_baixo, W, H)
        e1, e2 = np.where((l1 > 127).any(0))[0].min(), np.where((l2 > 127).any(0))[0].min()
        l2 = np.roll(l2, int(e1 - e2), 1)
        m = np.maximum(l1, l2)
    if a.esquerda is not None:
        # v5 (correção de orientação do Mike, 15/11): a TINTA das duas linhas começa nessa coluna — a margem esquerda
        # da composição japonesa (x 10–12 nos 4 letreiros) —, igual nos quatro; as pontas direitas variam
        xs_ = np.where((m > 127).any(0))[0]
        m = np.roll(m, int(round(a.esquerda * SS - xs_.min())), 1)
    if a.centro is not None:
        # v3: o conjunto (caixa de tinta das duas linhas) centrado no eixo do conjunto JP (x 129)
        xs_ = np.where((m > 127).any(0))[0]
        m = np.roll(m, int(round(a.centro * SS - (xs_.min() + xs_.max() + 1) / 2)), 1)
    cob = cv2.resize(m.astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)
    d4 = cv2.distanceTransform((m < 128).astype(np.uint8), cv2.DIST_L2, 5) / SS
    dist = cv2.resize(d4, (W, H), interpolation=cv2.INTER_AREA) + a.desloc_brilho
    halo = np.stack([np.interp(dist, tab[:, 0], tab[:, k]) for k in range(1, 5)], -1)
    halo[..., 3] = np.where(dist > 11.5, 0, halo[..., 3])
    # degradê horizontal do brilho, medido no JP: cor do brilho junto da letra (1,5–4 px) por faixa de 16 colunas,
    # aplicada como desvio sobre a cor média, com peso 1 até 4 px da letra e 0 a partir de 8 px
    let_j = (jp[..., :3].min(2) > 235) & (jp[..., 3] > 230)
    dj = cv2.distanceTransform((~let_j).astype(np.uint8), cv2.DIST_L2, 5)
    perto = (dj >= 1.5) & (dj <= 4) & ~let_j & (jp[..., 3] > 100)
    cent, cols = [], []
    for x0 in range(0, W, 16):
        mm = perto.copy(); mm[:, :x0] = False; mm[:, x0 + 16:] = False
        if mm.sum() >= 10:
            cent.append(x0 + 8); cols.append(np.median(jp[mm][:, :3].astype(float), 0))
    cols = np.array(cols); media = cols.mean(0)
    desvio = np.stack([np.interp(np.arange(W), cent, cols[:, k] - media[k]) for k in range(3)], -1)
    peso = np.clip((8 - dist) / 4, 0, 1)[..., None]
    halo[..., :3] = np.clip(halo[..., :3] + desvio[None] * peso, 0, 255)
    out = np.zeros((H, W, 4))
    c = cob[..., None]
    out[..., :3] = 255 * c + halo[..., :3] * (1 - c)
    out[..., 3] = 255 * c + halo[..., 3:4][..., 0][..., None][..., 0] * (1 - c[..., 0]) if False else 255 * cob + halo[..., 3] * (1 - cob)
    o = out.round().clip(0, 255).astype(np.uint8)
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    flat = o.reshape(-1, 4).astype(float)
    un, inv = np.unique(flat, axis=0, return_inverse=True)
    idx = ((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    o = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8)
    o[o[..., 3] == 0] = 0
    Image.fromarray(o, "RGBA").save(a.saida)
    let = cob > 0.5
    ys, xs = np.where(let)
    vis = o[..., 3] > 8
    vy, vx = np.where(vis)
    print(f"{Path(a.saida).name}: letras x {xs.min()}–{xs.max()} y {ys.min()}–{ys.max()} | brilho visível x {vx.min()}–{vx.max()} y {vy.min()}–{vy.max()} "
          f"(textura {W}×{H}) | cores {len(np.unique(o.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
