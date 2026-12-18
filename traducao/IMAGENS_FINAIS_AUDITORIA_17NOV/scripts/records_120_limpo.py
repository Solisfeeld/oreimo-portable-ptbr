#!/usr/bin/env python3
"""D2 Record 120 — rodada 17/11-C (correção pedida pelo Mike): "RAZÃO / INSTINTO" igual à referência, tecnicamente limpo.

Problemas da candidata 17/11-B (records_120_ref.py), confirmados na textura:
  * INSTINTO passava da área útil: a coluna 0 ficava opaca (no EN as colunas 0–1 são transparentes) e o O ia até a
    coluna 126 (redistribuição x_ref ≈ 1,049·x − 3,3 copiada da referência, que vai de borda a borda);
  * RAZÃO macio: renderizado em supersample 8× + reforço de traço → franja cinza e pontos no contorno branco.
Correção:
  * INSTINTO: as MESMAS letras do EN, pixel a pixel (sem reamostrar = nítido): I N S T I N do EN, T = T final do EN,
    O = C do EN com a metade esquerda espelhada. Distribuídas para ocupar a largura toda, como na referência, MAS dentro
    da área útil, com margem igual dos dois lados: contorno branco em x 2–125 (miolos em 4–123), 1 coluna entre letras
    (o espaçamento do próprio EN). Altura e linha = EN (y 73–98).
  * RAZÃO: mesmo desenho e tamanho da candidata B (C059 Bold, versal 10 px, centro x 49,6, base y 34), mas renderizado
    DIRETO na grade de 1× (FreeType com hinting: hastes alinhadas aos pixels, posição inteira) — sem supersample, sem
    reforço; contorno branco SÓLIDO de 2 px (disco) como o do "reason" do EN; degradê azul do EN.
  * Fundo atrás das letras antigas: a mesma reconstrução geométrica (records_120.preencher). Cores → paleta do EN.
  build/venv/bin/python records_120_limpo.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import records_120 as r120

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN120.gim.png"
FS = "/usr/share/fonts/opentype/urw-base35/C059-Bold.otf"
FONTES_EN = [(4, 11), (13, 27), (29, 43), (45, 60), (62, 69), (72, 85), (88, 108), (110, 125)]   # I N S T I N C T (miolo)
ORDEM = [0, 1, 2, 3, 4, 5, 7, "O"]                       # I N S T I N T O
LARG = {0: 8, 1: 15, 2: 15, 3: 16, 4: 8, 5: 14, 7: 16, "O": 21}
X_INI, X_FIM = 4, 123                                     # miolos; contorno de 2 px → 2–125


def posicoes():
    total = sum(LARG[k] for k in ORDEM); folga = (X_FIM - X_INI + 1) - total
    gaps = [folga // 7 + (1 if i < folga % 7 else 0) for i in range(7)]
    xs, x = [], X_INI
    for i, k in enumerate(ORDEM):
        xs.append(x); x += LARG[k] + (gaps[i] if i < 7 else 0)
    assert xs[-1] + LARG["O"] - 1 == X_FIM, xs
    return xs, gaps


def main():
    en_im = Image.open(EN).convert("RGBA"); a = np.array(en_im); ai = a.astype(int)
    r, g, b = ai[..., 0], ai[..., 1], ai[..., 2]; col = np.arange(128)[None]
    miolo = (g < 60) & (b < 60) & (r < 200); miolo[:60] = False; miolo[105:] = False
    letra = [r120.dil(miolo & (col >= x0) & (col <= x1)) for x0, x1 in FONTES_EN]
    velho = r120.dil(np.any(letra, 0), np.ones((3, 3), np.uint8))
    xs, gaps = posicoes()
    novo = np.zeros_like(a); mn = np.zeros(a.shape[:2], bool)
    for k, xn in zip(ORDEM, xs):
        if k == "O":
            eixo = 98; ys, xx = np.where(letra[6] & (col <= eixo))
            pares = [(y, x, x - 88 + xn) for y, x in zip(ys, xx)] + [(y, x, 2 * eixo - x - 88 + xn) for y, x in zip(ys, xx)]
        else:
            ys, xx = np.where(letra[k]); pares = [(y, x, x - FONTES_EN[k][0] + xn) for y, x in zip(ys, xx)]
        for y, x, xd in pares:
            assert 2 <= xd <= 125, ("passa da área útil", k, xd)
            novo[y, xd] = a[y, x]; mn[y, xd] = True
    # franja esbranquiçada do contorno antigo (antisserrilhado semitransparente além da máscara; o fundo de raios é amarelo,
    # B < 110, então só pega o branco do contorno) — entra na reconstrução
    franja = r120.dil(np.any(letra, 0), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) & (ai[..., :3].min(-1) > 200) & (ai[..., 3] > 0)
    velho = velho | franja
    buraco = velho & ~mn
    out = r120.preencher(a, buraco, r120.dil(miolo, np.ones((3, 3), np.uint8)) | velho & ~buraco | mn)
    out[mn] = novo[mn]
    # ---- RAZÃO nítido (1×, hinting)
    azul = (r < 40) & (b > g) & (b < 150) & (g < 110); azul[50:] = False
    VERSAL, CX, BASE = 10, 49.6, 34
    NEGRITO = int(__import__('os').environ.get('NEGRITO', '1'))   # a referência é mais pesada que a C059 Bold pura
    for s in range(8, 30):
        f = ImageFont.truetype(FS, s)
        if -f.getbbox("RAZO", anchor="ls")[1] >= VERSAL:
            break
    w = f.getlength("RAZÃO")
    cob = np.zeros((128, 128), np.float32)
    for dx in range(NEGRITO + 1):                 # negrito sintético nítido: o glifo de 1× repetido com deslocamento de 1 px inteiro
        im = Image.new("L", (128, 128), 0)
        ImageDraw.Draw(im).text((int(round(CX - (w + NEGRITO) / 2)) + dx, BASE), "RAZÃO", font=f, anchor="ls", fill=255)
        cob = np.maximum(cob, np.array(im).astype(np.float32) / 255)
    disco = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    contorno = np.clip(cv2.dilate(np.clip(cob * 2, 0, 1), disco), 0, 1)          # sólido onde há letra ≥ 50 %; 1 px de borda suave
    velho2 = r120.dil(r120.dil(azul), np.ones((3, 3), np.uint8))
    buraco2 = velho2 & ~(contorno > 0.5)
    out = r120.preencher(out, buraco2, mn | velho2 & ~buraco2 | (contorno > 0))
    yy = np.arange(128)[:, None, None].astype(float)
    t = np.clip((yy - (BASE - VERSAL)) / VERSAL, 0, 1)
    cor = np.array([2, 34, 51.]) * (1 - t) + np.array([2, 84, 122.]) * t
    A = out[..., 3].astype(float) / 255; P = out[..., :3].astype(float) * A[..., None]
    c_, l_ = contorno[..., None], cob[..., None]
    P = 255 * c_ + (1 - c_) * P; A = contorno + (1 - contorno) * A
    P = cor * l_ + (1 - l_) * P; A = cob + (1 - cob) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    out = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8)
    editado = buraco | mn | buraco2 | (contorno > 0) | (cob > 0)
    out[~editado] = a[~editado]                                       # fora das regiões editadas: EN byte a byte
    mudou = (out.astype(int) != a.astype(int)).any(-1)
    res = r120.na_paleta(Image.fromarray(out, "RGBA"), en_im, mudou)
    sai = OUT / "candidatas/d2/records"; res.save(sai / "ORN120_ornament.png")
    o = np.array(res).astype(int)
    op = (o[..., 3] > 200)[70:101]
    faixa = [int(min(np.where(rw)[0].min() for rw in op if rw.any())), int(max(np.where(rw)[0].max() for rw in op if rw.any()))]
    ys2, xs2 = np.where(cob > 0.5)
    parc = int(((cob > 0.05) & (cob < 0.95)).sum()); cheio = int((cob >= 0.95).sum())
    info = dict(instinto_miolos_x=dict(zip(["I", "N", "S", "T", "I2", "N2", "T2", "O"], xs)), espacos=gaps,
                instinto_faixa_opaca_x=faixa, colunas_0_1_transparentes_na_faixa=bool((o[70:101, :2, 3] < 200).all()),
                razao=dict(fonte="C059 Bold", negrito_sintetico_px=NEGRITO, corpo_px=s, versal_px=VERSAL, caixa=[int(xs2.min()), int(ys2.min()), int(xs2.max()), int(ys2.max())],
                           px_cheios=cheio, px_parciais=parc),
                px_reconstruidos=int(buraco.sum() + buraco2.sum()), px_alterados_vs_EN=int(mudou.sum()),
                cores=len(np.unique(o.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_120_limpo.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
