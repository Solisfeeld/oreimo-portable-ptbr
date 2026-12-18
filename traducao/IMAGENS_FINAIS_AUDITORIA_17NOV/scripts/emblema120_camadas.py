#!/usr/bin/env python3
"""D2 Record 120 — rodada 17/11-D (procedimento novo pedido pelo Mike): reconstrução EM CAMADAS.

ETAPA A — base limpa (sem nenhum texto), a partir da textura EN (a do JP tem outra composição e outro sol de raios:
verificado — X e anel não são cópias pixel a pixel, mediana de 3–5 níveis, e os raios não coincidem).
O fundo do EN é feito de 3 camadas simples; cada uma é MEDIDA nos pixels visíveis do próprio EN e re-renderizada só
onde havia texto (letras + contorno + antisserrilhado + halo). Nada vem dos pixels das letras antigas.
  * sol de raios: cor única (255,243,93) com alfa α(r,θ) = 1 − (1 − c(r))·(1 − A(θ)·f(r)), centro (63,5; 63,5) (achado por
    coerência angular); A(θ) = 57 raios idênticos (periodicidade medida: erro de dobra 5 × ≈30 para 54–60 raios) →
    perfil de UM raio obtido dobrando todos os visíveis; f(r) = decaimento radial; c(r) = núcleo amarelo;
  * anel vermelho: coroa circular (centro e raios ajustados à cobertura das bordas visíveis), cor = degradê vertical
    ajustado às linhas visíveis do anel;
  * X azul: duas barras retas (ângulo, posição e meia largura ajustados às bordas visíveis), cor = degradê vertical.
Cada pixel escondido é renderizado com supersample 8×8 da geometria (antisserrilhado analítico), uma vez.
  build/venv/bin/python emblema120_camadas.py base        → candidatas/d2/records/ORN120_base_sem_texto.png + medidas
"""
import json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy.optimize import least_squares

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN120.gim.png"
SAI = OUT / "candidatas/d2/records"
AMARELO = np.array([255, 243, 93.])
SS = 8                                        # supersample por eixo
N_RAIOS = 57


def disco(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def dil(m, r):
    return cv2.dilate(m.astype(np.uint8), disco(r)).astype(bool)


def sub(H=128, W=128):
    """coordenadas dos subpixels (centros) de cada pixel: (H, W, SS*SS)"""
    o = (np.arange(SS) + 0.5) / SS
    yy, xx = np.mgrid[0:H, 0:W]
    sx = xx[..., None] + np.tile(o, SS)[None, None]
    sy = yy[..., None] + np.repeat(o, SS)[None, None]
    return sx, sy


# ------------------------------------------------------------------ máscaras do texto antigo
def mascara_texto(a):
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    yy, xx = np.mgrid[0:128, 0:128]
    instinct = (g < 60) & (b < 60) & (r < 200) & (yy >= 60) & (yy < 105) & (al > 150)
    reason = (r < 40) & (b > g) & (b < 150) & (g < 110) & (yy < 50) & (al > 150)
    letras = instinct | reason
    contorno = dil(letras, 2)                                     # contorno branco de 2 px
    m = dil(contorno, 2)                                          # + antisserrilhado/halo
    # franja clara além disso (branco do contorno misturado ao fundo): pixels esbranquiçados perto das letras
    clara = (a[..., :3].min(-1) > 200) & (al > 0) & dil(letras, 6)
    m |= dil(clara, 1)
    return m, letras


# ------------------------------------------------------------------ camada 1: sol de raios
def ajustar_sol(a, oculto, cx=64.0, cy=64.0):
    r, g, b, al = [a[..., i].astype(float) for i in range(4)]
    yy, xx = np.mgrid[0:128, 0:128] + 0.5          # centro de pixel (mesma convenção da renderização)
    R = np.hypot(xx - cx, yy - cy); TH = np.arctan2(yy - cy, xx - cx)
    amarelo = (np.abs(r - 255) <= 3) & (np.abs(g - 243) <= 3) & (np.abs(b - 93) <= 4)
    zero = al <= 4
    anel_ou_x = dil((r > 180) & (g < 130) & (al > 150), 3) | dil((b > 110) & (r < 90) & (al > 150), 3)
    nucleo_reg = np.hypot(xx - 65, yy - 67) < 18                 # disco amarelo (camada própria)
    vis = (amarelo | zero) & ~oculto & ~anel_ou_x & ~nucleo_reg
    v = np.where(zero, 0, al) / 255
    per = 2 * np.pi / N_RAIOS
    NF = 256
    fase = (((TH % per) / per) * NF).astype(int) % NF
    rb = np.clip(np.round(R).astype(int), 0, 95)
    # ajuste alternado: v = c(r) + (1 − c(r))·P(fase)·f(r)
    P = np.full(NF, 0.3); c = np.zeros(96); f = np.ones(96)
    m = vis
    for _ in range(40):
        # por raio: regressão linear de v em P → intercepto c, inclinação (1−c)f
        Pv = P[fase[m]]
        for k in range(96):
            s = m & (rb == k)
            if s.sum() < 6:
                continue
            x = P[fase[s]]; y = v[s]
            # só raios aqui (o núcleo amarelo é uma camada própria, ajustada em ajustar_nucleo)
            c[k] = 0.0
            yr = y
            f[k] = max(float((yr * x).sum() / max((x * x).sum(), 1e-9)), 0)
        # P por fase
        cc = c[rb[m]]; ff = f[rb[m]]
        num = np.bincount(fase[m], weights=(v[m] - cc) * (1 - cc) * ff, minlength=NF)
        den = np.bincount(fase[m], weights=((1 - cc) * ff) ** 2, minlength=NF)
        P = num / np.maximum(den, 1e-9)
        sc = P.max(); P /= sc; f *= sc
    # raios sem dados suficientes (cantos, r > ~62): repete o último valor medido (não extrapola)
    cnt = np.bincount(rb[m], minlength=96); ok = np.where(cnt >= 6)[0]; kmax = ok.max()
    f[kmax + 1:] = f[kmax]; c[kmax + 1:] = c[kmax]
    pred = c[rb] + (1 - c[rb]) * P[fase] * f[rb]
    err = np.abs(pred - v)[m] * 255
    return dict(cx=cx, cy=cy, P=P, c=c, f=f, NF=NF, erro_medio=float(err.mean()), erro_p95=float(np.percentile(err, 95)), n=int(m.sum()))


def alfa_sol(sol, sx, sy):
    R = np.hypot(sx - sol["cx"], sy - sol["cy"]); TH = np.arctan2(sy - sol["cy"], sx - sol["cx"])
    per = 2 * np.pi / N_RAIOS
    u = ((TH % per) / per) * sol["NF"] - 0.5
    i0 = np.floor(u).astype(int) % sol["NF"]; i1 = (i0 + 1) % sol["NF"]; t = u - np.floor(u)
    P = sol["P"][i0] * (1 - t) + sol["P"][i1] * t
    k = np.clip(R, 0, 95); k0 = np.floor(k).astype(int); k1 = np.minimum(k0 + 1, 95); tk = k - k0
    c = sol["c"][k0] * (1 - tk) + sol["c"][k1] * tk
    f = sol["f"][k0] * (1 - tk) + sol["f"][k1] * tk
    return np.clip(c + (1 - c) * P * f, 0, 1)


# ------------------------------------------------------------------ camada 1b: núcleo amarelo (disco, α constante)
def alfa_nucleo(p, sx, sy):
    cx, cy, rr, a0 = p
    return ((np.hypot(sx - cx, sy - cy) <= rr).mean(-1)) * a0


def ajustar_nucleo(a, oculto, sol, sx, sy):
    """disco de alfa a0 sob os raios: α = 1 − (1 − núcleo)(1 − raios). Ajuste nos pixels visíveis do buraco do anel
    (linhas 61–70: a borda de baixo/lados do disco; a de cima fica sob o anel)."""
    yy, xx = np.mgrid[0:128, 0:128]
    reg = (yy >= 60) & (yy <= 70) & (np.hypot(xx + 0.5 - 64.3, yy + 0.5 - 86) < 25.5) & ~oculto
    al = a[..., 3].astype(float) / 255
    aR = alfa_sol(sol, sx, sy).mean(-1)
    def res(p):
        n = alfa_nucleo(p, sx[reg], sy[reg])
        return 1 - (1 - n) * (1 - aR[reg]) - al[reg]
    p = least_squares(res, [65.0, 67.0, 15.0, 0.9], diff_step=0.05).x
    return p, float(np.abs(res(p)).mean() * 255), int(reg.sum())


# ------------------------------------------------------------------ camadas 2 e 3: anel e X
def cobertura_anel(p, sx, sy):
    cx, cy, ri, ro = p
    d = np.hypot(sx - cx, sy - cy)
    return ((d >= ri) & (d <= ro)).mean(-1)


def cobertura_barra(p, sx, sy):
    ang, d0, h = p
    d = sx * np.cos(ang) + sy * np.sin(ang) - d0
    return (np.abs(d) <= h).mean(-1)


def fracao(a, cor_alvo, fundo_pm):
    """fração de cobertura de uma camada opaca de cor `cor_alvo` sobre o fundo (pré-multiplicado) conhecido"""
    P = a[..., :3].astype(float) * a[..., 3:] / 255
    num = ((P - fundo_pm[..., :3]) * (cor_alvo - fundo_pm[..., :3])).sum(-1)
    den = ((cor_alvo - fundo_pm[..., :3]) ** 2).sum(-1)
    return np.clip(num / np.maximum(den, 1e-6), 0, 1)


def ajustar_cor_y(a, sel, grau=2):
    ys = np.where(sel)[0]; cols = a[sel][:, :3].astype(float)
    coef = [np.polyfit(ys, cols[:, k], grau) for k in range(3)]
    res = np.abs(np.stack([np.polyval(coef[k], ys) for k in range(3)], 1) - cols).max(1)
    return coef, float(res.mean()), float(np.percentile(res, 95))


def base():
    a = np.array(Image.open(EN).convert("RGBA"))
    oculto, letras = mascara_texto(a)
    sx, sy = sub()
    med = dict(px_ocultos=int(oculto.sum()))
    # 1. sol
    sol = ajustar_sol(a, oculto)
    med["sol"] = dict(centro=[sol["cx"], sol["cy"]], raios=N_RAIOS, erro_medio_alfa=round(sol["erro_medio"], 2), erro_p95_alfa=round(sol["erro_p95"], 2), pixels_usados=sol["n"])
    aS = alfa_sol(sol, sx, sy).mean(-1)
    pn, en_, nn = ajustar_nucleo(a, oculto, sol, sx, sy)
    med["nucleo"] = dict(centro=[round(pn[0], 2), round(pn[1], 2)], raio=round(pn[2], 2), alfa=round(pn[3] * 255, 1), erro_medio_alfa=round(en_, 2), pixels=nn)
    aN = alfa_nucleo(pn, sx, sy)
    aS = 1 - (1 - aN) * (1 - aS)
    sol_pm = np.dstack([AMARELO * aS[..., None], aS * 255])
    r, g, b, al = [a[..., i].astype(int) for i in range(4)]
    yy, xx = np.mgrid[0:128, 0:128]
    # 2. anel: cor (linhas visíveis bem dentro do anel) e geometria (cobertura nas bordas visíveis)
    vermelho = (r > 200) & (g < 120) & (b < 120) & (al > 250)
    nucleo_anel = cv2.erode(vermelho.astype(np.uint8), disco(1)).astype(bool) & ~oculto
    coef_a, ea_m, ea_95 = ajustar_cor_y(a, nucleo_anel)
    cor_anel = lambda y: np.stack([np.polyval(coef_a[k], y) for k in range(3)], -1)
    perto = dil(vermelho, 2) & ~oculto & (np.abs(np.hypot(xx - 63.9, yy - 85.6) - 33.3) < 9.5)
    alvo = fracao(a, cor_anel(yy.astype(float)), sol_pm)
    pa = least_squares(lambda p: (cobertura_anel(p, sx[perto], sy[perto]) - alvo[perto]), [63.9, 85.6, 26.4, 40.1], diff_step=0.05).x
    cov_a = cobertura_anel(pa, sx, sy)
    med["anel"] = dict(centro=[round(pa[0], 2), round(pa[1], 2)], raio_int=round(pa[2], 2), raio_ext=round(pa[3], 2),
                       cor_erro_medio=round(ea_m, 2), cor_erro_p95=round(ea_95, 2),
                       cobertura_erro_medio=round(float(np.abs(cov_a[perto] - alvo[perto]).mean()), 3))
    # 3. X: cor e duas barras
    azul = (b > 110) & (r < 90) & (al > 250) & (yy < 62)
    nucleo_x = cv2.erode(azul.astype(np.uint8), disco(1)).astype(bool) & ~oculto
    coef_x, ex_m, ex_95 = ajustar_cor_y(a, nucleo_x, 1)
    cor_x = lambda y: np.stack([np.polyval(coef_x[k], y) for k in range(3)], -1)
    perto_x = dil(azul, 2) & ~oculto & (yy < 62) & ~dil(vermelho, 1)
    alvo_x = fracao(a, cor_x(yy.astype(float)), sol_pm)
    azul_vis = azul & ~oculto
    ys, xs = np.where(azul_vis)
    # chute: barra "\" e "/" pelo PCA dos braços
    cxX = xs.mean(); cyX = ys.mean()
    def chute(sinal):
        s = azul_vis & ((xx - cxX) * (yy - cyX) * sinal > 0)
        y2, x2 = np.where(s); M = np.cov(np.vstack([x2, y2])); w, v = np.linalg.eigh(M); d = v[:, 1]
        nrm = np.array([-d[1], d[0]]); ang = np.arctan2(nrm[1], nrm[0])
        return [ang, cxX * np.cos(ang) + cyX * np.sin(ang), 6.0]
    p1, p2 = chute(1), chute(-1)
    def resid(p):
        c1 = cobertura_barra(p[:3], sx[perto_x], sy[perto_x]); c2 = cobertura_barra(p[3:], sx[perto_x], sy[perto_x])
        return np.maximum(c1, c2) - alvo_x[perto_x]
    px_ = least_squares(resid, p1 + p2, diff_step=0.02).x
    # comprimento de cada barra: projeção, ao longo da barra, dos pixels azuis visíveis que pertencem a ela
    def seg(pb):
        ang, d0, h = pb; t = np.array([-np.sin(ang), np.cos(ang)])
        dist = np.abs(xs * np.cos(ang) + ys * np.sin(ang) - d0); s_ = dist <= h - 0.5
        proj = xs[s_] * t[0] + ys[s_] * t[1]
        return t, proj.min() - 0.5, proj.max() + 0.5
    segs = [seg(px_[:3]), seg(px_[3:])]
    def dentro(pb, sg):
        ang, d0, h = pb; t, t0, t1 = sg
        pr = sx * t[0] + sy * t[1]
        return (np.abs(sx * np.cos(ang) + sy * np.sin(ang) - d0) <= h) & (pr >= t0) & (pr <= t1)
    cov_x = (dentro(px_[:3], segs[0]) | dentro(px_[3:], segs[1])).mean(-1)
    med["X"] = dict(barra1=dict(angulo_graus=round(float(np.degrees(px_[0])), 2), meia_largura=round(float(px_[2]), 2)),
                    barra2=dict(angulo_graus=round(float(np.degrees(px_[3])), 2), meia_largura=round(float(px_[5]), 2)),
                    cor_erro_medio=round(ex_m, 2), cor_erro_p95=round(ex_95, 2),
                    cobertura_erro_medio=round(float(np.abs(cov_x[perto_x] - alvo_x[perto_x]).mean()), 3))
    # composição pré-multiplicada: sol → X → anel
    yf = yy.astype(float)
    P = sol_pm.copy()
    # ordem do EN: o anel fica POR CIMA das pontas de baixo do X
    cx_ = cov_x[..., None]; P = np.dstack([cor_x(yf), np.full((128, 128), 255.)]) * cx_ + P * (1 - cx_)
    ca = cov_a[..., None]; P = np.dstack([cor_anel(yf), np.full((128, 128), 255.)]) * ca + P * (1 - ca)
    modelo = P
    # erro do modelo completo nos pixels VISÍVEIS (o quanto o modelo reproduz o EN onde dá para conferir)
    Pen = np.dstack([a[..., :3] * a[..., 3:] / 255., a[..., 3]])
    vis = ~dil(oculto, 1)
    e = np.abs(modelo - Pen).max(-1)
    med["modelo_vs_EN_visivel"] = dict(erro_medio=round(float(e[vis].mean()), 2), p95=round(float(np.percentile(e[vis], 95)), 2))
    anelzinho = dil(oculto, 2) & ~oculto
    med["modelo_vs_EN_na_borda_da_mascara"] = dict(erro_medio=round(float(e[anelzinho].mean()), 2), p95=round(float(np.percentile(e[anelzinho], 95)), 2))
    out = Pen.copy(); out[oculto] = modelo[oculto]
    rgb = np.where(out[..., 3:] > 0, out[..., :3] * 255 / np.maximum(out[..., 3:], 1e-6), 255)
    res = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(out[..., 3]), 0, 255)]).astype(np.uint8)
    res[~oculto] = a[~oculto]
    # paleta: cores do EN (pré-multiplicadas), só nos pixels refeitos
    pal = np.unique(a.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    idx = ((pre(res[oculto].astype(float))[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    res[oculto] = pal[idx].astype(np.uint8)
    SAI.mkdir(parents=True, exist_ok=True)
    Image.fromarray(res, "RGBA").save(SAI / "ORN120_base_sem_texto.png")
    np.save(SAI / "ORN120_base_modelo_pm.npy", modelo)
    med["cores"] = len(np.unique(res.reshape(-1, 4), axis=0))
    json.dump(med, open(SAI / "medidas_ORN120_base.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False, indent=1))




# ================================================================== ETAPA B — texto em camada, rasterizado UMA vez
K = 8                                          # resolução de trabalho
FONTE_RAZAO = "/usr/share/fonts/opentype/urw-base35/C059-Bold.otf"
LETRAS_EN = {"I": (4, 11), "N": (13, 27), "S": (29, 43), "T": (110, 125), "C": (88, 108)}   # miolos do EN (o T final)


def forma_en(a, x0, x1, espelho_c=False):
    """forma de UMA letra do EN em alta resolução: cobertura do miolo (1 − G/255: miolo G≈0, contorno branco G=255),
    ampliada 8× uma vez (cúbica) e binarizada em 0,5 com leve suavização — vira um contorno limpo (como um vetor)."""
    g = a[..., 1].astype(float); al = a[..., 3].astype(float)
    yy, xx = np.mgrid[0:128, 0:128]
    miolo = (a[..., 1] < 60) & (a[..., 2] < 60) & (a[..., 0] < 200) & (yy >= 60) & (yy < 105) & (xx >= x0) & (xx <= x1)
    zona = dil(miolo, 1)
    c = np.where(zona, np.clip(1 - g / 255, 0, 1), 0) * (al > 200)
    ys, xs = np.where(zona); y0, y1_, xa, xb = ys.min() - 2, ys.max() + 3, xs.min() - 2, xs.max() + 3
    c = c[y0:y1_, xa:xb]
    if espelho_c:                                   # O = metade esquerda do C espelhada (o O didone desta fonte é simétrico)
        eixo = 98 - xa
        esq = c[:, :eixo + 1]
        c = np.concatenate([esq, esq[:, :-1][:, ::-1]], 1)
    hi = cv2.resize(c.astype(np.float32), (c.shape[1] * K, c.shape[0] * K), interpolation=cv2.INTER_CUBIC)
    hi = cv2.GaussianBlur(hi, (0, 0), K * 0.35)
    m = (hi >= 0.5).astype(np.float32)
    ys, xs = np.where(m > 0)
    m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return m, (y0 * K + ys.min()) / K                # forma e topo (em px 1×) para alinhar as linhas de base


def cor_degrade(a):
    """degradê do miolo do INSTINCT do EN: R por linha (G=B=0), em função da altura relativa"""
    yy = np.mgrid[0:128, 0:128][0]
    miolo = (a[..., 1] < 30) & (a[..., 2] < 30) & (a[..., 0] < 200) & (yy >= 72) & (yy < 100)
    ys = np.where(miolo)[0]; rs = a[miolo][:, 0].astype(float)
    y0, y1 = ys.min(), ys.max()
    k = np.polyfit((ys - y0) / (y1 - y0), rs, 1)
    return k


def camada_instinto(a, margem=4.0, espaco=1.0, contorno=2.0):
    seq = ["I", "N", "S", "T", "I", "N", "T", "O"]
    formas = {}
    for L, (x0, x1) in LETRAS_EN.items():
        formas[L] = forma_en(a, x0, x1)
    formas["O"] = forma_en(a, *LETRAS_EN["C"], espelho_c=True)
    alt = max(f[0].shape[0] for f in formas.values())
    larg = sum(formas[L][0].shape[1] for L in seq) / K + espaco * (len(seq) - 1)
    disponivel = 128 - 2 * margem - 2 * contorno
    s = min(1.0, disponivel / larg)                          # redução UNIFORME (proporções preservadas)
    # tela de trabalho
    W = H = 128 * K
    tela = np.zeros((H, W), np.float32)
    topo_en = 73.0; base_en = 99.0                           # faixa do miolo do EN (y 73–98)
    centro_y = (topo_en + base_en) / 2
    h_final = (base_en - topo_en) * s
    y_top = centro_y - h_final / 2
    x = (128 - larg * s) / 2
    caixa = []
    for L in seq:
        m, _ = formas[L]
        mh = cv2.resize(m, (max(1, int(round(m.shape[1] * s))), max(1, int(round(m.shape[0] * s)))), interpolation=cv2.INTER_AREA)
        X = int(round(x * K)); Y = int(round(y_top * K)) + int(round((alt - m.shape[0]) * s / 2))
        tela[Y:Y + mh.shape[0], X:X + mh.shape[1]] = np.maximum(tela[Y:Y + mh.shape[0], X:X + mh.shape[1]], mh)
        caixa.append((x, x + mh.shape[1] / K))
        x += mh.shape[1] / K + espaco * s
    glifo = (tela >= 0.5).astype(np.float32)
    borda = cv2.dilate(glifo, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * contorno * K) + 1,) * 2))
    k = cor_degrade(a)
    yy = (np.arange(H)[:, None] / K - y_top) / h_final
    R = np.clip(np.polyval(k, np.clip(yy, 0, 1)), 0, 255)
    cor = np.dstack([np.broadcast_to(R, (H, W)), np.zeros((H, W)), np.zeros((H, W))])
    return glifo, borda, cor, dict(escala=round(s, 4), altura_px=round(h_final, 2), x_miolo=[round(caixa[0][0], 2), round(caixa[-1][1], 2)],
                                   margem_contorno=[round(caixa[0][0] - contorno, 2), round(128 - caixa[-1][1] - contorno, 2)], espaco=espaco)


def camada_razao(versal=10.0, cx=49.6, base=34.0, reforco=0.3, contorno=2.0):
    from PIL import ImageDraw, ImageFont
    W = H = 128 * K
    for s in np.arange(8, 30, 0.05):
        f = ImageFont.truetype(FONTE_RAZAO, int(round(s * K)))
        if -f.getbbox("RAZO", anchor="ls")[1] >= versal * K:
            break
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    w = f.getlength("RAZÃO")
    d.text((cx * K - w / 2, base * K), "RAZÃO", font=f, anchor="ls", fill=255, stroke_width=int(round(reforco * K)), stroke_fill=255)
    glifo = (np.array(im) >= 128).astype(np.float32)
    borda = cv2.dilate(glifo, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * contorno * K) + 1,) * 2))
    yy = (np.arange(H)[:, None] / K - (base - versal)) / versal
    t = np.clip(yy, 0, 1)[..., None]
    cor = np.array([2, 34, 51.]) * (1 - t) + np.array([2, 84, 122.]) * t
    cor = np.broadcast_to(cor, (H, W, 3))
    ys, xs = np.where(glifo > 0)
    return glifo, borda, cor, dict(fonte="C059 Bold", corpo_px=round(float(s), 2), versal_px=versal, reforco_px=reforco,
                                   caixa=[round(xs.min() / K, 2), round(ys.min() / K, 2), round((xs.max() + 1) / K, 2), round((ys.max() + 1) / K, 2)])


def reduzir(P):
    """alta resolução (pré-multiplicada) → 1×: média de área, UMA vez"""
    return P.reshape(128, K, 128, K, 4).mean((1, 3))


def texto():
    a = np.array(Image.open(EN).convert("RGBA"))
    base_im = np.array(Image.open(SAI / "ORN120_base_sem_texto.png").convert("RGBA")).astype(float)
    Pb = np.dstack([base_im[..., :3] * base_im[..., 3:] / 255, base_im[..., 3]])
    med = {}
    camadas = []
    for nome, (gl, bo, cor, info) in (("RAZÃO", camada_razao()), ("INSTINTO", camada_instinto(a))):
        med[nome] = info
        # pré-multiplicado em alta: contorno branco por baixo, letra por cima
        Pt = np.zeros(gl.shape + (4,), np.float32)
        Pt[..., :3] = 255 * bo[..., None]; Pt[..., 3] = 255 * bo
        Pt[..., :3] = cor * gl[..., None] + Pt[..., :3] * (1 - gl[..., None])
        Pt[..., 3] = 255 * gl + Pt[..., 3] * (1 - gl)
        camadas.append(reduzir(Pt))
    P = Pb
    for L in camadas:
        P = L + P * (1 - L[..., 3:] / 255)
    rgb = np.where(P[..., 3:] > 0, P[..., :3] * 255 / np.maximum(P[..., 3:], 1e-6), 255)
    out = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(P[..., 3]), 0, 255)]).astype(np.uint8)
    texto_m = np.zeros((128, 128), bool)
    for L in camadas:
        texto_m |= L[..., 3] > 0
    out[~texto_m] = base_im.astype(np.uint8)[~texto_m]
    n = len(np.unique(out.reshape(-1, 4), axis=0))
    # paleta (P8, ≤ 256): a base conserva as cores EXATAS dela; só os pixels de texto são quantizados nas vagas restantes
    cores_base = np.unique(out[~texto_m].reshape(-1, 4), axis=0)
    vagas = 256 - len(cores_base)
    px = out[texto_m]
    if len(np.unique(px, axis=0)) > vagas:
        q = Image.fromarray(px[None], "RGBA").quantize(vagas, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        out[texto_m] = np.array(q)[0]
    med["paleta"] = dict(cores_base=int(len(cores_base)), vagas_texto=int(vagas))
    Image.fromarray(out, "RGBA").save(SAI / "ORN120_ornament.png")
    o = out.astype(int)
    alfa_txt = np.zeros((128, 128))
    for L in camadas:
        alfa_txt = np.maximum(alfa_txt, L[..., 3])
    cols = np.where((alfa_txt > 0).any(0))[0]
    med["texto_colunas_x"] = [int(cols.min()), int(cols.max())]
    med["cores_antes_da_paleta"] = int(n); med["cores"] = len(np.unique(o.reshape(-1, 4), axis=0))
    dif_base = np.abs(o - base_im.astype(int)).max(-1)
    med["fora_do_texto_dif_max_vs_base"] = int(dif_base[~texto_m].max())
    json.dump(med, open(SAI / "medidas_ORN120_texto.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    {"base": base, "texto": texto}[sys.argv[1]]()
