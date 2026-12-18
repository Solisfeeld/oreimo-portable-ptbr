#!/usr/bin/env python3
"""D2 Record 120 「理性 × 本能」 — EN "reason × INSTINCT" → PT "razão × INSTINTO" (ornamento 128×128; base do cut-in e do pequeno).

Decisão (rascunho do Mike: RAZÃO sobre o X azul, INSTINTO grande sobre o círculo vermelho — avaliado e mantido):
  * 理性 = razão, 本能 = instinto (o nome do Record no texto é "Seguir o instinto", envpsp 2655, e a descrição 2657 fala da
    "razão" que segura o impulso). O par × / ○ do JP (razão REPROVADA, instinto APROVADO) fica na arte, como no EN.
  * Caixa: o EN fez "reason" pequeno em minúsculas e "INSTINCT" enorme em maiúsculas — a hierarquia do JP (理性 pequeno,
    本能 enorme). PT segue o EN: "razão" em minúsculas (o til cabe acima da altura-x) e "INSTINTO".
Método (base = textura EN; só o texto muda; contorno branco de 2 px como o EN, medido):
  * INSTINTO: "INSTIN" são os pixels do EN; "CT" → "TO": o T é o T final do próprio EN (mesmo desenho, degradê e contorno),
    deslocado para o lugar do C; o O é o C do EN com a metade esquerda espelhada (o O didone desta fonte é simétrico), no
    lugar do T. Fundo descoberto (onde havia letra antiga e não há nova): reconstrução geométrica — o anel vermelho e o
    disco amarelo são círculos com centro (63,9; 85,6), raio externo 40,1 (medidos): DENTRO do anel cada pixel vem dos
    vizinhos limpos no MESMO RAIO (ao longo do círculo); FORA, os raios de sol são constantes ao longo do raio a partir do
    mesmo centro: cada pixel vem dos vizinhos limpos na MESMA DIREÇÃO.
  * razão: Liberation Serif Bold (OFL; a mais próxima do "reason" do EN entre as livres), corpo 26 (altura-x ≈ 12 px; o EN tem 11),
    sem espaçamento extra (largura ≈ 62 px; o "reason" tem 63: cobre o contorno antigo), degradê azul vertical medido no EN (2,34,51 → 2,84,122),
    contorno branco de 2 px. O que sobra do "reason" fora do novo contorno: mesma reconstrução (fora do anel).
  * Cores: só os pixels alterados vão para a cor mais próxima (pré-multiplicada) da PALETA DO EN.
  build/venv/bin/python records_120.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN120.gim.png"
FS = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
K = 8
CX, CY, R_EXT = 63.9, 85.6, 40.1
DISCO = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))       # contorno de 2 px


def dil(m, el=DISCO):
    return cv2.dilate(m.astype(np.uint8), el).astype(bool)


def preencher(img, buraco, proibido=None):
    """reconstrução geométrica (ver docstring): dentro do anel, ao longo do círculo; fora, ao longo do raio de sol"""
    """RGBA: interpola em pré-multiplicado (o fundo de raios é semitransparente)"""
    pm = img.astype(float).copy(); pm[..., :3] *= pm[..., 3:] / 255
    out = pm.copy(); H, W = buraco.shape
    pendentes = []
    limpo = ~buraco if proibido is None else ~(buraco | proibido)   # fonte da cópia: só fundo (nunca letra/contorno)
    for y, x in zip(*np.where(buraco)):
        dx, dy = x - CX, y - CY; r = np.hypot(dx, dy); th = np.arctan2(dy, dx)
        amostras = []
        if r <= R_EXT + 0.7:
            for sgn in (1, -1):
                for k in range(1, 200):
                    t = th + sgn * k * 0.5 / max(r, 1)
                    xx, yy = int(round(CX + r * np.cos(t))), int(round(CY + r * np.sin(t)))
                    if not (0 <= xx < W and 0 <= yy < H): break
                    if limpo[yy, xx] and np.hypot(xx - CX, yy - CY) <= R_EXT + 0.7:
                        amostras.append((k, pm[yy, xx])); break
        else:
            for sgn in (1, -1):
                for k in range(1, 200):
                    rr = r + sgn * k * 0.5
                    if rr <= R_EXT + 1.2: break
                    xx, yy = int(round(CX + rr * np.cos(th))), int(round(CY + rr * np.sin(th)))
                    if not (0 <= xx < W and 0 <= yy < H): break
                    if limpo[yy, xx]:
                        amostras.append((k, pm[yy, xx])); break
            if not amostras:          # miolo do O: o raio sai da imagem e volta ao anel sem achar fundo → ao longo do círculo
                for sgn in (1, -1):
                    for k in range(1, 200):
                        t = th + sgn * k * 0.5 / max(r, 1)
                        xx, yy = int(round(CX + r * np.cos(t))), int(round(CY + r * np.sin(t)))
                        if not (0 <= xx < W and 0 <= yy < H): break
                        if limpo[yy, xx] and np.hypot(xx - CX, yy - CY) > R_EXT + 1.2:
                            amostras.append((k, pm[yy, xx])); break
        if not amostras:              # (rodada B) centro do disco cercado de letras: resolve no fim por inpaint dos vizinhos
            pendentes.append((y, x)); continue
        if amostras:
            w = np.array([1 / d for d, _ in amostras]); c = np.array([c for _, c in amostras])
            out[y, x] = (c * w[:, None]).sum(0) / w.sum()
    if pendentes:
        mp = np.zeros((H, W), np.uint8)
        for y, x in pendentes: mp[y, x] = 1
        for c in range(4):
            out[..., c] = cv2.inpaint(np.clip(out[..., c], 0, 255).astype(np.uint8), mp, 3, cv2.INPAINT_TELEA)
    rgb = np.where(out[..., 3:] > 0, out[..., :3] * 255 / np.maximum(out[..., 3:], 1e-6), 255)
    return np.clip(np.round(np.dstack([rgb, out[..., 3]])), 0, 255).astype(np.uint8)


def na_paleta(im, ref, mudou):
    o = np.array(im).astype(float); pal = np.unique(np.array(ref).reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    idx = ((pre(o[mudou])[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    r = np.array(im).copy(); r[mudou] = pal[idx].astype(np.uint8)
    return Image.fromarray(r, "RGBA")


def main():
    en_im = Image.open(EN).convert("RGBA")
    a = np.array(en_im); ai = a.astype(int); r, g, b = ai[..., 0], ai[..., 1], ai[..., 2]
    col = np.arange(128)[None]
    # ---- INSTINCT → INSTINTO
    miolo = (g < 60) & (b < 60) & (r < 200); miolo[:60] = False; miolo[105:] = False
    C_x0, C_x1, T_x0, T_x1 = 88, 108, 110, 125
    mC = dil(miolo & (col >= C_x0) & (col <= C_x1)); mT = dil(miolo & (col >= T_x0) & (col <= T_x1))
    velho = dil(mC | mT, np.ones((3, 3), np.uint8))           # + franja antisserrilhada do contorno
    novo = np.zeros_like(a); mn = np.zeros(a.shape[:2], bool)
    ys, xs = np.where(mT); dx = C_x0 - T_x0
    novo[ys, xs + dx] = a[ys, xs]; mn[ys, xs + dx] = True
    eixo, o_off = 98, (T_x0 - 5) - C_x0                       # O: miolo em 105–125
    ys, xs = np.where(mC & (col <= eixo))
    for y, x in zip(ys, xs):
        for xx in (x + o_off, 2 * eixo - x + o_off):
            if 0 <= xx < 128 and not (mn[y, xx] and xx < T_x0 - 6):
                novo[y, xx] = a[y, x]; mn[y, xx] = True
    buraco = velho & ~mn
    out = a.copy()
    letras = dil(dil(miolo), np.ones((3, 3), np.uint8)) | mn
    out = preencher(a, buraco, letras)
    out[mn] = novo[mn]
    # ---- reason → razão
    azul = (r < 40) & (b > g) & (b < 150) & (g < 110); azul[50:] = False
    ys, xs = np.where(azul); x0e, x1e, base = xs.min(), xs.max() + 1, int(ys.max()) + 1
    f = ImageFont.truetype(FS, 26 * K)
    txt = "razão"; larg_nat = f.getlength(txt) / K
    trk = 0.0                                                    # sem espaçamento extra (1,4 px/letra ficou frouxo)
    im = Image.new("L", (128 * K, 128 * K), 0); d = ImageDraw.Draw(im)
    x = (x0e + x1e) / 2 * K - (larg_nat + trk * (len(txt) - 1)) * K / 2
    for ch in txt:
        d.text((x, base * K), ch, font=f, anchor="ls", fill=255); x += f.getlength(ch) + trk * K
    cob = np.array(im.resize((128, 128), Image.BOX)).astype(np.float32) / 255
    contorno = np.clip(cv2.dilate(cob, DISCO), 0, 1)
    velho2 = dil(dil(azul), np.ones((3, 3), np.uint8))
    buraco2 = velho2 & ~(contorno > 0.5)
    out = preencher(out, buraco2, letras | dil(dil(azul), np.ones((3, 3), np.uint8)) | (contorno > 0))
    yy = np.arange(128)[:, None, None].astype(float)
    t = np.clip((yy - 24) / (34 - 24), 0, 1)
    cor = np.array([2, 34, 51.]) * (1 - t) + np.array([2, 84, 122.]) * t
    # composição "over" em pré-multiplicado: fundo → contorno branco → letras
    A = out[..., 3].astype(float) / 255; P = out[..., :3].astype(float) * A[..., None]
    c_, l_ = contorno[..., None], cob[..., None]
    P = 255 * c_ + (1 - c_) * P; A = contorno + (1 - contorno) * A
    P = cor * l_ + (1 - l_) * P; A = cob + (1 - cob) * A
    rgb = np.where(A[..., None] > 0, P / np.maximum(A[..., None], 1e-6), 255)
    out = np.dstack([np.clip(np.round(rgb), 0, 255), np.clip(np.round(A * 255), 0, 255)]).astype(np.uint8)
    mudou = (out.astype(int) != a.astype(int)).any(-1)
    im = na_paleta(Image.fromarray(out, "RGBA"), en_im, mudou)
    sai = OUT / "candidatas/d2/records"; sai.mkdir(parents=True, exist_ok=True)
    im.save(sai / "ORN120_ornament.png")
    ys, xs = np.where(cob > 0.3)
    info = dict(texto=["razão", "INSTINTO"], razao_caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                reason_caixa_EN=[int(x0e), int(np.where(azul)[0].min()), int(x1e - 1), base - 1], espacamento_extra_px=round(float(trk), 2),
                px_reconstruidos_instinto=int(buraco.sum()), px_reconstruidos_razao=int(buraco2.sum()),
                px_alterados_vs_EN=int((np.array(im).astype(int) != a.astype(int)).any(-1).sum()),
                cores=len(np.unique(np.array(im).reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_120.json", "w"), indent=1, ensure_ascii=False)
    print(info)


if __name__ == "__main__":
    main()
