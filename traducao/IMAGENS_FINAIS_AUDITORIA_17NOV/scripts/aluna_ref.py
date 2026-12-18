#!/usr/bin/env python3
"""D2 Records 102/103 — "ALUNA DO FUNDAMENTAL" / "ALUNA DO ENSINO MÉDIO" pela referência do Mike (ref_ORN102_103_aluna.png).

Pedido (17/11-B): usar exatamente as letras da referência; altura visual = a do EN; se preciso, ajustar largura/espaçamento,
nunca a altura; o fundo deve remeter a FUNDAMENTAL / MÉDIO (marca d'água, como 中/高 no JP e MIDDLE/HIGH no EN).
Medido: as letras da referência têm ≈14,5 px de altura na textura (EN: ≈15) → a altura fica a da referência. Os painéis da
referência estão em escala 1,740 (102) e 1,709 (103), recortados; a 2ª linha encosta/passa da borda direita.
Montagem (camadas de records_alunas.analisar: fundo radial, marca d'água × 0,46, texto branco + brilho ajustado ao JP):
  * forma de cada letra = cobertura do branco da referência, ampliada 8× uma vez e binarizada (contorno limpo);
  * cada linha centrada; espaçamento entre letras reduzido só o necessário para caber com 3 px de margem (contando o
    brilho); se nem com 1 px de espaço couber, redução horizontal uniforme (a mesma nos dois ícones e nas duas linhas);
  * marca d'água: FUNDAMENTAL (102) e MÉDIO (103) com as MESMAS letras, ampliadas (versal 28 px, como o MIDDLE do EN),
    alinhada à esquerda e centrada entre as linhas; FUNDAMENTAL é cortada na borda, como o MIDDLE no EN;
  * uma única rasterização final.
  build/venv/bin/python aluna_ref.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

import records_alunas as RA

OUT = Path(__file__).resolve().parent.parent
REF = OUT / "referencias_mike/ref_ORN102_103_aluna.png"
SAI = OUT / "candidatas/d2/records"
PAINEIS = {102: dict(y=(7, 209), s=1.7404, ox=0.0, oy=-14.28), 103: dict(y=(211, 416), s=1.7089, ox=0.0, oy=-17.92)}
K = 8
MARGEM = 3.0          # px livres em cada lado (texto + brilho)
BRILHO = 0.0          # como no EN: o branco tem 3 px de margem e o brilho pode chegar à borda


ALTURA = 15.0        # altura das letras (px da textura) = a do EN na mesma régua (cobertura 50 %; pedido: altura do inglês)


def glifos(k):
    """linhas → letras {m: forma alta-res (altura ALTURA), w, h, x0 (posição na referência, px da textura), yc (centro da linha)}"""
    p = PAINEIS[k]; s = p["s"]
    r = np.array(Image.open(REF).convert("RGB")).astype(np.float32)[p["y"][0]:p["y"][1], 6:223]
    m = r.min(-1)
    txt = (m > 225) & (cv2.erode(m, np.ones((5, 5), np.uint8)) < 170)
    proj = txt.sum(1); rows = [y for y in range(len(proj)) if proj[y] > 3]
    faixas = []; a = b = rows[0]
    for y in rows[1:]:
        if y > b + 2:
            faixas.append((a, b)); a = y
        b = y
    faixas.append((a, b))
    linhas_ref = [f for f in faixas if f[1] - f[0] >= 12]
    acentos = [f for f in faixas if 2 <= f[1] - f[0] < 12]
    cob = np.clip((m - 60) / 190, 0, 1)
    out = []
    for a, b in linhas_ref:
        band = np.zeros_like(txt); band[a:b + 1] = txt[a:b + 1]
        # acento logo acima desta linha entra junto (com a letra embaixo dele)
        for c0, c1 in acentos:
            if 0 < a - c1 <= 8:
                band[c0:c1 + 1] = txt[c0:c1 + 1]
        n, lab, st, cen = cv2.connectedComponentsWithStats(band.astype(np.uint8), 8)
        grandes = [i for i in range(1, n) if st[i][4] >= 40]
        peq = [i for i in range(1, n) if 4 <= st[i][4] < 40]
        grupos = {i: [i] for i in grandes}
        for j in peq:
            cand = [i for i in grandes if st[i][0] - 2 <= cen[j][0] <= st[i][0] + st[i][2] + 2]
            if cand:
                grupos[min(cand, key=lambda i: abs(cen[i][0] - cen[j][0]))].append(j)
        h_ref = (b - a + 1) / s
        sv = ALTURA / h_ref
        L = []
        for i in sorted(grupos, key=lambda i: st[i][0]):
            mm = np.isin(lab, grupos[i])
            zona = cv2.dilate(mm.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
            ys, xs = np.where(zona); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            c = np.where(zona, cob, 0)[y0:y1, x0:x1]
            f = K * sv / s
            hi = cv2.resize(c.astype(np.float32), (int(round(c.shape[1] * f)), int(round(c.shape[0] * f))), interpolation=cv2.INTER_CUBIC)
            hi = cv2.GaussianBlur(hi, (0, 0), 0.3 * K)
            mh = (hi >= 0.5).astype(np.float32)
            yy, xx = np.where(mh > 0)
            topo_letra = (y0 + yy.min() / f)                     # px do painel
            mh = mh[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
            L.append(dict(m=mh, w=mh.shape[1] / K, h=mh.shape[0] / K, x0=(x0 + xx.min() / f + 0.5 - p["ox"]) / s - 0.5,
                          dy=(topo_letra - a) / s * sv))
        yc = ((a + b) / 2 + 0.5 - p["oy"]) / s - 0.5
        out.append(dict(letras=L, yc=yc, sv=sv))
    return out


def montar(linhas, fh, gap_max):
    """posições x das letras: linha centrada em 64; espaço = espaço da referência (na escala nova), limitado a gap_max"""
    pos = []
    for Ln in linhas:
        L = Ln["letras"]; sv = Ln["sv"]
        refgap = [L[i + 1]["x0"] - (L[i]["x0"] + L[i]["w"] / sv) for i in range(len(L) - 1)]       # espaço na referência
        gaps = []
        for g in refgap:
            g2 = g * sv * fh
            gaps.append(min(g2, gap_max) if g < 3 else float(np.clip(g2, 4.0, 6.0)))                # ≥3 px na ref. = espaço entre palavras (4–6 px)
        W = sum(l["w"] * fh for l in L) + sum(gaps)
        x = 64 - W / 2; P = []
        for i, l in enumerate(L):
            P.append(x); x += l["w"] * fh + (gaps[i] if i < len(gaps) else 0)
        pos.append((P, W))
    return pos


def _cola(tela, m, X, Y):
    H, W = tela.shape
    x0, y0 = max(X, 0), max(Y, 0); x1, y1 = min(X + m.shape[1], W), min(Y + m.shape[0], H)
    if x1 > x0 and y1 > y0:
        tela[y0:y1, x0:x1] = np.maximum(tela[y0:y1, x0:x1], m[y0 - Y:y1 - Y, x0 - X:x1 - X])


def rasterizar(linhas, pos, fh):
    tela = np.zeros((128 * K, 128 * K), np.float32)
    for Ln, (P, _) in zip(linhas, pos):
        topo = Ln["yc"] - ALTURA / 2
        for l, x in zip(Ln["letras"], P):
            m = cv2.resize(l["m"], (max(1, int(round(l["m"].shape[1] * fh))), l["m"].shape[0]), interpolation=cv2.INTER_AREA if fh < 1 else cv2.INTER_LINEAR)
            _cola(tela, m, int(round(x * K)), int(round((topo + l["dy"]) * K)))
    return (tela >= 0.5).astype(np.float32).reshape(128, K, 128, K).mean((1, 3))


def marca(k, linhas, cap=28.0):
    """marca d'água com as letras da referência: 102 = FUNDAMENTAL (2ª linha); 103 = MÉDIO (5 últimas letras da 2ª linha)"""
    seq = linhas[1]["letras"] if k == 102 else linhas[1]["letras"][-5:]
    esc = cap / ALTURA
    tela = np.zeros((128 * K, 128 * K), np.float32)
    y_c = (linhas[0]["yc"] + linhas[1]["yc"]) / 2
    x = 2.0
    for i, l in enumerate(seq):
        m = cv2.resize(l["m"], (int(round(l["m"].shape[1] * esc)), int(round(l["m"].shape[0] * esc))), interpolation=cv2.INTER_LINEAR)
        _cola(tela, m, int(round(x * K)), int(round((y_c - cap / 2 + l["dy"] * esc) * K)))
        x += l["w"] * esc + 1.5 * esc
    return (tela >= 0.5).astype(np.float32).reshape(128, K, 128, K).mean((1, 3))


def compor(info, tc, mw):
    a, C, Cg, dentro = info["a"], info["C"], info["Cg"], info["dentro"]
    _, r, sig, s = info["ajuste"]
    Ab = np.where(info["sel"], a[..., 3], info["F"]) / 255; Ab[~dentro] = 0
    Ab = Ab * (1 - (1 - info["fator"]) * mw)
    ag = np.clip(s * RA.brilho(tc.astype(np.float32), r, sig), 0, 1) * dentro
    P = C * Ab[..., None]; A = Ab.copy()
    P = Cg * ag[..., None] + (1 - ag[..., None]) * P; A = ag + (1 - ag) * A
    P = 255 * tc[..., None] + (1 - tc[..., None]) * P; A = tc + (1 - tc) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    out = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8)
    out[~dentro] = (255, 255, 255, 0)
    return out


def main():
    G = {k: glifos(k) for k in (102, 103)}
    # espaço e redução horizontal comuns aos dois ícones
    disponivel = 128 - 2 * (MARGEM + BRILHO)
    escolha = None
    for fh in np.arange(1.0, 0.69, -0.01):              # o MENOR estreitamento possível…
        for gap in np.arange(3.0, 0.99, -0.25):          # …depois de apertar o espaço entre letras até 1 px
            if all(W <= disponivel for k in G for _, W in montar(G[k], fh, gap)):
                escolha = (gap, fh); break
        if escolha:
            break
    gap, fh = escolha
    med = dict(espaco_max_px=round(float(gap), 2), largura_letras=round(float(fh), 3), margem_px=MARGEM)
    for k in (102, 103):
        info = RA.analisar(k)
        pos = montar(G[k], fh, gap)
        tc = rasterizar(G[k], pos, fh)
        mw = marca(k, G[k])
        out = compor(info, tc, mw)
        im = Image.fromarray(out, "RGBA")
        if len(np.unique(out.reshape(-1, 4), axis=0)) > 256:
            im = im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        im.save(SAI / f"ORN{k}_ornament.png")
        ys, xs = np.where(tc > 0.3)
        med[k] = dict(letras_por_linha=[len(L["letras"]) for L in G[k]], altura_letras_px=[round(max(g["h"] for g in L["letras"]), 2) for L in G[k]],
                      largura_linhas_px=[round(W, 1) for _, W in pos], caixa_texto=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                      cores=len(np.unique(np.array(im).reshape(-1, 4), axis=0)))
    json.dump(med, open(SAI / "medidas_aluna_ref.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
