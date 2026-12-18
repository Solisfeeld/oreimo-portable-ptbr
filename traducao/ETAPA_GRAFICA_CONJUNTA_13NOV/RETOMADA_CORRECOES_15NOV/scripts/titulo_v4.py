#!/usr/bin/env python3
"""Retomada 17/11 — menu principal (sg_title_select), candidata v4: ESPAÇAMENTO revisto par a par nas SEIS opções (D1 e D2).
Base = v3 (aprovada em fonte, inclinação, tamanho e contorno): o mesmo pipeline do PT anterior (imagens_texto.tela_titulo:
M PLUS Rounded 1c Black, corpo 18, linha desenhada a 1× pelo Pillow — cada letra em PIXEL INTEIRO —, girada pelo ângulo
de cada rótulo; "Conexão\\nde dados" em 2 linhas, entrelinha 0,78, cada linha centrada no bloco), contorno da v3
(disco 1,5 px da forma nítida), posição única na tela = centro do rótulo JP, mancha intacta, paleta PT ∪ JP.
Conferência: sem os ajustes de par, as máscaras das 6 opções saem iguais às do gerador anterior (0 px).

ESPAÇAMENTO (só a posição relativa das letras; desenho, peso e largura das letras intactos):
  Para cada par de letras vizinhas, na linha ainda RETA (antes da rotação), com as letras rasterizadas como no jogo:
    dmin  = menor distância entre os contornos na faixa da altura-x (o "contato" que o olho vê);
    dmed  = distância média na faixa, limitada a CAP px por linha (a "área" branca entre as letras);
    G     = (dmin + dmed) / 2  — vão óptico: dois retos (n|u) têm dmin = dmed; dois redondos (o|e) têm dmin pequeno e dmed
            grande — a média impede tanto o redondo colado quanto o reto aberto demais.
  O ajuste do par (px inteiros) deixa G o mais perto de ALVO, com dmin ≥ PISO (nunca encostam) e, na altura INTEIRA
  (acentos, til, cedilha, ascendentes/descendentes), distância ≥ PISO_TOTAL. PARES fixa à mão o ajuste de um par quando a
  conferência visual pede (registrado abaixo). Espaço entre palavras: o da fonte (sem ajuste), claramente maior.

  titulo_v4.py DISCO SAIDA.png [--sem-refino] [--relatorio]
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
FONTE = ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf"
F = "image_title__image_title__sg_title_select.gim.gz.png"
LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
TEXTOS = ["Continuar", "Novo jogo", "Instalar", "Extras", "Opções", "Conexão\nde dados"]
ANG = [-2.1, 2.1, 10.9, -4.6, 2.1, 1.0]      # = imagens_texto.tela_titulo
ENTRE = [0.87, 0.87, 0.87, 0.87, 0.87, 0.78]
ESTADOS = {0: (0, 1, 2, 3), 1: (0, 1, 2), 2: (0, 1, 2), 3: (0, 1, 2), 4: (0, 1, 2), 5: (0, 1, 2)}
DX = {0: 0, 1: -6, 2: -4, 3: 0}              # deslocamento do motor por estado (T1/T2)
CORPO = 18
CINZA = (192, 192, 192)
R_CONT = 1.50                                # contorno da v3
ALVO, PISO, PISO_TOTAL, CAP = 1.70, 1.10, 0.75, 3.0
PARES = {}                                   # {(texto da linha, índice do par): ajuste px} — correções visuais à mão


def tex(d, v):
    return np.array(Image.open(E / f"_trabalho/png/d{d}/{v}/{F}").convert("RGBA"))


def _fonte():
    return ImageFont.truetype(str(FONTE), CORPO, index=0)


def letra_1x(c, f, x, W=240):
    asc, desc = f.getmetrics()
    m = Image.new("L", (W, asc + desc + 4), 0)
    ImageDraw.Draw(m).text((x, 2), c, font=f, fill=255)
    return np.array(m, float) / 255


def faixa_x(f):
    a = letra_1x("x", f, 2.0) > 0.5
    ys = np.nonzero(a.any(1))[0]
    return ys.min(), ys.max()


def up4(a):
    """1× → 4× LANCZOS em ponto flutuante (sem recorte): a soma das letras ampliadas = a linha inteira ampliada
    (o pipeline anterior amplia a linha 4× antes de girar) — conferido: resultado final a ≤7/255 do anterior"""
    im = Image.fromarray((a * 255).round().astype(np.float32), "F")
    return np.array(im.resize((im.width * 4, im.height * 4), Image.LANCZOS), float)


def faixa4(f):
    y0, y1 = faixa_x(f)
    return 4 * y0, 4 * y1 + 3


def bordas(g, y0=None, y1=None):
    """bordas (px de 1×, passo ¼) esquerda/direita por linha 4× da letra ampliada (corte em 50 %)"""
    b = g > 127.5
    if y0 is not None: b = b[y0:y1 + 1]
    esq = np.array([np.argmax(r) / 4 if r.any() else np.nan for r in b])
    dir_ = np.array([(len(r) - np.argmax(r[::-1])) / 4 if r.any() else np.nan for r in b])
    return esq, dir_


def medir_par(ge, gd, sd, f):
    """ge, gd: letras ampliadas (mesma tela 4×); sd: deslocamento extra da direita (¼ px) → (dmin, dmed, G, altura inteira)"""
    y0, y1 = faixa4(f)
    _, de = bordas(ge, y0, y1); ed, _ = bordas(gd, y0, y1)
    ed = ed + sd / 4
    ok = ~np.isnan(de) & ~np.isnan(ed)
    dd = ed[ok] - de[ok]
    dmin, dmed = float(dd.min()), float(np.minimum(dd, CAP).mean())
    _, de2 = bordas(ge); ed2, _ = bordas(gd); ed2 = ed2 + sd / 4
    ok2 = ~np.isnan(de2) & ~np.isnan(ed2)
    tot = float((ed2[ok2] - de2[ok2]).min()) if ok2.any() else 99.0
    return dmin, dmed, (dmin + dmed) / 2, tot


def linha4(linha, f, refino=True):
    """linha ampliada 4× (soma das letras ampliadas, cada uma deslocada em ¼ px) + relatório dos pares"""
    asc, desc = f.getmetrics()
    xs = [2.0 + f.getlength(linha[:i + 1]) - f.getlength(linha[i]) for i in range(len(linha))]   # = anterior
    Wt = int(np.ceil(f.getlength(linha))) + 4 + 16                     # tela de trabalho (folga)
    gl = {i: up4(letra_1x(c, f, xs[i], Wt)) for i, c in enumerate(linha) if c != " "}
    sh = {i: 0 for i in gl}                                            # deslocamento acumulado (¼ px)
    rel = []
    ant = None; desl = 0
    for i, c in enumerate(linha):
        if c == " ":
            continue
        if ant is not None and refino:
            espaco = " " in linha[ant:i]
            cand = []
            for k in range(-16, 9):
                dmin, dmed, G, tot = medir_par(np.roll(gl[ant], sh[ant], 1), gl[i], desl + k, f)
                cand.append((k, dmin, dmed, G, tot))
            if espaco:
                k = 0
            elif (linha, i - 1) in PARES:
                k = PARES[(linha, i - 1)]
            else:
                val = [x for x in cand if x[1] >= PISO and x[4] >= PISO_TOTAL]
                k = min(val, key=lambda x: (abs(x[3] - ALVO), -x[0]))[0]
            esc = [x for x in cand if x[0] == k][0]; orig = [x for x in cand if x[0] == 0][0]
            rel.append(dict(par=linha[ant] + ("␣" if espaco else "") + c, k=k / 4, dmin=esc[1], dmed=esc[2], G=esc[3], tot=esc[4],
                            G0=orig[3], dmin0=orig[1]))
            desl += k
        sh[i] = desl
        ant = i
    W = int(np.ceil(f.getlength(linha) + desl / 4)) + 4                 # = arte_texto._linha_mask (+ encurtamento)
    out = np.zeros(((asc + desc + 4) * 4, W * 4))
    for i, g in gl.items():
        g2 = np.roll(g, sh[i], 1)[:, :W * 4]
        out[:, :g2.shape[1]] += g2
    return out, rel


def bloco4(texto, f, li, refino=True):
    """= arte_texto._bloco_mask a 4× (linhas centradas no bloco: x = (W − w)//2 a 1×; passo = round(tam·1,2·entrelinha))"""
    lin = [linha4(t, f, refino) for t in texto.split("\n")]
    passo = int(round(CORPO * 1.2 * ENTRE[li]))
    W = max(m.shape[1] // 4 for m, _ in lin)
    H = passo * (len(lin) - 1) + lin[-1][0].shape[0] // 4
    out = np.zeros((H * 4, W * 4))
    for i, (m, _) in enumerate(lin):
        x = (W - m.shape[1] // 4) // 2
        sl = out[i * passo * 4:i * passo * 4 + m.shape[0], x * 4:x * 4 + m.shape[1]]
        np.maximum(sl, m, out=sl)
    return out, [r for _, rr in lin for r in rr]


def girar4(big, ang):
    """= arte_texto._bloco_mask a partir da linha já ampliada: rotate BICUBIC expand, ¼ LANCZOS, recorte"""
    im = Image.fromarray(big.round().clip(0, 255).astype(np.uint8), "L").rotate(ang, Image.BICUBIC, expand=True)
    r = im.resize((max(1, im.width // 4), max(1, im.height // 4)), Image.LANCZOS)
    return np.array(r.crop(r.getbbox()), float) / 255


def contorno(m):
    K = 8
    big = (cv2.resize(m.astype(np.float32), (m.shape[1] * K, m.shape[0] * K), interpolation=cv2.INTER_LINEAR) > 0.5).astype(np.float32)
    r = int(round(R_CONT * K))
    d = cv2.dilate(big, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    return d.reshape(m.shape[0], K, m.shape[1], K).mean((1, 3))


def centro_jp(jp, li):
    c = jp[LINHAS[li][0]:LINHAS[li][1], COLS[0][0]:COLS[0][1]].astype(float)
    ink = (c[..., 3] > 128) & (c[..., :3].mean(-1) < 110)
    ys, xs = np.nonzero(ink)
    return (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2


def compor(novo, pt, jp, li, refino=True):
    f = _fonte()
    big, rel = bloco4(TEXTOS[li], f, li, refino)
    m = girar4(big, ANG[li])
    m[m < 0.04] = 0
    m = np.pad(m, 3)
    cont = contorno(m)
    h, w = m.shape
    ys, xs = np.nonzero(m > 0.02)
    cxl, cyl = (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2
    cxs, cys = centro_jp(jp, li)
    out_rel = {"li": li, "pares": rel, "larg": int(xs.max() + 1 - xs.min()), "alt": int(ys.max() + 1 - ys.min())}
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
            mj = jp[Y0:Y1, X0:X1].astype(float).copy(); mj[mj[..., 3] > 0, :3] = 0
            am = mj[..., 3] / 255
            sat = antes[..., :3].max(-1) - antes[..., :3].min(-1)
            cor = np.array([255.0, 255, 255]) if ci == 1 else np.median(antes[(sat > 60) & (antes[..., 3] > 250)][:, :3], 0)
            A = L + am * (1 - L)
            rgb = cor * L[..., None] / np.maximum(A[..., None], 1e-6)
            out = np.zeros((Hc, Wc, 4)); out[..., :3] = rgb; out[..., 3] = A * 255
            lum_a = antes[..., :3].mean(-1)
            letra_antiga = (antes[..., 3] > 0) & ((lum_a > 40) | (sat > 40))
            letra_antiga = cv2.dilate(letra_antiga.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
            fica = (L <= 0.002) & ~letra_antiga
            out[fica] = antes[fica]
        novo[Y0:Y1, X0:X1] = out.round().clip(0, 255).astype(np.uint8)
        yy, xx = np.nonzero((np.maximum(L, C) if ci in (0, 3) else L) > 0.02)
        out_rel[ci] = dict(pos=(ox, oy), margem=(int(xx.min()), int(Wc - 1 - xx.max()), int(yy.min()), int(Hc - 1 - yy.max())),
                           cortado=round(cortado, 2))
    return out_rel


def quantizar(novo, pt, jp):
    pal_pt = np.unique(pt.reshape(-1, 4), axis=0)
    pal = np.unique(np.concatenate([pal_pt, np.unique(jp.reshape(-1, 4), axis=0)]), axis=0)
    out = pt.copy()
    zona = np.zeros(pt.shape[:2], bool)
    for li in range(6):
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
    rels = [compor(novo, pt, jp, li, refino) for li in range(6)]
    return quantizar(novo, pt, jp), rels


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida")
    ap.add_argument("--sem-refino", action="store_true")
    a = ap.parse_args()
    out, rels = gerar(a.disco, not a.sem_refino)
    pt = tex(a.disco, "pt")
    resto = np.ones(out.shape[:2], bool)
    for Y0, Y1 in LINHAS: resto[Y0:Y1, :470] = False
    print(f"  fora da grade: {int((out[resto] != pt[resto]).any(-1).sum())} px ≠ PT anterior; cores {len(np.unique(out.reshape(-1, 4), axis=0))}")
    for r in rels:
        li = r["li"]
        print(f"  {TEXTOS[li].replace(chr(10), ' / ')}: caixa {r['larg']}×{r['alt']} px")
        for p in r["pares"]:
            print(f"     {p['par']:4s} ajuste {p['k']:+.2f}  vão óptico {p['G0']:.2f} → {p['G']:.2f}  (contato {p['dmin0']:.2f} → {p['dmin']:.2f}; "
                  f"área {p['dmed']:.2f}; altura inteira {p['tot']:.2f})")
        for ci in ESTADOS[li]:
            print(f"     estado {ci}: posição {r[ci]['pos']}, margens E/D/C/B {r[ci]['margem']}, cortado {r[ci]['cortado']}")
    Image.fromarray(out, "RGBA").save(a.saida)


if __name__ == "__main__":
    main()
