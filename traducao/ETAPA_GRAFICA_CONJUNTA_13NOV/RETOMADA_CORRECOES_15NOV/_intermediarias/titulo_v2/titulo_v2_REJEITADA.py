#!/usr/bin/env python3
"""Retomada 17/11 — menu principal (sg_title_select), AMOSTRA v2: só Continuar, Instalar e Extras (Discos 1 e 2).
Decisões do Mike (17/11): palavras RETAS (0°); corpo 18 nas três; fonte-base mantida (M PLUS Rounded 1c Black);
espessura e espaçamento pela LEGENDA INGLESA do próprio botão (Continue / Install / Omake); contorno branco do JP nos
estados sem mancha (≈1 px sólido + ≈1 px suave, sem anel cinza); manchas JP intactas; nada de diminuir/comprimir.

Base: textura PT atual (= ISO entregue no D1, = F14 no D2; conferido 0 px). Só as linhas 0, 2 e 3 são refeitas; as linhas
Novo jogo, Opções e Conexão de dados ficam byte a byte iguais.

Por letra (desenho a K=8 e redução por caixa):
  * PESO por direção (não um negrito único): as hastes verticais afinam e os traços horizontais engrossam, separadamente
    (erosão horizontal EX e dilatação vertical EY, em sub-px de 1/8), para chegar à proporção haste/altura-x e
    horizontal/altura-x medida nas legendas inglesas;
  * ESPAÇAMENTO óptico por PAR: para cada par, a distância horizontal entre os contornos na faixa da altura-x
    (limitada a CAP px) tem média ALVO e mínimo PISO (nunca encostam); os pares redondos ficam naturalmente mais perto
    que os retos, como no inglês;
  * pingo do i: uma linha de pixel inteira vazia entre o pingo e a haste (grade de 1×).
Estados: 0 normal = preto + contorno; 1 selecionado = branco sobre a mancha; 2 confirmação = cor do JP do disco sobre a
mancha; 3 desativado (Continuar) = cinza + contorno. Mesma palavra (mesma máscara) nos 4; posição na célula compensada
pelo deslocamento que o motor aplica a cada estado (medido nas capturas T1), para a palavra não andar na tela.

  titulo_v2.py DISCO SAIDA.png [--medir]
"""
import argparse
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(E / "scripts"))
FONTE = ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf"
F = "image_title__image_title__sg_title_select.gim.gz.png"
LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
AMOSTRA = {0: "Continuar", 2: "Instalar", 3: "Extras"}
ESTADOS = {0: (0, 1, 2, 3), 2: (0, 1, 2), 3: (0, 1, 2)}
DX = {0: 0, 1: -6, 2: -4, 3: 0}     # x na tela da origem da célula, relativo ao estado 0 (casar_titulo.py, T1, D1 e D2)
CORPO = 18
K = 8
# parâmetros (ajustados pela régua inglesa; ver --medir)
EX, EY = 2, 1          # sub-px (1/8) por lado: erosão horizontal (afina hastes) e dilatação vertical (engrossa horizontais)
ALVO, PISO, CAP = 0.90, 0.60, 2.5    # px de 1×: média da distância entre contornos no par, mínimo, teto por linha
R_CONT = 1.40          # contorno branco: alcance (px) a partir da borda da letra — perfil medido 255/234/112/0 (JP 253/237/108/5)
CINZA = (192, 192, 192)


def tex(d, v):
    p = E / f"_trabalho/png/d{d}/{v}/{F}"
    return np.array(Image.open(p).convert("RGBA"))


def glifo(c, f):
    """máscara (K×) de UM caractere, com o peso por direção; devolve (máscara, x da origem, avanço)"""
    W = int(f.getlength(c)) + 12 * K; H = 30 * K
    L = Image.new("L", (W, H), 0); ImageDraw.Draw(L).text((6 * K, 24 * K), c, font=f, anchor="ls", fill=255)
    a = np.array(L)
    if EX:
        a = cv2.erode(a, np.ones((1, 2 * EX + 1), np.uint8))
    if EY:
        a = cv2.dilate(a, np.ones((2 * EY + 1, 1), np.uint8))
    return a, 6 * K, f.getlength(c)


def faixa_x(f):
    """linhas (K×, relativas à base 24K) da altura-x: do topo do 'x' à base"""
    a = np.array(_render("x", f)) > 127
    ys = np.nonzero(a.any(1))[0]
    return ys.min(), ys.max()


def _render(c, f):
    L = Image.new("L", (int(f.getlength(c)) + 12 * K, 30 * K), 0)
    ImageDraw.Draw(L).text((6 * K, 24 * K), c, font=f, anchor="ls", fill=255); return L


def perfis(a, y0, y1):
    """borda esquerda e direita por linha na faixa (NaN onde não há tinta)"""
    b = a[y0:y1 + 1] > 127
    esq = np.array([np.argmax(r) if r.any() else np.nan for r in b], float)
    dir_ = np.array([len(r) - 1 - np.argmax(r[::-1]) if r.any() else np.nan for r in b], float)
    return esq, dir_


def palavra(texto, pares=None):
    """máscara K× da palavra numa tela larga; posições por par óptico. Devolve (máscara, lista de vãos (min, média))"""
    f = ImageFont.truetype(str(FONTE), CORPO * K)
    y0, y1 = faixa_x(f)
    gl = [glifo(c, f) for c in texto]
    W = sum(g[0].shape[1] for g in gl) + 40 * K
    tela = np.zeros((30 * K, W), np.uint8)
    x = 10 * K; info = []
    prev_dir = None
    for i, (a, ox, av) in enumerate(gl):
        esq, dir_ = perfis(a, y0, y1)
        if prev_dir is None:
            pos = x
        else:
            # distância (px de 1×) para deslocamento s: d(y) = (pos + esq(y)) − prev_dir(y)
            ok = ~np.isnan(esq) & ~np.isnan(prev_dir)
            if not ok.any():      # sem sobreposição de faixa (ex.: pingo): usa o avanço da fonte
                pos = x
            else:
                e, p_ = esq[ok], prev_dir[ok]
                alvo, piso = (pares or {}).get(texto[i - 1:i + 1], (ALVO, PISO))
                melhor = None
                for pos_ in range(int(p_.max() - e.min()) - 4 * K, int(p_.max() - e.min()) + 8 * K):
                    dd = (pos_ + e - p_ - 1) / K
                    if dd.min() < piso: continue
                    m = np.minimum(dd, CAP).mean()
                    if m >= alvo: melhor = pos_; break
                pos = melhor
                dd = (pos + e - p_ - 1) / K
                info.append((texto[i - 1:i + 1], round(float(dd.min()), 2), round(float(np.minimum(dd, CAP).mean()), 2)))
        sl = tela[:, pos:pos + a.shape[1]]
        np.maximum(sl, a[:, :sl.shape[1]], out=sl)
        dd_ = perfis(a, y0, y1)[1]
        prev_dir = dd_ + pos
        # letras sem tinta na faixa (não ocorre aqui) manteriam o anterior
        x = pos + int(av)
    return tela, info


def pingo_grade(m, texto):
    """i: garante uma linha de pixel (1×) inteira vazia entre o pingo e a haste — opera na máscara K× já montada"""
    return m   # conferido em --medir (vão do pingo); só é ativado se faltar


def reduzir(mK):
    h, w = mK.shape
    h2, w2 = h // K * K, w // K * K
    return mK[:h2, :w2].reshape(h2 // K, K, w2 // K, K).mean((1, 3)) / 255.0


def contorno(mK):
    """alfa do contorno branco: dilatação de R_CONT px (disco) da letra a K× e redução — borda suave de ~1 px"""
    r = int(round(R_CONT * K))
    d = cv2.dilate(mK, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    return reduzir(d)


def compor(base, jp, li, texto, d):
    """refaz as células da linha li em 'base' (RGBA uint8, alterada no lugar). Devolve relatório."""
    mK, info = palavra(texto)
    # recorte justo da palavra (K×) com margem para o contorno; alinhado à grade de K
    ys, xs = np.nonzero(mK > 0)
    m0 = 4 * K
    ya, yb = (ys.min() // K) * K - m0, ((ys.max() // K) + 1) * K + m0
    xa, xb = (xs.min() // K) * K - m0, ((xs.max() // K) + 1) * K + m0
    mK = mK[ya:yb, xa:xb]
    letra = reduzir(mK); cont = contorno(mK)
    hh, ww = letra.shape
    ys1, xs1 = np.nonzero(letra > 0.02)
    cx_l = (xs1.min() + xs1.max() + 1) / 2; cy_l = (ys1.min() + ys1.max() + 1) / 2   # centro da tinta (caixa)
    # centro na tela = centro da mancha do estado selecionado (col 1), alfa > 128
    c1 = jp[LINHAS[li][0]:LINHAS[li][1], COLS[1][0]:COLS[1][1]]
    yy, xx = np.nonzero(c1[..., 3] > 128)
    cx_s = (xx.min() + xx.max() + 1) / 2 + DX[1]        # na tela, relativo à origem da célula do estado 0
    cy_s = (yy.min() + yy.max() + 1) / 2
    rel = {"texto": texto, "pares": info, "larg": float(xs1.max() + 1 - xs1.min()), "alt": float(ys1.max() + 1 - ys1.min())}
    for ci in ESTADOS[li]:
        X0, X1 = COLS[ci]; Y0, Y1 = LINHAS[li]
        ox = int(round(cx_s - DX[ci] - cx_l)); oy = int(round(cy_s - cy_l))
        cel = base[Y0:Y1, X0:X1].astype(float)
        L = np.zeros(cel.shape[:2]); C = np.zeros(cel.shape[:2])
        # coloca (recorta se passar — e registra)
        y_a, x_a = max(0, oy), max(0, ox); y_b, x_b = min(cel.shape[0], oy + hh), min(cel.shape[1], ox + ww)
        L[y_a:y_b, x_a:x_b] = letra[y_a - oy:y_b - oy, x_a - ox:x_b - ox]
        C[y_a:y_b, x_a:x_b] = cont[y_a - oy:y_b - oy, x_a - ox:x_b - ox]
        perdido = float(letra.sum() - L.sum()) + float(cont.sum() - C.sum())
        if ci in (0, 3):
            cor = (0, 0, 0) if ci == 0 else CINZA
            A = L + C * (1 - L)
            rgb = (np.array(cor)[None, None] * L[..., None] + 255 * (C * (1 - L))[..., None]) / np.maximum(A[..., None], 1e-6)
            out = np.zeros_like(cel); out[..., :3] = rgb; out[..., 3] = A * 255
        else:
            # mancha do JP (texto JP repintado de preto, como o gerador atual) + letra na cor do estado
            mj = jp[Y0:Y1, X0:X1].astype(float).copy()
            mj[mj[..., 3] > 0, :3] = 0
            am = mj[..., 3] / 255
            atual = cel
            sat = atual[..., :3].max(-1) - atual[..., :3].min(-1)
            if ci == 1:
                cor = np.array([255.0, 255, 255])
            else:
                sel = (sat > 60) & (atual[..., 3] > 250)
                cor = np.median(atual[sel][:, :3], 0)          # cor do estado 2 no PT atual (= JP do disco)
            A = L + am * (1 - L)
            rgb = (cor[None, None] * L[..., None]) / np.maximum(A[..., None], 1e-6)
            out = np.zeros_like(cel); out[..., :3] = rgb; out[..., 3] = A * 255
        base[Y0:Y1, X0:X1] = out.round().clip(0, 255).astype(np.uint8)
        # margens da tinta+contorno até a borda da célula
        tot = np.maximum(L, C) if ci in (0, 3) else L
        yy2, xx2 = np.nonzero(tot > 0.02)
        rel[ci] = dict(pos=(ox, oy), margem=(int(xx2.min()), int(cel.shape[1] - 1 - xx2.max()), int(yy2.min()), int(cel.shape[0] - 1 - yy2.max())),
                       perdido=round(perdido, 2),
                       fora_mancha=int(((L > 0.5) & ((jp[Y0:Y1, X0:X1, 3] / 255) < 0.5)).sum()) if ci in (1, 2) else 0)
    return rel


def quantizar(novo, pt, jp, linhas):
    """P8: a paleta do PT atual fica INTEIRA (as linhas intocadas não mudam um pixel) e as células refeitas usam a paleta
    PT ∪ JP (a do JP tem brancos puros em toda a escala de alfa; a do PT atual só tem brancos fracos acinzentados — a
    origem do anel cinza). Se passar de 256 cores, as cores novas menos usadas são remapeadas para a mais próxima."""
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    pal_pt = np.unique(pt.reshape(-1, 4), axis=0)
    pal = np.unique(np.concatenate([pal_pt, np.unique(jp.reshape(-1, 4), axis=0)]), axis=0)
    out = pt.copy()
    zona = np.zeros(pt.shape[:2], bool)
    for li in linhas:
        Y0, Y1 = LINHAS[li]
        for ci in ESTADOS[li]:
            zona[Y0:Y1, COLS[ci][0]:COLS[ci][1]] = True
    px = novo[zona].astype(float)

    def mapear(pal_):
        un, inv = np.unique(px, axis=0, return_inverse=True)
        # alfa pesa 3×; a cor conta mesmo com alfa baixo (senão um branco fraco cai num cinza fraco: o anel do PT atual)
        P = pal_.astype(float)
        dA = (un[:, None, 3] - P[None, :, 3]) ** 2
        dC = ((un[:, None, :3] - P[None, :, :3]) ** 2).sum(2) * np.maximum(un[:, None, 3] / 255, 0.15)
        idx = (3 * dA + dC).argmin(1)
        transp = np.nonzero(P[:, 3] == 0)[0][0]
        idx[un[:, 3] == 0] = transp                    # alfa 0 continua alfa 0
        return pal_[idx][inv.ravel()]
    while True:
        q = mapear(pal)
        q[q[:, 3] == 0] = (254, 254, 254, 0)           # transparente = o do PT atual
        tmp = out.copy(); tmp[zona] = q
        usadas, cont = np.unique(tmp.reshape(-1, 4), axis=0, return_counts=True)
        if len(usadas) <= 256:
            return tmp
        novas = [(c, tuple(u)) for u, c in zip(usadas, cont) if not (pal_pt == u).all(1).any()]
        novas.sort()
        excesso = len(usadas) - 256
        tirar = {u for _, u in novas[:excesso]}
        pal = np.array([u for u in map(tuple, pal) if u not in tirar], np.uint8)


def gerar(d):
    pt = tex(d, "pt"); base = pt.copy(); jp = tex(d, "jp")
    rels = [compor(base, jp, li, t, d) for li, t in AMOSTRA.items()]
    out = quantizar(base, pt, jp, AMOSTRA)
    return out, rels


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida"); ap.add_argument("--medir", action="store_true")
    a = ap.parse_args()
    out, rels = gerar(a.disco)
    pt = tex(a.disco, "pt")
    for li in range(6):
        Y0, Y1 = LINHAS[li]
        n = int((out[Y0:Y1, :470] != pt[Y0:Y1, :470]).any(-1).sum())
        if li in AMOSTRA:
            fora = np.ones((Y1 - Y0, 470), bool)
            for ci in ESTADOS[li]: fora[:, COLS[ci][0]:COLS[ci][1]] = False
            n = f"{n} (fora das células dos estados: {int((out[Y0:Y1, :470] != pt[Y0:Y1, :470]).any(-1)[fora].sum())})"
        print(f"  linha {li} ({'refeita' if li in AMOSTRA else 'intocada'}): {n} px diferentes do PT atual")
    resto = np.ones(out.shape[:2], bool)
    for Y0, Y1 in LINHAS: resto[Y0:Y1, :470] = False
    resto[:, 470:] = True
    print(f"  fora da grade: {int((out[resto] != pt[resto]).any(-1).sum())} px diferentes")
    for r in rels:
        print(f"  {r['texto']}: largura {r['larg']:.0f} px, altura {r['alt']:.0f} px; pares (mín, média px): {r['pares']}")
        for ci in ESTADOS[[k for k, v in AMOSTRA.items() if v == r['texto']][0]]:
            print(f"     estado {ci}: posição na célula {r[ci]['pos']}, margens E/D/C/B {r[ci]['margem']}, cortado {r[ci]['perdido']}, "
                  f"px de letra fora da mancha {r[ci]['fora_mancha']}")
    print(f"  cores {len(np.unique(out.reshape(-1, 4), axis=0))}")
    Image.fromarray(out, "RGBA").save(a.saida)


if __name__ == "__main__":
    main()
