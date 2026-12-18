#!/usr/bin/env python3
"""Retomada 16/11 — botões Iniciar/Ajuda/Sair (bd_tmenu.gim) v4: LETTERING com peso ajustado à mão sobre a v3.
Mesmas manchas da v3 (tmenu_v3.mancha_v3, não redesenhadas), texto reto, mesma geometria nas duas colunas, cores do JP.

Medido (2×distância à borda na crista do traço, a 4×; cobertura ÷ caixa):
  JP スタート/ヘルプ/やめる: traço 3,0–3,2 px, uniforme; ocupação 0,33–0,36 (やめる 0,50); altura 20–21 px.
  v3 Iniciar/Ajuda/Sair:     traço 4,5 px; ocupação 0,48–0,60 → mais pesada e fechada que o JP; Sair com menos tinta.
v4: contornos da v3 (Barlow Condensed ExtraBold, a mesma base) desenhados a K× com maiúscula CAP px e, LETRA A LETRA,
afinados separadamente na horizontal (hastes) e na vertical (barras) — parâmetros em PESO — com as letras na mesma
posição (os vãos e os miolos abrem, como no japonês); pingos do i e do j preservados (PINGO); depois, CORRECOES =
pixels editados à mão na resolução final, conferidos a 1×.

  tmenu_v4.py DISCO SAIDA.png [--cap 20]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tmenu_v2 as v2, tmenu_v3 as v3  # noqa: E402

K = 8
# afinamento por letra, em px a 1×, de CADA lado: (hastes verticais = erosão horizontal, barras = erosão vertical)
PESO = {
    # hastes retas: mais afinadas; curvas (S, a, c): menos (a curva fina se apaga a 1×); diagonais/braços: moderado
    "I": (0.72, 0.40), "n": (0.72, 0.42), "i": (0.70, 0.40), "c": (0.62, 0.45), "a": (0.64, 0.45), "r": (0.66, 0.36),
    "A": (0.62, 0.40), "j": (0.66, 0.36), "u": (0.72, 0.42), "d": (0.70, 0.45),
    "S": (0.58, 0.46),
}
MIOLO = {"a": 0.55}   # abre o espaço interno fechado (px a 1×): tira tinta SÓ em volta do miolo (a 1× o bojo do a fechava)
PINGO = 0.25          # pingos do i/j: afinamento menor (não somem a 1×)
ESPACO = {"Iniciar": 0.30, "Ajuda": 0.25, "Sair": 1.00}     # espaçamento extra (px a 1×): só para equilibrar a palavra
CORRECOES = {}        # (disco, palavra) → [(x, y, cobertura)] em px da palavra a 1× (preenchido após conferência a 1×)


def fonte(cap):
    return v3.fonte(cap)


def letra(ch, f):
    r = Image.new("L", (40 * K, 40 * K), 0)
    ImageDraw.Draw(r).text((8 * K, 30 * K), ch, font=f, anchor="ls", fill=255)
    g = np.array(r) > 127
    eh, ev = PESO.get(ch, (0.5, 0.35))
    kh, kv = int(round(eh * K)), int(round(ev * K))
    # pingo (i, j): componente acima da altura-x → afina menos
    n, lab, st, _ = cv2.connectedComponentsWithStats(g.astype(np.uint8), 8)
    out = np.zeros_like(g)
    for i in range(1, n):
        comp = lab == i
        pingo = ch in "ij" and st[i, cv2.CC_STAT_HEIGHT] < 6 * K and st[i, cv2.CC_STAT_TOP] < 20 * K
        a, b = (int(round(PINGO * K)), int(round(PINGO * K))) if pingo else (kh, kv)
        e = cv2.erode(comp.astype(np.uint8), np.ones((2 * b + 1, 2 * a + 1), np.uint8)) > 0
        # cantos: abre e fecha um pouco para tirar degraus da erosão retangular
        e = cv2.morphologyEx(e.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0
        out |= e
    r = MIOLO.get(ch, 0)
    if r:
        cheio = out.copy().astype(np.uint8)
        h, w = cheio.shape
        msk = np.zeros((h + 2, w + 2), np.uint8)
        cv2.floodFill(cheio, msk, (0, 0), 1)
        miolo = cheio == 0                                   # fundo cercado pela letra
        cresce = cv2.dilate(miolo.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r * K) + 1,) * 2)) > 0
        out &= ~cresce
    return out


def palavra(texto, f):
    trk = ESPACO.get(texto, 0.0)
    W = int(f.getlength(texto) + (len(texto) * trk + 40) * K)
    m = np.zeros((40 * K, W), bool)
    x = 0.0
    for ch in texto:
        g = letra(ch, f)
        xi = int(round(x))
        w = min(g.shape[1], W - xi)
        m[:, xi:xi + w] |= g[:, :w]
        x += f.getlength(ch) + trk * K
    m = m.astype(np.uint8) * 255
    xs = np.nonzero(m.any(0))[0]
    return m[:, xs.min():xs.max() + 1]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("disco", type=int); ap.add_argument("saida")
    ap.add_argument("--cap", type=float, default=20.0)
    o_ = ap.parse_args()
    jp = v2.jp_tex(o_.disco)
    branco, cor = v2.cores_texto(jp)
    a, _, _ = v3.mancha_v3(jp)                      # manchas da v3, como estão
    f, corpo = fonte(o_.cap)
    print(f"Disco {o_.disco}: Barlow Condensed ExtraBold (contornos da v3) corpo {corpo:.3f} (maiúscula {o_.cap} px), peso ajustado letra a letra")
    B = a[..., 3] > 128
    out = a.astype(np.float32)
    cobs = []
    for li, txt in enumerate(v2.PALAVRAS):
        m = palavra(txt, f)
        Hm, Wm = m.shape
        yy = np.nonzero(m.any(1))[0]
        bb = B[li * 56:(li + 1) * 56, 0:128]
        ys, xs = np.nonzero(bb)
        cx, cy = v2.centro_visual(bb, Wm / K, (yy.max() + 1 - yy.min()) / K, (xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2)
        tela = np.zeros((56 * K, 128 * K), np.float32)
        px = int(round(cx * K - Wm / 2)); py = int(round(cy * K - (yy.min() + yy.max() + 1) / 2))
        sub = m[max(0, -py):, max(0, -px):] / 255.0
        h = min(sub.shape[0], tela.shape[0] - max(0, py)); w = min(sub.shape[1], tela.shape[1] - max(0, px))
        tela[max(0, py):max(0, py) + h, max(0, px):max(0, px) + w] = sub[:h, :w]
        cob = cv2.resize(tela, (128, 56), interpolation=cv2.INTER_AREA)
        for (x, y, v) in CORRECOES.get((o_.disco, txt), []):
            cob[y, x] = v
        cobs.append(cob)
        cc = np.nonzero(cob.max(0) >= 0.5)[0]; rr = np.nonzero(cob.max(1) >= 0.5)[0]
        big = cv2.resize(cob, (512, 224), interpolation=cv2.INTER_LINEAR) > 0.5
        dt = cv2.distanceTransform(big.astype(np.uint8), cv2.DIST_L2, 5)
        crista = (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8)) - 1e-3) & (dt > 1)
        esp = 2 * dt[crista] / 4
        area = (cc.max() + 1 - cc.min()) * (rr.max() + 1 - rr.min())
        print(f"  {txt}: {cc.max() + 1 - cc.min()}×{rr.max() + 1 - rr.min()} px | traço mediana {np.median(esp):.2f} (p25 {np.percentile(esp, 25):.2f}, p75 "
              f"{np.percentile(esp, 75):.2f}) | tinta {cob.sum():.0f} | ocupação {cob.sum() / area:.2f} | fora da mancha {int(((cob >= 0.5) & ~bb).sum())} px")
        for col, c in ((0, branco), (1, cor)):
            reg = out[li * 56:(li + 1) * 56, col * 128:(col + 1) * 128]
            k = cob[..., None]
            reg[..., :3] = reg[..., :3] * (1 - k) + np.array(c, np.float32) * k
            reg[..., 3] = np.maximum(reg[..., 3], cob * 255)
    o = out.round().clip(0, 255).astype(np.uint8)
    o[o[..., 3] == 0] = 0
    # P8 (≤ 256 cores) SEM mexer no que não é letra: fora da zona das letras ficam os valores exatos da mancha (v3) e do
    # fundo; só os pixels das letras são quantizados, com as cores que sobram na paleta
    base = a.copy(); base[base[..., 3] == 0] = 0
    letras = np.zeros(o.shape[:2], bool)
    for li, cob in enumerate(cobs):
        z = cv2.dilate((cob > 0.003).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        letras[li * 56:(li + 1) * 56, 0:128] |= z; letras[li * 56:(li + 1) * 56, 128:256] |= z
    q = o.astype(int).copy()
    q[~letras] = base[~letras]
    fixas = np.unique(q[~letras].reshape(-1, 4), axis=0)
    livres = 256 - len(fixas)
    px = o[letras]
    sub = Image.fromarray(px.reshape(1, -1, 4), "RGBA").quantize(max(2, livres), method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE)
    novas = np.unique(np.array(sub.convert("RGBA")).reshape(-1, 4), axis=0)
    pal = np.unique(np.concatenate([fixas, novas]), axis=0).astype(int)
    pre = lambda c: np.concatenate([c[..., :3] * c[..., 3:4] / 255.0, c[..., 3:4]], -1)
    idx = ((pre(px.astype(float))[:, None] - pre(pal.astype(float))[None]) ** 2).sum(2).argmin(1)
    q[letras] = pal[idx]
    err = np.abs(pre(q[letras].astype(float)) - pre(px.astype(float))).max(-1)
    fora = np.abs(q[~letras] - base[~letras]).max()
    print(f"  paleta: {len(fixas)} cores fixas (mancha/fundo intactos, |dif| fora das letras = {fora}) + {len(novas)} das letras;"
          f" erro nas letras médio {err.mean():.2f}, máx {err.max():.0f}; total {len(np.unique(q.reshape(-1, 4), axis=0))} cores")
    Image.fromarray(q.astype(np.uint8), "RGBA").save(o_.saida)
    np.save(Path(o_.saida).with_suffix(".cob.npy"), np.stack(cobs))


if __name__ == "__main__":
    main()
