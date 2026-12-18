#!/usr/bin/env python3
"""D2 Record 120 — rodada 17/11-B: COPIAR a referência do Mike (referencias_mike/ref_ORN120_razao_instinto.png).

Referência registrada na textura (escala 1,15, deslocamento 9, 7; correlação 0,83 com o EN fora do texto). Medido nela:
  * INSTINTO: as MESMAS letras do EN (altura idêntica, y 74–99), redistribuídas para ocupar a largura toda (x 1–128):
    x_ref ≈ 1,049·x_atual − 3,3. Reproduzido com as letras do EN (I N S T I N + T final do EN + O = C espelhado, como na
    rodada anterior) deslocadas em pixels inteiros para as posições da referência — sem reamostrar (não borra).
    Bordas: o I encosta na borda esquerda e o O na direita, como na referência.
  * RAZÃO: maiúsculas em serifa pesada e larga (C059 Bold = Century Schoolbook: mesma largura da referência, 77,5 × 77 px
    da captura), azul-escuro em degradê com contorno branco de 2 px (= EN). Na referência a versal tem ≈ 13 px; pedido:
    "RAZÃO menor" → versal 10 px (≈ 77 %), mesmo centro horizontal (x 49,6) e mesma linha de base (y 34) da referência.
Fundo atrás das letras antigas: reconstrução geométrica de records_120.py (anel = ao longo do círculo; raios = ao longo do raio).
  build/venv/bin/python records_120_ref.py [--versal 10]
"""
import argparse, json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import records_120 as r120

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN120.gim.png"
FS = "/usr/share/fonts/opentype/urw-base35/C059-Bold.otf"
K = 8
FONTES_EN = [(4, 11), (13, 27), (29, 43), (45, 60), (62, 69), (72, 85), (88, 108), (110, 125)]   # I N S T I N C T (miolo)
# PT: (letra-fonte do EN, x esquerdo do miolo na referência)
PT = [(0, 1), (1, 10), (2, 27), (3, 44), (4, 62), (5, 72), (7, 89), ("O", 107)]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--versal", type=float, default=10.0); ap.add_argument("--saida", default="ORN120_ornament.png")
    ar = ap.parse_args()
    en_im = Image.open(EN).convert("RGBA"); a = np.array(en_im); ai = a.astype(int)
    r, g, b = ai[..., 0], ai[..., 1], ai[..., 2]; col = np.arange(128)[None]
    miolo = (g < 60) & (b < 60) & (r < 200); miolo[:60] = False; miolo[105:] = False
    letra = [r120.dil(miolo & (col >= x0) & (col <= x1)) for x0, x1 in FONTES_EN]      # miolo + contorno de 2 px
    velho = r120.dil(np.any(letra, 0), np.ones((3, 3), np.uint8))
    novo = np.zeros_like(a); mn = np.zeros(a.shape[:2], bool)
    for fonte, x_novo in PT:
        if fonte == "O":
            eixo = 98; m = letra[6] & (col <= eixo); ys, xs = np.where(m)
            pares = [(y, x, x - 88 + x_novo) for y, x in zip(ys, xs)] + [(y, x, 2 * eixo - x - 88 + x_novo) for y, x in zip(ys, xs)]
        else:
            x0 = FONTES_EN[fonte][0]; ys, xs = np.where(letra[fonte])
            pares = [(y, x, x - x0 + x_novo) for y, x in zip(ys, xs)]
        for y, x, xx in pares:
            if 0 <= xx < 128:
                novo[y, xx] = a[y, x]; mn[y, xx] = True
    buraco = velho & ~mn
    out = r120.preencher(a, buraco, r120.dil(miolo, np.ones((3, 3), np.uint8)) | velho & ~buraco | mn)
    out[mn] = novo[mn]
    # ---- reason → RAZÃO
    azul = (r < 40) & (b > g) & (b < 150) & (g < 110); azul[50:] = False
    for s in np.arange(8, 40, 0.25):
        f = ImageFont.truetype(FS, int(round(s * K))); bb = f.getbbox("RAZO", anchor="ls")
        if -bb[1] / K >= ar.versal:
            break
    cx, base = 49.6, 34
    w = f.getlength("RAZÃO")
    im = Image.new("L", (128 * K, 128 * K), 0); d = ImageDraw.Draw(im)
    d.text((cx * K - w / 2, base * K), "RAZÃO", font=f, anchor="ls", fill=255, stroke_width=int(0.3 * K), stroke_fill=255)   # reforço de peso (a referência é mais pesada)
    cob = np.array(im.resize((128, 128), Image.BOX)).astype(np.float32) / 255
    contorno = np.clip(cv2.dilate(cob, r120.DISCO), 0, 1)
    velho2 = r120.dil(r120.dil(azul), np.ones((3, 3), np.uint8))
    buraco2 = velho2 & ~(contorno > 0.5)
    out = r120.preencher(out, buraco2, mn | r120.dil(r120.dil(azul), np.ones((3, 3), np.uint8)) | (contorno > 0))
    ys, xs = np.where(cob > 0.3); y_top = ys.min()
    yy = np.arange(128)[:, None, None].astype(float)
    t = np.clip((yy - (base - ar.versal)) / ar.versal, 0, 1)
    cor = np.array([2, 34, 51.]) * (1 - t) + np.array([2, 84, 122.]) * t
    A = out[..., 3].astype(float) / 255; P = out[..., :3].astype(float) * A[..., None]
    c_, l_ = contorno[..., None], cob[..., None]
    P = 255 * c_ + (1 - c_) * P; A = contorno + (1 - contorno) * A
    P = cor * l_ + (1 - l_) * P; A = cob + (1 - cob) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    out = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8)
    mudou = (out.astype(int) != a.astype(int)).any(-1)
    im = r120.na_paleta(Image.fromarray(out, "RGBA"), en_im, mudou)
    sai = OUT / "candidatas/d2/records"; im.save(sai / ar.saida)
    o = np.array(im).astype(int)
    m2 = (o[..., 1] < 60) & (o[..., 2] < 60) & (o[..., 0] < 200); m2[:60] = 0; m2[105:] = 0
    yy2, xx2 = np.where(m2)
    info = dict(arquivo=ar.saida, instinto_miolo_x=[int(xx2.min()), int(xx2.max())], instinto_y=[int(yy2.min()), int(yy2.max())],
                razao_versal_px=ar.versal, razao_corpo_fonte=float(s), razao_caixa=[int(xs.min()), int(y_top), int(xs.max()), int(ys.max())],
                px_reconstruidos=int(buraco.sum() + buraco2.sum()), cores=len(np.unique(o.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / f"medidas_{Path(ar.saida).stem}.json", "w"), indent=1, ensure_ascii=False)
    print(info)


if __name__ == "__main__":
    main()
