#!/usr/bin/env python3
"""Retomada 17/11 — menu principal (sg_title_select), candidata v3 = PT ANTERIOR RESTAURADO + refinamentos finos.
Só Continuar, Instalar e Extras (Discos 1 e 2). A v2a (texto reto, desenho por outro pipeline) foi REJEITADA pelo Mike
e fica só como histórico em _intermediarias/titulo_v2/*_REJEITADA*.

Versão anterior restaurada = a do PT atual (D1: ISO entregue; D2: F14 — idênticas a _trabalho/png/d{1,2}/pt), feita por
imagens_texto.tela_titulo: M PLUS Rounded 1c Black, corpo 18, linha desenhada a 1× pelo Pillow, girada pelo ângulo de
cada rótulo (ANG, igual ao do gerador) — arte_texto._bloco_mask: 4× LANCZOS → rotate BICUBIC → ¼ LANCZOS.
O MESMO pipeline é refeito aqui (conferência: com os refinamentos zerados reproduz as letras anteriores), e só então:
  1. ESPAÇAMENTO por par: a posição de cada letra = a do gerador anterior + um ajuste do par (px fracionário), para que a
     distância óptica entre contornos na faixa da altura-x tenha média ALVO e mínimo PISO (régua: legendas inglesas
     Continue/Install/Omake, vãos 0,53–0,60 px na escala delas → ~0,6–0,7 px na do PT). As letras não mudam de desenho.
  2. PESO: afinamento PARCIAL só na horizontal (atinge a borda das hastes verticais; os traços horizontais não mudam),
     fração AFINA de 1 px de erosão, na linha ainda reta (antes da rotação).
  3. CONTORNO branco dos estados sem mancha: dilatação circular de R_CONT px da máscara girada (antes: filtro de máximo
     quadrado de 2 px com o anel externo a 27 % → cantos a ~2,8 px e o anel cinza) + paleta com brancos puros em toda a
     escala de alfa (a paleta do PT atual só tinha brancos fracos acinzentados).
  4. POSIÇÃO: a mesma na tela nos 4 estados (= centro do rótulo JP, que no JP não se move); o anterior andava até 2,5 px.
Mancha: pixels da mancha (onde a letra nova não cobre) = os do PT anterior, byte a byte.

  titulo_v3.py DISCO SAIDA.png [--sem-refino]   (--sem-refino: só o pipeline anterior, para a conferência)
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(ROOT / "ferramentas"))
FONTE = ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf"
F = "image_title__image_title__sg_title_select.gim.gz.png"
LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
AMOSTRA = {0: "Continuar", 2: "Instalar", 3: "Extras"}
ESTADOS = {0: (0, 1, 2, 3), 2: (0, 1, 2), 3: (0, 1, 2)}
ANG = [-2.1, 2.1, 10.9, -4.6, 2.1, 1.0]      # = imagens_texto.tela_titulo (versão anterior)
DX = {0: 0, 1: -6, 2: -4, 3: 0}              # deslocamento do motor por estado (T1)
CORPO = 18
CINZA = (192, 192, 192)
# refinamentos (0 = versão anterior)
ALVO, PISO, CAP = 1.00, 0.60, 2.5
AFINA = 0.0           # peso: o anterior já está na proporção das legendas inglesas (haste/alt-x 0,38–0,39 × EN 0,33–0,38); 0,30 deixava leve demais
R_CONT = 1.50          # perfil medido 255/243/105/1 (JP 253/237/108/5); desativado 255/235/87/0 (JP 250/226/88/3)
# ajuste de cada par (px inteiros; o Pillow põe cada letra em pixel inteiro), calibrado por calibrar_pares_v3.py na palavra
# girada final, pela régua das legendas inglesas (vão óptico); None = automático
PARES = {}


def tex(d, v):
    return np.array(Image.open(E / f"_trabalho/png/d{d}/{v}/{F}").convert("RGBA"))


def _fonte():
    return ImageFont.truetype(str(FONTE), CORPO, index=0)


def letra_1x(c, f, x, W=200):
    """um caractere a 1× (como _linha_mask: d.text((x, 2)) com x fracionário), tela da linha"""
    asc, desc = f.getmetrics()
    m = Image.new("L", (W, asc + desc + 4), 0)
    ImageDraw.Draw(m).text((x, 2), c, font=f, fill=255)
    return np.array(m, float) / 255


def linha_anterior(texto, f):
    asc, desc = f.getmetrics()
    m = Image.new("L", (int(np.ceil(f.getlength(texto))) + 4, asc + desc + 4), 0)     # = arte_texto._linha_mask
    ImageDraw.Draw(m).text((2, 2), texto, font=f, fill=255)
    return np.array(m, float) / 255


def faixa_x(f):
    a = letra_1x("x", f, 2.0) > 0.5
    ys = np.nonzero(a.any(1))[0]
    return ys.min(), ys.max()


def perfis8(a, y0, y1):
    """bordas esquerda/direita (px de 1×, resolução 1/8) por sub-linha da faixa, numa versão 8× da máscara 1×"""
    big = cv2.resize(a[y0:y1 + 1].astype(np.float32), (a.shape[1] * 8, (y1 + 1 - y0) * 8), interpolation=cv2.INTER_LINEAR) > 0.5
    esq = np.array([np.argmax(r) / 8 if r.any() else np.nan for r in big])
    dir_ = np.array([(len(r) - 1 - np.argmax(r[::-1]) + 1) / 8 if r.any() else np.nan for r in big])
    return esq, dir_


def afinar(m):
    """peso: erosão PARCIAL (fração AFINA de 1 px) só na horizontal — atinge a borda das hastes; horizontais intactas"""
    if not AFINA:
        return m
    er = cv2.erode(m.astype(np.float32), np.ones((1, 3), np.uint8))
    return m - AFINA * (m - er)


def linha_nova(texto, f, refino=True):
    """linha reta 1× com as posições do gerador anterior + ajuste INTEIRO por par (o Pillow põe cada letra em pixel inteiro
    — como no anterior); devolve (máscara, ajustes). Distâncias medidas já com o afinamento."""
    y0, y1 = faixa_x(f)
    # posição de cada letra no anterior (avanços COM o kerning da fonte: "Co" −0,19, "nt" −0,36 px)
    xs = [2.0 + f.getlength(texto[:i + 1]) - f.getlength(texto[i]) for i in range(len(texto))]
    x_ult = xs[-1]
    ajustes = []
    if refino:
        desl = 0.0; pdir = None
        for i, c in enumerate(texto):
            if pdir is not None and PARES.get(texto) is not None:
                k = PARES[texto][i - 1]
                e, _ = perfis8(afinar(letra_1x(c, f, xs[i] + desl + k)), y0, y1); ok = ~np.isnan(e) & ~np.isnan(pdir)
                dd = e[ok] - pdir[ok]
                desl += k
                ajustes.append((texto[i - 1:i + 1], k, round(float(dd.min()), 2), round(float(np.minimum(dd, CAP).mean()), 2)))
            elif pdir is not None:
                cand = []
                for k in range(-4, 2):                       # px inteiros
                    e, _ = perfis8(afinar(letra_1x(c, f, xs[i] + desl + k)), y0, y1)
                    ok = ~np.isnan(e) & ~np.isnan(pdir)
                    dd = e[ok] - pdir[ok]
                    if dd.min() >= PISO:
                        # ritmo coerente: a distância MÍNIMA entre os contornos do par o mais perto possível de ALVO
                        cand.append((abs(dd.min() - ALVO), -k, k, float(dd.min()), float(np.minimum(dd, CAP).mean())))
                _, _, k, dmin, dmed = min(cand)
                desl += k
                ajustes.append((texto[i - 1:i + 1], k, round(dmin, 2), round(dmed, 2)))
            xs[i] += desl
            pdir = perfis8(afinar(letra_1x(c, f, xs[i])), y0, y1)[1]
    # tela = a do gerador anterior (largura ceil(comprimento)+4: o centro da rotação depende dela) + o encurtamento dos pares
    W = int(np.ceil(f.getlength(texto) + (xs[-1] - x_ult))) + 4
    m = np.zeros_like(letra_1x("x", f, 2.0, W))
    for c, x in zip(texto, xs):
        m = np.maximum(m, letra_1x(c, f, x, W))
    if refino:
        m = afinar(m)
    return m, ajustes


def girar(m, ang):
    """= arte_texto._bloco_mask (rotação): 4× LANCZOS, rotate BICUBIC expand, ¼ LANCZOS, recorte pela caixa"""
    im = Image.fromarray((m * 255).round().clip(0, 255).astype(np.uint8), "L")
    big = im.resize((im.width * 4, im.height * 4), Image.LANCZOS).rotate(ang, Image.BICUBIC, expand=True)
    r = big.resize((max(1, big.width // 4), max(1, big.height // 4)), Image.LANCZOS)
    bb = r.getbbox()
    return np.array(r.crop(bb), float) / 255


def contorno(m, refino=True):
    if not refino:      # anterior: (2, branco 70) + (1, branco) com filtro de máximo quadrado
        im = Image.fromarray((m * 255).astype(np.uint8))
        from PIL import ImageFilter
        d2 = np.array(im.filter(ImageFilter.MaxFilter(5)), float) / 255 * 70 / 255
        d1 = np.array(im.filter(ImageFilter.MaxFilter(3)), float) / 255
        return d1 + d2 * (1 - d1)
    K = 8
    # forma NÍTIDA da letra (8×, corte em 50 %) → disco de R_CONT px → redução: borda de ~1 px como no JP
    big = (cv2.resize(m.astype(np.float32), (m.shape[1] * K, m.shape[0] * K), interpolation=cv2.INTER_LINEAR) > 0.5).astype(np.float32)
    r = int(round(R_CONT * K))
    d = cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    return d.reshape(m.shape[0], K, m.shape[1], K).mean((1, 3))


def centro_jp(jp, li):
    """centro (na tela, referencial do estado 0) da caixa do rótulo JP no estado 0 (no JP é o mesmo nos 4 estados)"""
    c = jp[LINHAS[li][0]:LINHAS[li][1], COLS[0][0]:COLS[0][1]].astype(float)
    ink = (c[..., 3] > 128) & (c[..., :3].mean(-1) < 110)
    ys, xs = np.nonzero(ink)
    return (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2


def compor(novo, pt, jp, li, refino=True):
    texto = AMOSTRA[li]; f = _fonte()
    reta, ajustes = linha_nova(texto, f, refino)
    m = girar(reta, ANG[li])
    if refino:
        m[m < 0.04] = 0                            # cauda do LANCZOS (letra a <4 %): acinzentava o halo
    M = 3                                          # margem para o contorno
    m = np.pad(m, M)
    cont = contorno(m, refino)
    h, w = m.shape
    ys, xs = np.nonzero(m > 0.02)
    cxl, cyl = (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2
    cxs, cys = centro_jp(jp, li)
    rel = {"texto": texto, "ajustes": ajustes, "larg": int(xs.max() + 1 - xs.min()), "alt": int(ys.max() + 1 - ys.min())}
    for ci in ESTADOS[li]:
        Y0, Y1 = LINHAS[li]; X0, X1 = COLS[ci]
        ox = int(round(cxs - DX[ci] - cxl)); oy = int(round(cys - cyl))
        Hc, Wc = Y1 - Y0, X1 - X0
        L = np.zeros((Hc, Wc)); C = np.zeros((Hc, Wc))
        ya, xa = max(0, oy), max(0, ox); yb, xb = min(Hc, oy + h), min(Wc, ox + w)
        L[ya:yb, xa:xb] = m[ya - oy:yb - oy, xa - ox:xb - ox]; C[ya:yb, xa:xb] = cont[ya - oy:yb - oy, xa - ox:xb - ox]
        cortado = float(m.sum() - L.sum() + (cont.sum() - C.sum() if ci in (0, 3) else 0))
        antes = pt[Y0:Y1, X0:X1].astype(float)
        if ci in (0, 3):
            cor = np.array((0, 0, 0) if ci == 0 else CINZA, float)
            A = L + C * (1 - L)
            rgb = (cor * L[..., None] + 255 * (C * (1 - L))[..., None]) / np.maximum(A[..., None], 1e-6)
            out = np.zeros((Hc, Wc, 4)); out[..., :3] = rgb; out[..., 3] = A * 255
        else:
            mj = jp[Y0:Y1, X0:X1].astype(float).copy(); mj[mj[..., 3] > 0, :3] = 0      # mancha (= gerador anterior)
            am = mj[..., 3] / 255
            sat = antes[..., :3].max(-1) - antes[..., :3].min(-1)
            cor = np.array([255.0, 255, 255]) if ci == 1 else np.median(antes[(sat > 60) & (antes[..., 3] > 250)][:, :3], 0)
            A = L + am * (1 - L)
            rgb = cor * L[..., None] / np.maximum(A[..., None], 1e-6)
            out = np.zeros((Hc, Wc, 4)); out[..., :3] = rgb; out[..., 3] = A * 255
            # mancha intacta: onde a letra nova não cobre (e a antiga também não cobria), o pixel anterior
            lum_a = antes[..., :3].mean(-1)
            letra_antiga = (antes[..., 3] > 0) & ((lum_a > 40) | (sat > 40))
            letra_antiga = cv2.dilate(letra_antiga.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
            fica = (L <= 0.002) & ~letra_antiga
            out[fica] = antes[fica]
        novo[Y0:Y1, X0:X1] = out.round().clip(0, 255).astype(np.uint8)
        yy, xx = np.nonzero((np.maximum(L, C) if ci in (0, 3) else L) > 0.02)
        rel[ci] = dict(pos=(ox, oy), margem=(int(xx.min()), int(Wc - 1 - xx.max()), int(yy.min()), int(Hc - 1 - yy.max())),
                       cortado=round(cortado, 2))
    return rel


def quantizar(novo, pt, jp, linhas):
    """paleta do PT anterior INTEIRA + cores do JP (brancos puros em toda a escala de alfa); só as células refeitas"""
    pal_pt = np.unique(pt.reshape(-1, 4), axis=0)
    pal = np.unique(np.concatenate([pal_pt, np.unique(jp.reshape(-1, 4), axis=0)]), axis=0)
    out = pt.copy()
    zona = np.zeros(pt.shape[:2], bool)
    for li in linhas:
        for ci in ESTADOS[li]:
            zona[LINHAS[li][0]:LINHAS[li][1], COLS[ci][0]:COLS[ci][1]] = True
    px = novo[zona].astype(float)
    while True:
        un, inv = np.unique(px, axis=0, return_inverse=True)
        P = pal.astype(float)
        dA = (un[:, None, 3] - P[None, :, 3]) ** 2
        dC = ((un[:, None, :3] - P[None, :, :3]) ** 2).sum(2) * np.maximum(un[:, None, 3] / 255, 0.15)
        idx = (3 * dA + dC).argmin(1)
        idx[un[:, 3] == 0] = np.nonzero((P[:, 3] == 0) & (P[:, 0] == 254))[0][0]
        q = pal[idx][inv.ravel()]
        tmp = out.copy(); tmp[zona] = q
        usadas, cont = np.unique(tmp.reshape(-1, 4), axis=0, return_counts=True)
        if len(usadas) <= 256:
            return tmp
        novas = sorted((c, tuple(u)) for u, c in zip(usadas, cont) if not (pal_pt == u).all(1).any())
        tirar = {u for _, u in novas[:len(usadas) - 256]}
        pal = np.array([u for u in map(tuple, pal) if u not in tirar], np.uint8)


def gerar(d, refino=True):
    pt = tex(d, "pt"); jp = tex(d, "jp"); novo = pt.copy()
    rels = [compor(novo, pt, jp, li, refino) for li in AMOSTRA]
    return quantizar(novo, pt, jp, AMOSTRA), rels


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida"); ap.add_argument("--sem-refino", action="store_true")
    a = ap.parse_args()
    out, rels = gerar(a.disco, not a.sem_refino)
    pt = tex(a.disco, "pt")
    for li in range(6):
        Y0, Y1 = LINHAS[li]
        print(f"  linha {li} {'refeita ' if li in AMOSTRA else 'intocada'}: {int((out[Y0:Y1] != pt[Y0:Y1]).any(-1).sum())} px ≠ PT anterior")
    resto = np.ones(out.shape[:2], bool)
    for Y0, Y1 in LINHAS: resto[Y0:Y1, :470] = False
    print(f"  fora da grade: {int((out[resto] != pt[resto]).any(-1).sum())} px ≠")
    for r in rels:
        print(f"  {r['texto']}: caixa {r['larg']}×{r['alt']} px; pares (ajuste px, dist. mín, média): {r['ajustes']}")
        for ci in ESTADOS[[k for k, v in AMOSTRA.items() if v == r['texto']][0]]:
            print(f"     estado {ci}: posição {r[ci]['pos']}, margens E/D/C/B {r[ci]['margem']}, cortado {r[ci]['cortado']}")
    print(f"  cores {len(np.unique(out.reshape(-1, 4), axis=0))}")
    Image.fromarray(out, "RGBA").save(a.saida)


if __name__ == "__main__":
    main()
