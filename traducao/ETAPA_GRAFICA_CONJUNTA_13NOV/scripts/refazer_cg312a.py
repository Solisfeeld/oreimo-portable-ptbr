#!/usr/bin/env python3
"""Etapa gráfica (lote 8): CG312A do Disco 2 — título 「高坂大介のぼっこぼこ人生相談室」 sobre papel japonês. Cópia isolada.

  build/venv/bin/python refazer_cg312a.py SAIDA.png [--fonte-grande permanentmarker|sedgwick] [--aspereza 1.0]

Medido no JP (512×272, arte em x 0–479; à direita, branco transparente): papel claro (luminância 240–252) com fibras;
tinta preta pura (0,0,0). Linha pequena 「高坂大介のぼっこぼこ」 (gótica pesada) em y 61–99, x 38–310; linha grande
「人生相談室」 (pincel sumi, bordas ásperas e respingos) em y 101–197, x 16–456.
Tradução (provisória; NT no relatório): 人生相談室 = "Sala de conselhos de vida" (termo já usado no Disco 2 para a sala do
Kyousuke, _DSAO_0024A @1); 高坂大介の = "de Kousaka Daisuke" (ordem japonesa dos nomes, GLOSSARIO); ぼっこぼこ = (dar) uma
surra, "na porrada". Composição como o JP: linha pequena em cima ("De Kousaka Daisuke, na porrada:"), título grande
embaixo ("Sala de Conselhos de Vida", 2 linhas para manter o corpo grande do pincel).
Papel: a área do texto JP é refeita com a baixa frequência do inpaint (TELEA) + a textura fina (alta frequência) de
faixas de papel limpas da própria imagem (y 0–55 e 202–271), em blocos com deslocamento; fora da máscara, pixels JP.
Fontes: linha pequena Noto Sans JP Black (gótica pesada); linha grande Permanent Marker (pincel/marcador, OFL), com
bordas ásperas (ruído na borda, a×1 px) imitando o pincel seco do JP.
"""
import argparse
import glob
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
FT = Path("/home/mike/Documentos/Oreimo/ferramentas/fontes")
GRANDE = {"permanentmarker": FT / "permanentmarker/PermanentMarker-Regular.ttf",
          "sedgwick": E / "fontes_experimentais/pincel_dl/SedgwickAveDisplay-Regular.ttf"}
PEQUENA = (FT / "notosansjp/NotoSansJP[wght].ttf", "Black")
K = 4


def papel(a, mask):
    rgb = a[..., :3].astype(np.float32)
    baixa = cv2.inpaint(np.ascontiguousarray(a[..., :3]), mask.astype(np.uint8), 7, cv2.INPAINT_TELEA).astype(np.float32)
    baixa = cv2.GaussianBlur(baixa, (0, 0), 6)
    hf_fonte = rgb - cv2.GaussianBlur(rgb, (0, 0), 6)
    limpo = np.zeros(a.shape[:2], bool)
    limpo[0:55, 0:480] = True
    limpo[202:272, 0:480] = True
    limpo &= ~cv2.dilate(mask.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    rng = np.random.default_rng(312)
    hf = np.zeros_like(rgb)
    bandas = [(0, 55), (202, 272)]
    for by in range(0, 272, 48):
        for bx in range(0, 480, 64):
            y0b, y1b = bandas[rng.integers(2)]
            sy = rng.integers(y0b, y1b - 48 + 1) if y1b - y0b >= 48 else y0b
            sx = rng.integers(0, 480 - 64)
            blk = hf_fonte[sy:sy + 48, sx:sx + 64]
            h, w = min(48, 272 - by), min(64, 480 - bx)
            hf[by:by + h, bx:bx + w] = blk[:h, :w]
    novo = np.clip(baixa + hf, 0, 255)
    # mistura suave na borda da máscara
    w = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 1.2)
    w = np.maximum(w, mask.astype(np.float32))
    out = rgb * (1 - w[..., None]) + novo * w[..., None]
    return out


def mascara_texto(a):
    lum = a[..., :3].astype(np.float32).mean(-1)
    m = (lum < 232) & (a[..., 3] > 0)
    reg = np.zeros(m.shape, bool)
    reg[55:203, 8:475] = True
    m &= reg
    return cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))) > 0


def texto_mask(W, H, linhas):
    """[(texto, fonte, corpo, x, base)] → máscara 0–1 a 4×"""
    m = Image.new("L", (W * K, H * K), 0)
    d = ImageDraw.Draw(m)
    for t, f, x, base in linhas:
        d.text((x * K, base * K), t, font=f, anchor="ls", fill=255)
    return np.array(m).astype(np.float32) / 255


def engrossa(m, px):
    if px <= 0:
        return m
    r = int(round(px * K))
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))


def aspero(m, amp, semente=7):
    """borda áspera: limiar da distância assinada + ruído suave (escala de ~1,5 px), a 4×"""
    if amp <= 0:
        return m
    b = m > 0.5
    din = cv2.distanceTransform(b.astype(np.uint8), cv2.DIST_L2, 5)
    dout = cv2.distanceTransform((~b).astype(np.uint8), cv2.DIST_L2, 5)
    sd = (din - dout) / K
    rng = np.random.default_rng(semente)
    ruido = cv2.GaussianBlur(rng.standard_normal(m.shape).astype(np.float32), (0, 0), 1.5 * K)
    ruido /= ruido.std() + 1e-6
    # traços secos: riscos horizontais claros dentro da letra (como o pincel sumi do JP), suaves
    riscos = cv2.GaussianBlur(rng.standard_normal((m.shape[0], 1)).astype(np.float32), (0, 0), 0.6 * K)
    riscos = np.repeat(riscos / (riscos.std() + 1e-6), m.shape[1], 1)
    campo = sd + amp * 0.6 * ruido - np.where(sd > 1.2, 0, 0) - 0.25 * amp * np.clip(riscos - 1.6, 0, None) * (sd > 0.8)
    return np.clip(campo * K / 2 + 0.5, 0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--fonte-grande", default="permanentmarker", choices=list(GRANDE))
    ap.add_argument("--aspereza", type=float, default=1.0)
    ap.add_argument("--pequena", default="De Kousaka Daisuke, na porrada:")
    ap.add_argument("--grande", default="SALA DE CONSELHOS|DE VIDA")
    ap.add_argument("--peso-grande", type=float, default=1.5, help="engrossa o traço do pincel (px, dilatação a 4×)")
    ap.add_argument("--corpo-pequena", type=float, default=22)
    ap.add_argument("--peso-pequena", type=float, default=0.4)
    a = ap.parse_args()
    jp = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG312A.gim.png"))[0]).convert("RGBA"))
    H, W = jp.shape[:2]
    m = mascara_texto(jp)
    rgb = papel(jp, m)
    # linha pequena: gótica pesada, maiúsculas de ~15 px, início em x 38 (como o JP), base em 94
    fp = ImageFont.truetype(str(PEQUENA[0]), int(a.corpo_pequena * K))
    fp.set_variation_by_name(PEQUENA[1])
    peq = engrossa(texto_mask(W, H, [(a.pequena, fp, 38, 96)]), a.peso_pequena)
    # linha grande: 2 linhas, mesmo corpo, início em x 16 (como o JP); corpo = o maior em que a linha mais larga cabe
    # até x 462
    l1, l2 = a.grande.split("|")
    corpo = 60
    while True:
        fg = ImageFont.truetype(str(GRANDE[a.fonte_grande]), corpo * K)
        larg = max(fg.getlength(t) for t in (l1, l2)) / K
        if 16 + larg + 2 * a.peso_grande <= 462:
            break
        corpo -= 1
    bb = fg.getbbox("SCV", anchor="ls")
    cap = -bb[1] / K
    # as duas linhas empilhadas (entrelinha = 1,22 × maiúsculas) e centradas na faixa da linha grande do JP (y 101–197);
    # a 1ª alinhada à esquerda em x 16, a 2ª à direita no fim da 1ª (bloco único, como o letreiro JP)
    passo = cap * 1.22
    base1 = (101 + 197) / 2 - (passo + cap) / 2 + cap
    base2 = base1 + passo
    x2 = 16 + fg.getlength(l1) / K - fg.getlength(l2) / K
    gra = texto_mask(W, H, [(l1, fg, 16, base1), (l2, fg, x2, base2)])
    gra = aspero(engrossa(gra, a.peso_grande), a.aspereza)
    cob = np.maximum(peq, gra)
    cob = cv2.resize(cob, (W, H), interpolation=cv2.INTER_AREA)
    out = rgb * (1 - cob[..., None])                     # tinta preta pura (0,0,0), como o JP
    o = np.dstack([out.round().clip(0, 255), jp[..., 3]]).astype(np.uint8)
    o[:, 480:] = jp[:, 480:]
    # paleta do JP (P8): vizinho mais próximo
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    flat = o.reshape(-1, 4).astype(float)
    un, inv = np.unique(flat, axis=0, return_inverse=True)
    idx = ((un[:, None] - pal[None]) ** 2).sum(2).argmin(1)
    o = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8)
    Image.fromarray(o, "RGBA").save(a.saida)
    print(Path(a.saida).name, f"| máscara JP {int(m.sum())} px | corpo grande {corpo} (maiúsculas {cap:.1f} px), bases {base1:.0f}/{base2:.0f}")


if __name__ == "__main__":
    main()
