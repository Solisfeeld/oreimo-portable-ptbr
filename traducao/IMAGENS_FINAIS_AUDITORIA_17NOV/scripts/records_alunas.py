#!/usr/bin/env python3
"""D2 Records 102 「中学生」 e 103 「高校生」 — ornamento 128×128 (a base do cut-in e do ícone pequeno vem dele).

Texto PT = nome que estes Records já têm no texto do jogo (envpsp do D2): 2590 "Aluna do fundamental", 2593 "Aluna do ensino
médio" (feminino pelo contexto: resposta a "a sua namorada é do fundamental?", _AKYO_0000A — é a Kanako). Na arte, como no EN,
em maiúsculas e em 2 linhas: "ALUNA DO" / "FUNDAMENTAL" e "ALUNA DO" / "ENSINO MÉDIO" (mesmo corpo nos dois ícones).

Arte JP medida (decomposição em camadas; cor única por ícone, só o alfa varia):
  * fundo: cor única C (102: 12,162,154; 103: 237,105,65) com alfa em degradê radial e cantos arredondados — reconstruído
    por um polinômio 2D (grau 8) ajustado nos pixels limpos (resíduo médio < 1 nível de alfa); onde o JP é fundo limpo, o
    pixel JP fica;
  * marca d'água: o 1º caractere do rótulo (中/高) gigante, = alfa do fundo × 0,46 (medido). EN: a 1ª palavra ("MIDDLE",
    "HIGH"). PT: a 1ª palavra, "ALUNA", grande, com o mesmo fator de alfa (regra comum ao JP e ao EN: 1º termo do rótulo);
  * texto branco puro com brilho escuro (cor Cg medida, alfa = s·Gauss(dilata(texto, r), σ), ajustado no JP).
Fonte: M PLUS Rounded 1c ExtraBold (o JP é gótica pesada; o EN, sem serifa arredondada) — maiúsculas, como o EN.
  build/venv/bin/python records_alunas.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
B = ROOT / "build/imagens/disco2"
MR = ROOT / "ferramentas/fontes/mplusrounded1c"
TXT = {102: ("ALUNA DO", "FUNDAMENTAL"), 103: ("ALUNA DO", "ENSINO MÉDIO")}
MARCA = "ALUNA"
K = 8


def base_poly(A, ok, deg=8):
    H, W = A.shape; yy, xx = np.mgrid[0:H, 0:W]
    u, v = (xx - 63.5) / 64, (yy - 63.5) / 64
    X = np.stack([u ** i * v ** j for i in range(deg + 1) for j in range(deg + 1) if i + j <= deg], -1)
    sel = ok.copy()
    for _ in range(6):
        c, *_ = np.linalg.lstsq(X[sel], A[sel], rcond=None)
        F = X @ c
        sel = ok & (A > F * 0.85 - 1)
    return F, sel


def cobertura(txts, font, centros_x, bases_y, tracking=0.0, shape=(128, 128)):
    H, W = shape
    im = Image.new("L", (W * K, H * K), 0); d = ImageDraw.Draw(im)
    for t, cx, yb in zip(txts, centros_x, bases_y):
        w = font.getlength(t) + tracking * K * (len(t) - 1)
        x = cx * K - w / 2
        for ch in t:
            d.text((x, yb * K), ch, font=font, anchor="ls", fill=255)
            x += font.getlength(ch) + tracking * K
    return np.array(im.resize((W, H), Image.BOX)).astype(float) / 255


def brilho(tc, r, sig):
    m = tc if r == 0 else cv2.dilate(tc, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), sig)


def analisar(k):
    a = np.array(Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").convert("RGBA")).astype(float)
    cols, cnt = np.unique(a.reshape(-1, 4)[:, :3].astype(int), axis=0, return_counts=True); C = cols[cnt.argmax()].astype(float)
    dentro = a[..., 3] > 0
    limpo = (np.abs(a[..., :3] - C).max(-1) <= 3) & dentro
    tg = cv2.dilate((~limpo & dentro).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    F, sel = base_poly(a[..., 3], limpo & ~tg)
    wm = limpo & ~tg & ~sel
    fator = float(np.median(a[..., 3][wm] / np.maximum(F[wm], 1)))
    Ab = np.where(sel, a[..., 3], F) / 255
    Ab[~dentro] = 0
    # texto e brilho do JP
    al = a[..., 3] / 255
    ag = np.clip((al - Ab) / np.maximum(1 - Ab, 1e-3), 0, 1)
    branco = (a[..., :3].min(-1) > 200) & (a[..., 3] > 200)
    forte = (ag > 0.15) & ~cv2.dilate(branco.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (a[..., :3].max(-1) < C.max())
    P = a[..., :3] * al[..., None]
    # cor do brilho por mínimos quadrados: P = Cg·ag + (1 − ag)·C·Ab
    w = ag[forte][:, None]
    Cg = np.clip(((P - (1 - ag[..., None]) * C * Ab[..., None])[forte] * w).sum(0) / (w ** 2).sum(), 0, 255)
    g = Cg[1] if C[1] > C[0] else Cg[0]; ch = 1 if C[1] > C[0] else 0
    tc = np.clip((a[..., ch] - g) / (255 - g), 0, 1) * (a[..., 3] > 200) * (a[..., :3].min(-1) > Cg.max() + 10)
    alvo = ~branco & ~cv2.dilate(branco.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & dentro & ~wm
    melhor = None
    for r in (0, 1, 2, 3):
        for sig in np.arange(1.0, 5.01, 0.25):
            b = brilho(tc, r, sig)[alvo]; y = ag[alvo]
            for s in np.arange(0.3, 6.01, 0.05):
                e = float(((np.clip(s * b, 0, 1) - y) ** 2).mean())
                if melhor is None or e < melhor[0]:
                    melhor = (e, r, float(sig), float(s))
    return dict(a=a, C=C, F=F, sel=sel, wm=wm, fator=fator, Ab=Ab, dentro=dentro, Cg=Cg, tc=tc, ajuste=melhor)


def compor(info, linhas, fonte_px, marca_px, marca_xy, bases):
    a, C, Cg, dentro = info["a"], info["C"], info["Cg"], info["dentro"]
    _, r, sig, s = info["ajuste"]
    Ab = np.where(info["sel"], a[..., 3], info["F"]) / 255; Ab[~dentro] = 0
    fm = ImageFont.truetype(str(MR / "MPLUSRounded1c-Black.ttf"), int(round(marca_px * K)))
    mw = cobertura([MARCA], fm, [marca_xy[0]], [marca_xy[1]])
    Ab = Ab * (1 - (1 - info["fator"]) * mw)
    ft = ImageFont.truetype(str(MR / "MPLUSRounded1c-ExtraBold.ttf"), int(round(fonte_px * K)))
    tc = cobertura(list(linhas), ft, [63.5, 63.5], bases, tracking=-0.15)
    ag = np.clip(s * brilho(tc.astype(np.float32), r, sig), 0, 1) * dentro
    # pré-multiplicado: fundo → brilho → texto
    P = C * Ab[..., None]; A = Ab.copy()
    P = Cg * ag[..., None] + (1 - ag[..., None]) * P; A = ag + (1 - ag) * A
    P = 255 * tc[..., None] + (1 - tc[..., None]) * P; A = tc + (1 - tc) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    out = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8)
    out[~dentro] = (255, 255, 255, 0)
    return out, tc, ft


def na_paleta(im, jp):
    o = np.array(im).astype(float); pal = np.unique(np.array(jp).reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    un, inv = np.unique(o.reshape(-1, 4), axis=0, return_inverse=True)
    r = pal[((pre(un)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)][inv.ravel()].reshape(o.shape).astype(np.uint8)
    return Image.fromarray(r, "RGBA")


def main():
    sai = OUT / "candidatas/d2/records"; sai.mkdir(parents=True, exist_ok=True)
    med = {}
    for k in (102, 103):
        info = analisar(k)
        out, tc, ft = compor(info, TXT[k], 16.4, 40, (63.5, 82), [59, 83])
        jp = Image.open(B / f"jp/image_ornament__ORN{k}.gim.png").convert("RGBA")
        im = Image.fromarray(out, "RGBA")
        n = len(np.unique(out.reshape(-1, 4), axis=0))
        if n > 256:
            im = im.quantize(256, method=Image.Quantize.LIBIMAGEQUANT, dither=Image.Dither.NONE).convert("RGBA")
        im.save(sai / f"ORN{k}_ornament.png")
        ys, xs = np.where(tc > 0.3)
        med[k] = dict(texto=list(TXT[k]), cor_fundo=info["C"].tolist(), cor_brilho=np.round(info["Cg"], 1).tolist(),
                      fator_alfa_marca=round(info["fator"], 3), ajuste_brilho=dict(erro=round(info["ajuste"][0], 5), dilata=info["ajuste"][1],
                      sigma=info["ajuste"][2], ganho=round(info["ajuste"][3], 2)), caixa_texto=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                      cores=len(np.unique(np.array(im).reshape(-1, 4), axis=0)))
        print(k, med[k])
    json.dump(med, open(sai / "medidas_alunas.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
