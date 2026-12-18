#!/usr/bin/env python3
"""D2 Records 102/103 — "ALUNA DO / FUNDAMENTAL" e "ALUNA DO / ENSINO MÉDIO" com a estrutura e o acabamento do EN
(pedido do Mike, 18/11: mesma altura de letra, mesmo efeito, mesma nitidez, mesma entrelinha e mesmo spray do EN).

Método (tudo medido no próprio EN, image_ornament ORN102/103 do D2 EN):
  1. decomposição por pixel do EN em 3 camadas — spray (cor única C, alfa Ab), brilho escuro (cor Cg, alfa ag) e texto
     branco: fora do texto, P = Cg·ag + C·q e A = ag + q (q = Ab·(1−ag)) → sistema linear por pixel; a direção de Cg−C
     sai da SVD dos pixels de brilho e a escala, do limite ag ≤ A;
  2. fonte: Saira (OFL; Eurostile-like) com eixos ajustados ao "MIDDLE / SCHOOLER" do EN: largura 110, peso 575,
     altura de versal 16,25 px — reproduz o desenho, o peso e o antisserrilhado das letras do EN;
  3. spray = polinômio 2D (grau 8) ajustado ao alfa do spray do EN, com a marca d'água ("MIDDLE"/"HIGH" na mesma
     Saira, posição/corpo/fator de alfa ajustados) com alfa CONSTANTE nas letras (EN: 64): Ab = F·(1 − mw) + f·mw;
  4. brilho = s·Gauss(dilata(texto, r), σ), (r, σ, s) ajustados ao mapa ag do EN;
  5. VALIDAÇÃO: o EN é recomposto pelo mesmo método (texto e marca na Saira) e comparado ao EN original;
  6. PT: mesmas linhas do EN (mesma altura, mesmo topo de cada linha → mesma entrelinha), linha 1 centrada como
     "MIDDLE"/"HIGH", linha 2 na caixa de "SCHOOLER" (3 px de margem); se a linha não couber, primeiro o espaço entre
     letras desce até 1 px e depois a LARGURA DESENHADA da fonte (eixo wdth da Saira — sem distorção, altura intacta),
     a mesma nas duas linhas e nos dois ícones; marca d'água PT com os mesmos corpo/posição/alfa do EN;
  7. uma rasterização (8×8 amostras por pixel) e quantização P8 (≤ 256 cores).
Saídas em candidatas/d2/records/aluna_en/: ORN102_ornament.png, ORN103A_ornament.png (marca MÉDIO),
ORN103B_ornament.png (marca ENSINO), medidas.json, validacao_EN.json.
  build/venv/bin/python aluna_en.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.optimize import minimize

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en"
FONTE = ROOT / "ferramentas/fontes/saira/Saira[wdth,wght].ttf"
SAI = OUT / "candidatas/d2/records/aluna_en"
K = 8
WD, WG, CAP = 110.0, 575.0, 16.25            # eixos e altura de versal ajustados ao EN (ver ajuste_fonte())
LINHAS_EN = {102: ("MIDDLE", "SCHOOLER"), 103: ("HIGH", "SCHOOLER")}
MARCA_EN = {102: "MIDDLE", 103: "HIGH"}
HASTE_HIGH = 7.0                             # haste das letras da marca HIGH no EN 103 (medida nos pixels)
LARG_MARCA_102 = 120.0                       # px da marca FUNDAMENTAL (= ENSINO no 103)
CAP_MARCA_102 = 21.0                         # versal da marca FUNDAMENTAL (rodada 6: a maior com vão > o da rodada 4)
MARGEM_MARCA_102 = 1.0                       # px livres entre a marca FUNDAMENTAL e cada borda (rodada 6; nada fora da textura)
VAO_MARCA = 5.0                              # px entre ENSINO e o acento de MÉDIO (com 2 px o acento parecia do S)
PESO_PT = 636.0                              # peso das letras PT (rodada 4: meio-termo entre 600 e 672; ver main)
MARGEM = 3.0                                 # px livres de cada lado na linha 2 (= SCHOOLER no EN)


# ------------------------------------------------------------------ fonte
def fonte(wd, wg, cap, k=K):
    f = ImageFont.truetype(str(FONTE), 400); f.set_variation_by_axes([wg, wd])
    caph = -f.getbbox("H", anchor="ls")[1]
    f = ImageFont.truetype(str(FONTE), max(1, int(round(400 * cap * k / caph)))); f.set_variation_by_axes([wg, wd])
    return f


def tinta(txt, wd, wg, cap, track, k=K):
    """renderiza a linha (topo da versal em y=0 da área útil) → (máscara alta-res, x da tinta esq./dir. em px da textura)"""
    f = fonte(wd, wg, cap, k)
    W = int((len(txt) + 2) * cap * 1.6 * k); Hh = int(cap * 2.0 * k)
    im = Image.new("L", (W, Hh), 0); d = ImageDraw.Draw(im)
    x = cap * k; base = int(round(cap * 1.4 * k))
    for ch in txt:
        d.text((x, base), ch, font=f, anchor="ls", fill=255); x += f.getlength(ch) + track * k
    a = np.array(im); cols = np.where(a.max(0) > 0)[0]
    return a, cols.min(), cols.max() + 1, base


def cobre(txt, wd, wg, cap, track, ytop, x_esq=None, x_centro=None, k=K, tela=None):
    """cobertura 128×128 da linha; x_esq = onde começa a tinta, ou x_centro = centro da tinta (px da textura)"""
    a, l, r, base = tinta(txt, wd, wg, cap, track, k)
    larg = (r - l) / k
    x0 = x_esq if x_esq is not None else x_centro - larg / 2
    dx = int(round(x0 * k)) - l; dy = int(round(ytop * k)) - (base - int(round(cap * k)))
    T = np.zeros((128 * k, 128 * k), np.float32) if tela is None else tela
    H, W = T.shape
    ys0, xs0 = max(0, -dy), max(0, -dx); yd0, xd0 = max(0, dy), max(0, dx)
    h = min(a.shape[0] - ys0, H - yd0); w = min(a.shape[1] - xs0, W - xd0)
    if h > 0 and w > 0:
        T[yd0:yd0 + h, xd0:xd0 + w] = np.maximum(T[yd0:yd0 + h, xd0:xd0 + w], a[ys0:ys0 + h, xs0:xs0 + w] / 255.0)
    return T, larg, x0


def espessura(wd, wg):
    """(haste vertical = largura do I, barra horizontal = barra de cima do E), px da textura"""
    a, l, r, _ = tinta("I", wd, wg, CAP, 0); h = (r - l) / K
    a, l, r, _ = tinta("E", wd, wg, CAP, 0); col = a[:, l + (r - l) * 3 // 4] > 127; ys = np.where(col)[0]
    run = 1
    while run < len(ys) and ys[run] == ys[0] + run:
        run += 1
    return h, run / K


def reduz(T, k=K):
    return T.reshape(128, k, 128, k).mean((1, 3))


# ------------------------------------------------------------------ decomposição do EN
def decompor(k):
    a = np.array(Image.open(EN / f"image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
    cols, cnt = np.unique(a.reshape(-1, 4)[:, :3].astype(int), axis=0, return_counts=True); C = cols[cnt.argmax()].astype(float)
    A = a[..., 3] / 255; P = a[..., :3] * A[..., None]
    branco = (a[..., :3].min(-1) > 200) & (a[..., 3] > 200)
    D = P - C * A[..., None]
    longe = ~cv2.dilate(branco.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    n = np.linalg.norm(D, axis=-1); cand = longe & (n > 20)
    _, _, vt = np.linalg.svd(D[cand], full_matrices=False); dirv = vt[0] * np.sign(-vt[0].sum())
    proj = (D * dirv).sum(-1)
    lam = float(np.percentile((proj / np.maximum(A, 1e-3))[cand & (A > 0.2)], 99.5))
    Cg = C + dirv * lam
    g = Cg - C
    ag = np.clip((D * g).sum(-1) / (g * g).sum(), 0, 1)
    q = np.clip(A - ag, 0, 1)
    Ab = q / np.maximum(1 - ag, 1e-3)
    valido = ~cv2.dilate(branco.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (ag < 0.9) & (a[..., 3] > 0)
    return dict(a=a, C=C, Cg=Cg, A=A, ag=ag, Ab=Ab, valido=valido, branco=branco)


# ------------------------------------------------------------------ spray (polinômio) + marca d'água
yy, xx = np.mgrid[0:128, 0:128]; U, V = (xx - 63.5) / 64, (yy - 63.5) / 64
GRAU = 8
X = np.stack([U ** i * V ** j for i in range(GRAU + 1) for j in range(GRAU + 1) if i + j <= GRAU], -1)


def ajusta_spray(Ab, ok, mw, f, aparar=True):
    """marca d'água do EN: dentro das letras o alfa do spray é CONSTANTE (f ≈ 64/255), não proporcional:
    Ab = F·(1 − mw) + f·mw  →  F por mínimos quadrados nos pixels com spray visível (1 − mw > 0,5)"""
    sel = ok & (mw < 0.5)
    for _ in range(6 if aparar else 1):        # pixels bem abaixo do modelo = letras da marca real do EN fora da marca modelada → saem do ajuste
        c, *_ = np.linalg.lstsq(X[sel] * (1 - mw[sel])[:, None], (Ab - f * mw)[sel], rcond=None)
        F = X @ c
        sel = ok & (mw < 0.5) & (Ab > F * (1 - mw) + f * mw - 6 / 255)
    usados = sel
    return F, float(np.abs(F * (1 - mw) + f * mw - Ab)[usados].mean())


def marca(txt, p, k=4):
    """p = (versal, x_esq, topo, espaço, largura wdth, estiramento horizontal sx a partir de x_esq, peso wght)"""
    cap, x_esq, ytop, track, wd, sx = p[:6]; wg = p[6] if len(p) > 6 else WG
    T, _, _ = cobre(txt, wd, wg, cap, track, ytop, x_esq=0.0, k=k)
    if abs(sx - 1) > 1e-3:
        T = cv2.resize(T, (int(round(T.shape[1] * sx)), T.shape[0]), interpolation=cv2.INTER_AREA if sx < 1 else cv2.INTER_LINEAR)[:, :128 * k]
    M = np.zeros((128 * k, 128 * k), np.float32); dx = int(round(x_esq * k))
    if dx < 0:                                   # começa antes da borda esquerda: a parte de fora é cortada
        T = T[:, -dx:]; dx = 0
    w = min(T.shape[1], 128 * k - dx); M[:, dx:dx + w] = T[:, :w]
    return reduz(M, k)


def ajusta_marca(k, d):
    """p = [versal, x, topo, espaço, alfa das letras, wdth, sx, wght]"""
    ok = d["valido"]; Ab = d["Ab"]
    def obj(p):
        if not (0.05 < p[4] < 0.6) or not (50 <= p[5] <= 125) or not (0.8 <= p[6] <= 2.0) or not (300 <= p[7] <= 900):
            return 9.0
        return ajusta_spray(Ab, ok, marca(MARCA_EN[k], [p[0], p[1], p[2], p[3], p[5], p[6], p[7]]), p[4], aparar=False)[1]
    best = None
    for cap in (26, 30, 34):
        for ytop in (46, 50, 54):
            for wd in (110, 125):
                for sx in (1.0, 1.3):
                    for wg in (575, 800):
                        p = [cap, 1.0, ytop, 2.0, 0.25, wd, sx, wg]; e = obj(p)
                        if best is None or e < best[0]:
                            best = (e, p)
    r = minimize(obj, best[1], method="Nelder-Mead", options=dict(xatol=0.01, fatol=1e-6, maxiter=2500))
    r = minimize(obj, r.x, method="Nelder-Mead", options=dict(xatol=0.01, fatol=1e-6, maxiter=2500))
    x = [float(v) for v in r.x]
    return [x[0], x[1], x[2], x[3], x[5], x[6], x[7], x[4]], float(r.fun)   # (versal, x, topo, espaço, wdth, sx, wght, alfa das letras)


# ------------------------------------------------------------------ brilho
def brilho(tc, r, sig):
    m = tc if r == 0 else cv2.dilate(tc.astype(np.float32), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), sig)


def ajusta_brilho(tc, d):
    alvo = d["valido"]; y = d["ag"][alvo]
    melhor = None
    for r in (0, 1, 2):
        for sig in np.arange(1.0, 6.01, 0.25):
            b = brilho(tc, r, sig)[alvo]
            s = float((b * y).sum() / max((b * b).sum(), 1e-9))
            for s2 in (s * 0.9, s, s * 1.1, s * 1.2, s * 1.35):
                e = float(((np.clip(s2 * b, 0, 1) - y) ** 2).mean())
                if melhor is None or e < melhor[0]:
                    melhor = (e, r, float(sig), float(s2))
    # refino contínuo de σ e s
    e0, r, sig, s = melhor
    res = minimize(lambda p: float(((np.clip(p[1] * brilho(tc, r, p[0])[alvo], 0, 1) - y) ** 2).mean()), [sig, s], method="Nelder-Mead")
    return dict(r=int(r), sigma=float(res.x[0]), ganho=float(res.x[1]), erro_rms=float(np.sqrt(res.fun)))


# ------------------------------------------------------------------ texto
def linhas_en(k, wd=WD, track=None):
    """posições do EN medidas (caixa da tinta): linha 1 centrada; linha 2 = caixa de SCHOOLER"""
    return dict(ytop=(42.0 - 0.25 + 0.0, 72.0 - 0.0), centro1=64.5 if k == 102 else 64.0, x2=(3.0, 125.0))


def ajusta_texto_en(k, d):
    """topo, centro e espaço entre letras de cada linha do EN (Saira WD/WG/CAP), por busca coordenada (passo até 1/8 px)"""
    a = d["a"]; m = a[..., :3].min(-1)
    m0 = float(np.median(m[d["valido"] & (d["ag"] > 0.3)]))
    cov = np.clip((m - m0) / (255 - m0), 0, 1)
    out = []
    for i, txt in enumerate(LINHAS_EN[k]):
        y0 = 42 if i == 0 else 72
        z = np.zeros((128, 128), bool); z[y0 - 3:y0 + 20, :] = True
        cols = np.where((cov[y0:y0 + 17] > 0.5).any(0))[0]
        p = [float(cols.min() + cols.max() + 1) / 2, float(y0), 1.0]
        def obj(p):
            T, _, _ = cobre(txt, WD, WG, CAP, p[2], p[1], x_centro=p[0])
            return float(np.abs(reduz(T) - cov)[z].mean())
        e = obj(p)
        for passo in (1.0, 0.5, 0.25, 0.125):
            mudou = True
            while mudou:
                mudou = False
                for j in range(3):
                    for sgn in (-1, 1):
                        q = list(p); q[j] += sgn * passo * (0.4 if j == 2 else 1.0)
                        eq = obj(q)
                        if eq < e - 1e-7:
                            p, e, mudou = q, eq, True
        out.append(dict(texto=txt, centro=p[0], ytop=p[1], espaco=p[2], erro=e))
    return out


# ------------------------------------------------------------------ composição
def compor(d, F, f, mw, tc, gl, vazada=False):
    C, Cg = d["C"], d["Cg"]
    # letras da marca: alfa constante f (EN: 64). vazada=True (só a marca em 2 linhas do 103, que avança até onde o spray
    # é mais fraco que no EN): as letras continuam VAZADAS (mais claras que o spray) — min(f, F/2); no miolo (F ≥ 2f) = EN
    Fc = np.clip(F, 0, 1)
    letra = np.minimum(f, 0.5 * Fc) if vazada else f
    Ab = np.clip(F * (1 - mw) + letra * mw, 0, 1)
    ag = np.clip(gl["ganho"] * brilho(tc, gl["r"], gl["sigma"]), 0, 1)
    P = C * Ab[..., None]; A = Ab.copy()
    P = Cg * ag[..., None] + (1 - ag[..., None]) * P; A = ag + (1 - ag) * A
    P = 255 * tc[..., None] + (1 - tc[..., None]) * P; A = tc + (1 - tc) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    return np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8)


def p8(out):
    im = Image.fromarray(out, "RGBA")
    if len(np.unique(out.reshape(-1, 4), axis=0)) <= 256:
        return out
    q = np.array(im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA"))
    pre = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
    err = np.abs(pre(q.astype(float)) - pre(out.astype(float))).max(-1)
    pal = np.unique(q.reshape(-1, 4), axis=0).astype(float)
    for y, x in zip(*np.where(err > 30)):
        dd = np.abs(pre(pal) - pre(out[y, x].astype(float))[None]).max(-1); q[y, x] = pal[dd.argmin()]
    q[q[..., 3] == 0] = (255, 255, 255, 0)
    return q


def texto(linhas_pt, layout, wd, espaco):
    """linha 1 centrada no centro da 1ª linha do EN; linha 2 centrada na caixa de SCHOOLER"""
    T = np.zeros((128 * K, 128 * K), np.float32); caixas = []
    for txt, L in zip(linhas_pt, layout):
        T2 = np.zeros_like(T)
        T2, larg, x0 = cobre(txt, wd, WG, CAP, espaco, L["ytop"], x_centro=L["centro"], tela=T2)
        T = np.maximum(T, T2); caixas.append((x0, larg))
    return reduz(T), caixas


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    med = {}; val = {}
    D = {k: decompor(k) for k in (102, 103)}
    LAY = {}; MAR = {}; SPR = {}; GL = {}
    for k in (102, 103):
        d = D[k]
        LAY[k] = ajusta_texto_en(k, d)
        pm, em = ajusta_marca(k, d); MAR[k] = pm
        mw = marca(MARCA_EN[k], pm[:7], k=K)
        F, ef = ajusta_spray(d["Ab"], d["valido"], mw, pm[7]); SPR[k] = F
        np.save(SAI / f"spray_EN{k}.npy", F)
        tc_en, _ = texto(LINHAS_EN[k], LAY[k], WD, None) if False else (None, None)
        T = np.zeros((128 * K, 128 * K), np.float32)
        for L in LAY[k]:
            T2, _, _ = cobre(L["texto"], WD, WG, CAP, L["espaco"], L["ytop"], x_centro=L["centro"]); T = np.maximum(T, T2)
        tc_en = reduz(T)
        GL[k] = ajusta_brilho(tc_en, d)
        rec = compor(d, F, pm[7], mw, tc_en, GL[k])
        e = d["a"].astype(float); r_ = rec.astype(float)
        pre = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
        dif = np.abs(pre(r_) - pre(e)).max(-1)
        Image.fromarray(rec, "RGBA").save(SAI / f"EN{k}_recomposto_pelo_metodo.png")
        val[k] = dict(cor_spray=d["C"].tolist(), cor_brilho=[round(v, 1) for v in d["Cg"]], linhas_EN=LAY[k],
                      marca_EN=dict(palavra=MARCA_EN[k], versal_px=round(pm[0], 2), x_esq=round(pm[1], 2), topo=round(pm[2], 2), espaco=round(pm[3], 2),
                                    largura_wdth=round(pm[4], 1), estiramento_h=round(pm[5], 3), peso=round(pm[6]), alfa_constante_letras=round(pm[7] * 255, 1), erro_spray_medio=round(em * 255, 2)),
                      brilho=GL[k], recomposicao_vs_EN=dict(dif_media_pre_mult=round(float(dif.mean()), 2), p95=round(float(np.percentile(dif, 95)), 1),
                                                           max=round(float(dif.max()), 1)))
    json.dump(val, open(SAI / "validacao_EN.json", "w"), indent=1, ensure_ascii=False)
    # ---------------- PT
    esp = float(np.mean([L["espaco"] for k in (102, 103) for L in LAY[k]]))           # espaço entre letras do EN
    topo = [float(np.mean([LAY[k][i]["ytop"] for k in (102, 103)])) for i in (0, 1)]
    disp = 128 - 2 * MARGEM
    # peso (rodada 2, 18/11): na rodada 1 o peso subiu para 672 para igualar a haste absoluta do EN, mas com letras ~28 %
    # mais estreitas isso fecha os vãos e deixa o texto mais denso que o EN (densidade de tinta 0,56 × 0,455 do SCHOOLER) —
    # o Mike reprovou ("mais pesado e grosso que o inglês"). Comparação no card composto (575/600/625/672 × EN, 1× e 3×):
    # 575 fica mais fino que o EN; 600 é o mais próximo no conjunto (densidade +2–4 % do EN; haste 2,6 px)
    wg_pt = PESO_PT
    def larg(txt, wd, wg):
        _, l, r, _ = tinta(txt, wd, wg, CAP, esp); return (r - l) / K
    lo, hi = 50.0, WD
    for _ in range(25):
        m = (lo + hi) / 2
        if all(larg(t, m, wg_pt) <= disp for t in ("FUNDAMENTAL", "ENSINO MÉDIO", "ALUNA DO")):
            lo = m
        else:
            hi = m
    wd_pt = round(lo - 0.005, 2)
    # marca d'água (rodada 3, 18/11 — pedido do Mike: FUNDAMENTAL não pode ler "FUN"; espessura = a do HIGH do EN).
    # Medido no EN 103: as letras da marca HIGH têm versal ≈ 30 px e hastes de 7 px (a Saira ajustada dava 11 px — pesada
    # demais). Referência = HIGH na Saira com a largura do EN (wdth 123) e peso que dá haste de 7 px → densidade de tinta
    # dH. As marcas PT (letras mais estreitas) usam o peso que dá a MESMA densidade (mesmo peso visual; a mesma haste
    # absoluta em letra estreita fecha os vãos — como no texto principal). Sem estiramento horizontal (sx = 1).
    def larg_m(txt, wd, wg, cap, track):
        _, l, r, _ = tinta(txt, wd, wg, cap, track, k=4); return (r - l) / 4

    def dens_m(txt, wd, wg, cap, track):
        a, l, r, base = tinta(txt, wd, wg, cap, track, k=4)
        faixa = a[base - int(round(cap * 4)):base] / 255.0
        return float(faixa.sum() / (16 * cap * (r - l) / 4))

    def peso_por(fun, alvo, lo=100.0, hi=900.0):
        for _ in range(14):
            m = (lo + hi) / 2
            if fun(m) < alvo:
                lo = m
            else:
                hi = m
        return (lo + hi) / 2

    pmH = MAR[103]; capH, trH, wdH = pmH[0], pmH[3], pmH[4]
    alvo_l = float((lambda m: np.ptp(np.where((m > 0.5).any(0))[0]) + 1)(marca(MARCA_EN[103], pmH[:7], k=K)))
    wgH = peso_por(lambda w: (lambda a: (a[2] - a[1]) / 4)(tinta("I", wdH, w, capH, 0, k=4)), HASTE_HIGH)
    dH = dens_m("HIGH", wdH, wgH, capH, trH)
    # rodada 4 (pedido do Mike: "meio-termo"): rodada 2 = marca pesada (ENSINO/MÉDIO, wdth 72, peso 839); rodada 3 = densidade
    # do HIGH (fina demais) → alvo = média das duas densidades
    d_r2 = float(np.mean([dens_m(t, 72.0, 839.0, capH, trH) for t in ("ENSINO", "MÉDIO")]))
    dH_alvo = (dH + d_r2) / 2
    ref_high = dict(versal_px=round(capH, 2), largura_wdth=round(wdH, 1), haste_px=HASTE_HIGH, peso_saira=round(wgH), densidade=round(dH, 3),
                    densidade_rodada2=round(d_r2, 3), densidade_alvo_meio_termo=round(dH_alvo, 3))

    def ajusta(txts, cap, track, largura_alvo):
        """wdth para a palavra mais larga ocupar largura_alvo e peso para a densidade dH (iterado)"""
        wd, wg = 80.0, 600.0
        for _ in range(4):
            wg = peso_por(lambda w: np.mean([dens_m(t, wd, w, cap, track) for t in txts]), dH_alvo)
            wd = peso_por(lambda x: max(larg_m(t, x, wg, cap, track) for t in txts), largura_alvo, 50.0, 125.0)
        return wd, wg

    def marca_103(info102=None, palavras=("ENSINO", "MÉDIO")):
        """marca ENSINO / MÉDIO — a da rodada 4 (reafirmada pelo Mike após a rodada 7: "igual à do meio"): versal do HIGH do EN
        (30,24 px), ENSINO na largura do HIGH (≈ 120 px), peso pela densidade meio-termo (0,543), linhas centradas em x = 64,
        bloco centrado na altura da marca do EN, VAO_MARCA px até o acento de MÉDIO. (Rodada 7 — padrão FUNDAMENTAL, 21 px —
        guardada em aluna_en/_rodada7_103_padrao_fundamental/.)"""
        cap, track = capH, trH
        wd_m, wg = ajusta(("ENSINO", "MÉDIO"), cap, track, alvo_l)
        a, l, r, base = tinta("É", wd_m, wg, cap, 0); ys = np.where(a.max(1) > 0)[0]
        acento = (base - int(round(cap * K)) - ys.min()) / K
        centro_en = pmH[2] + cap / 2
        bloco = cap + VAO_MARCA + acento + cap
        y1 = centro_en - bloco / 2; y2 = y1 + cap + VAO_MARCA + acento
        Mw = np.zeros((128, 128), np.float32); geo = []
        # rodada 8: o ORN102 usa esta MESMA marca com as palavras FUNDA / MENTAL (mesma versal, espaço, topos, opacidade).
        # MENTAL não cabe com o wdth do 103 (133,5 px > 126): só o desenho fica mais estreito, o mínimo para a palavra mais
        # larga caber com MARGEM_MARCA_102 px de cada lado, e o peso é recompensado para a haste continuar = a do 103
        if palavras != ("ENSINO", "MÉDIO"):
            haste_ref = larg_m("I", wd_m, wg, cap, 0); lim = 128 - 2 * MARGEM_MARCA_102 - 0.75   # folga: medida a ¼ px
            for _ in range(4):
                if max(larg_m(t, wd_m, wg, cap, track) for t in palavras) > lim:
                    wd_m = peso_por(lambda x: max(larg_m(t, x, wg, cap, track) for t in palavras), lim, 50.0, wd_m)
                wg = peso_por(lambda w: larg_m("I", wd_m, w, cap, 0), haste_ref)
            wd_m = float(int(peso_por(lambda x: max(larg_m(t, x, wg, cap, track) for t in palavras), lim, 50.0, 125.0)))
            while max(larg_m(t, wd_m, wg, cap, track) for t in palavras) > lim:   # o eixo wdth da Saira anda em passos inteiros
                wd_m -= 1.0
        for txt, yt in zip(palavras, (y1, y2)):
            w = larg_m(txt, wd_m, wg, cap, track)
            Mw = np.maximum(Mw, marca(txt, [cap, 64.0 - w / 2, yt, track, wd_m, 1.0, wg], k=K))
            geo.append(dict(palavra=txt, topo=round(yt, 2), base=round(yt + cap, 2), x=[round(64 - w / 2, 1), round(64 + w / 2, 1)], largura=round(w, 1)))
        return Mw, dict(versal_px=round(cap, 2), largura_wdth=round(wd_m, 1), peso=round(wg), espaco_entre_letras=round(track, 2),
                        densidade=round(np.mean([dens_m(t, wd_m, wg, cap, track) for t in palavras]), 3),
                        haste_px=round(larg_m("I", wd_m, wg, cap, 0), 2), acento_px=round(acento, 1), linhas=geo, referencia_HIGH=ref_high)

    def marca_102():
        """FUNDAMENTAL inteira: maior versal (≤ a do HIGH) em que a palavra cabe em 120 px com a densidade do HIGH;
        centrada no card e, na vertical, no vão entre as duas linhas do texto principal (onde a fumaça fica à mostra)"""
        cap = capH
        while cap > 12:
            track = trH * cap / capH
            wg = peso_por(lambda w: dens_m("FUNDAMENTAL", 50.0, w, cap, track), dH_alvo)
            if larg_m("FUNDAMENTAL", 50.0, wg, cap, track) <= LARG_MARCA_102:
                break
            cap -= 0.25
        track = trH * cap / capH
        wd_m, wg = ajusta(("FUNDAMENTAL",), cap, track, LARG_MARCA_102)       # peso da rodada 4 (meio-termo aprovado)
        # rodada 6 (pedido do Mike): marca maior e mais espaçada, ocupando quase toda a largura, ~1 px DENTRO de cada borda
        # (a rodada 5, com corte de 3,5 px fora da textura, foi desautorizada). Desenho mais estreito da fonte (wdth 50,
        # sem estirar), mesmo peso; versal CAP_MARCA_102 = a maior em que altura E vão entre letras superam a rodada 4
        # (19,7 px / 2,5 px → 21 px / 2,6 px); espaço entre letras resolvido para a largura alvo (128 − 2 × margem)
        cap, wd_m = CAP_MARCA_102, 50.0
        alvo = 128 - 2 * MARGEM_MARCA_102
        lo, hi = -3.0, 15.0
        for _ in range(20):
            t = (lo + hi) / 2
            if larg_m("FUNDAMENTAL", wd_m, wg, cap, t) < alvo:
                lo = t
            else:
                hi = t
        track = lo
        w = larg_m("FUNDAMENTAL", wd_m, wg, cap, track)
        x0 = 64.0 - w / 2
        yc = (topo[0] + CAP + topo[1]) / 2
        Mw = marca("FUNDAMENTAL", [cap, x0, yc - cap / 2, track, wd_m, 1.0, wg], k=K)
        return Mw, dict(versal_px=round(cap, 2), largura_wdth=round(wd_m, 1), peso=round(wg), espaco_entre_letras=round(track, 2),
                        haste_px=round(larg_m("I", wd_m, wg, cap, 0), 2), margem_esquerda_px=round(x0, 2), margem_direita_px=round(128 - x0 - w, 2),
                        linhas=[dict(palavra="FUNDAMENTAL", topo=round(yc - cap / 2, 2), base=round(yc + cap / 2, 2),
                        x=[round(x0, 1), round(x0 + w, 1)], largura=round(w, 1))], referencia_HIGH=ref_high)
    VERS = {"102": (102, ("ALUNA DO", "FUNDAMENTAL")), "103": (103, ("ALUNA DO", "ENSINO MÉDIO"))}
    med = dict(fonte=f"Saira (OFL), altura de versal {CAP} px (= EN)", largura_wdth_EN=WD, peso_EN=WG, largura_wdth_PT=wd_pt, peso_PT=wg_pt,
               espaco_entre_letras=round(esp, 2), topo_linhas=[round(t, 2) for t in topo], margem_lateral_px=MARGEM)
    for nome, (k, linhas) in VERS.items():
        d = D[k]; pm = MAR[k]
        T = np.zeros((128 * K, 128 * K), np.float32)
        for txt, yt in zip(linhas, topo):
            T2, _, _ = cobre(txt, wd_pt, wg_pt, CAP, esp, yt, x_centro=64.0); T = np.maximum(T, T2)
        tc = reduz(T)
        if k == 102:
            # rodada 8 (pedido do Mike): FUNDA / MENTAL no padrão exato da marca ENSINO / MÉDIO do 103 (a de uma linha,
            # marca_102(), fica como referência em aluna_en/_rodada6_102_marca1px/)
            mw, info_m = marca_103(palavras=("FUNDA", "MENTAL"))
        else:
            mw, info_m = marca_103()
        out = compor(d, SPR[k], pm[7], mw, tc, GL[k], vazada=True)          # rodada 8: o 102 usa a mesma regra do 103
        out[d["a"][..., 3] == 0] = (255, 255, 255, 0)
        q = p8(out)
        Image.fromarray(q, "RGBA").save(SAI / f"ORN{nome}_ornament.png")
        np.save(SAI / f"camada_texto_{nome}.npy", tc); np.save(SAI / f"camada_marca_{nome}.npy", mw)
        med[nome] = dict(linhas=list(linhas), marca_dagua=info_m, cores=int(len(np.unique(q.reshape(-1, 4), axis=0))))
    # camadas do texto do EN (Saira ajustada) para a comparação só do preenchimento
    for k in (102, 103):
        T = np.zeros((128 * K, 128 * K), np.float32)
        for L in LAY[k]:
            T2, _, _ = cobre(L["texto"], WD, WG, CAP, L["espaco"], L["ytop"], x_centro=L["centro"]); T = np.maximum(T, T2)
        np.save(SAI / f"camada_texto_EN{k}_saira.npy", reduz(T))
    json.dump(med, open(SAI / "medidas.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(dict(validacao=val, pt=med), ensure_ascii=False, indent=1))
    return D, LAY, MAR, SPR, GL


if __name__ == "__main__":
    main()
