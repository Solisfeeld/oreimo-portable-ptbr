#!/usr/bin/env python3
"""Etapa gráfica (lote 8): CG226B do Disco 2 — 「大好き」 ×2 escritos à mão sobre a foto (estilo purikura) → "Te amo!".
Cópia isolada.

  build/venv/bin/python refazer_cg226b.py SAIDA.png [--fonte caveatbrush|kaushan] [--texto "Te amo!"]

v2 (15/11): composição da 1ª versão PT ("Te amo!" inteiro numa linha, inclinado como cada inscrição JP), que o Mike
tomou como referência de qualidade; os defeitos dela (manchas do inpaint na camisa/pescoço/cabelo, resto vermelho no
canto) são reparados trocando o inpaint da ilustração pelos pixels da CG226A (a mesma ilustração sem os rabiscos).
A versão em duas linhas ("Te / amo") foi rejeitada pelo Mike e não é mais gerada.

Medido no JP: rosa-lilás (242,123,228) com contorno creme de 2 px (≈239,212,207) e linha rosa de 1 px (234,128,153),
traço de ~5 px, em diagonal descendo da esquerda (x 18–181, y 136–257) sobre a camisa/pescoço do Kyousuke;
vermelho (254,21,30) com contorno creme suave de 2–3 px, quase horizontal (x 310–471, y 21–91) sobre o fundo rosa e o
cabelo da Kuroneko. Os coraçõezinhos e brilhos não são texto e ficam (cor diferente; não entram na máscara).
Tradução: 大好き em rabisco de purikura de casal = "Te amo!" (o Disco 2 usa "Eu te amo (muito)" para 大好き romântico);
provisória.
Remoção: máscara = letra + contorno (dilatação de 4 px rosa / 3,5 px vermelho), inpaint Navier–Stokes; o texto PT cobre
a maior parte da área (mesma posição e inclinação); fora da máscara, pixels JP.
"""
import argparse
import glob
import math
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
FONTES = {"caveatbrush": E / "fontes_experimentais/pincel_dl/CaveatBrush-Regular.ttf",
          "kaushan": Path("/home/mike/Documentos/Oreimo/ferramentas/fontes/kaushanscript/KaushanScript-Regular.ttf")}
K = 4


def disco(r):
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def letreiro(W, H, texto, fonte, alt_x, centro, angulo, peso, entrelinha=1.9, avanco=0.0):
    """máscara 4× do texto ('|' separa linhas) com altura de x (px) dada, centrado em `centro`, girado `angulo` graus
    (anti-horário); `avanco` desloca cada linha seguinte para a direita (px), como a escrita em diagonal do JP"""
    corpo = 40
    for _ in range(12):
        f = ImageFont.truetype(str(fonte), int(corpo * K))
        bb = f.getbbox("x", anchor="ls")
        ax = -bb[1] / K
        corpo *= alt_x / ax
    f = ImageFont.truetype(str(fonte), int(corpo * K))
    m = Image.new("L", (W * K, H * K), 0)
    d = ImageDraw.Draw(m)
    linhas = texto.split("|")
    cx, cy = centro[0] * K, centro[1] * K
    passo = alt_x * entrelinha * K
    y0 = cy - passo * (len(linhas) - 1) / 2
    x0 = cx - avanco * K * (len(linhas) - 1) / 2
    for i, t in enumerate(linhas):
        bb = d.textbbox((0, 0), t, font=f, anchor="ls")
        d.text((x0 + i * avanco * K - (bb[0] + bb[2]) / 2, y0 + i * passo + alt_x * K / 2), t, font=f, anchor="ls", fill=255)
    m = m.rotate(angulo, resample=Image.BICUBIC, center=(cx, cy))
    a = np.array(m).astype(np.float32) / 255
    if peso:
        a = cv2.dilate(a, disco(int(round(peso * K))))
    return a


def anel(m, px):
    b = (m > 0.5).astype(np.uint8)
    dout = cv2.distanceTransform(1 - b, cv2.DIST_L2, 5) / K
    return np.clip(px - dout + 0.5, 0, 1) * (1 - m) + m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--fonte", default="caveatbrush", choices=list(FONTES))
    ap.add_argument("--texto", default="Te amo!")
    ap.add_argument("--sem-texto", action="store_true", help="grava só a base limpa (CG226B sem as inscrições; arte da CG226A)")
    ap.add_argument("--alt-rosa", type=float, default=26, help="altura de x da inscrição rosa (px)")
    ap.add_argument("--alt-verm", type=float, default=24, help="altura de x da inscrição vermelha (px)")
    a = ap.parse_args()
    jp = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG226B.gim.png"))[0]).convert("RGBA"))
    H, W = jp.shape[:2]
    r, g, b = (jp[..., i].astype(int) for i in range(3))
    rosa = (r > 200) & (g < 150) & (b > 180) & (np.abs(r - b) < 60)
    verm = (r > 200) & (g < 70) & (b < 90)
    # só os componentes grandes (letras); coraçõezinhos/brilhos ficam
    def grandes(m, minimo):
        n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
        return np.isin(lab, [i for i in range(1, n) if st[i, 4] >= minimo])
    rosa, verm = grandes(rosa, 400), grandes(verm, 30)
    # 2ª passada do vermelho: pontas e bordas suavizadas dos traços (vermelho menos saturado) na vizinhança das letras
    yv_, xv_ = np.where(verm)
    viz = np.zeros(verm.shape, bool)
    viz[max(0, yv_.min() - 10):yv_.max() + 11, max(0, xv_.min() - 10):xv_.max() + 11] = True
    verm_largo = (r > 170) & (g < 120) & (b < 130) & (r - g > 80) & viz
    verm_m = verm | verm_largo
    mask = (cv2.dilate(rosa.astype(np.uint8), disco(4)) | cv2.dilate(verm_m.astype(np.uint8), disco(4))) > 0
    # v3: a arte por baixo das letras vem da CG226A (a MESMA ilustração sem os rabiscos, image_event/CG226A.gim do
    # próprio disco) — nenhum pixel de ilustração é inventado. CG226B = CG226A + camada de rabiscos (coração, brilhos,
    # letras): fora da máscara ficam os pixels da CG226B; dentro, CG226A + a camada (B − A) continuada por inpaint
    # (só a camada de brilho/coração, que é suave, é interpolada; a ilustração não).
    sys.path.insert(0, str(E / "scripts"))
    from textura_jp import textura
    A = np.array(textura(2, "image_event/CG226A.gim").convert("RGB")).astype(np.float32)
    Bf = jp[..., :3].astype(np.float32)
    camada = Bf - A                                          # −255…255
    cam8 = np.clip(camada / 2 + 128, 0, 255).astype(np.uint8)
    cam_i = (cv2.inpaint(cam8, mask.astype(np.uint8), 5, cv2.INPAINT_TELEA).astype(np.float32) - 128) * 2
    rgb = Bf.copy()
    rgb[mask] = np.clip(A[mask] + cam_i[mask], 0, 255)
    # texto PT: rosa em diagonal (≈ −33°, de (25,150) a (175,250)); vermelho quase horizontal (≈ −8°)
    ys, xs = np.where(rosa)
    ang_r = -math.degrees(math.atan2(*np.polyfit(xs, ys, 1)[::-1][1:2].tolist() + [1])) if False else None
    k_r = np.polyfit(xs, ys, 1)[0]
    k_v = np.polyfit(*np.where(verm)[::-1], 1)[0]
    ang_rosa, ang_verm = -math.degrees(math.atan(k_r)), -math.degrees(math.atan(k_v))
    cen_rosa = ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2)
    yv, xv = np.where(verm)
    cen_verm = ((xv.min() + xv.max()) / 2, (yv.min() + yv.max()) / 2)
    fonte = FONTES[a.fonte]
    out = rgb.copy()
    rel = []
    if a.sem_texto:
        o = np.dstack([out.round().clip(0, 255), jp[..., 3]]).astype(np.uint8)
        Image.fromarray(o, "RGBA").save(a.saida)
        np.save(str(a.saida) + ".mascara.npy", mask)
        print(Path(a.saida).name, f"| base limpa; máscara {int(mask.sum())} px")
        return
    for nome, cen, ang, cor, alt_x, contornos in (
            ("rosa", cen_rosa, ang_rosa, (242, 123, 228), a.alt_rosa, [(3.0, (234, 128, 153)), (2.0, (240, 214, 206))]),
            ("vermelho", cen_verm, ang_verm, (254, 21, 30), a.alt_verm, [(2.5, (245, 232, 214))])):
        # v2 (pedido do Mike, 15/11): a inscrição INTEIRA numa linha só, nas duas cores, com o centro e a inclinação
        # medidos na inscrição japonesa correspondente — a composição da 1ª versão PT (referência de qualidade dele)
        m = letreiro(W, H, a.texto, fonte, alt_x, cen, ang, 0.6)
        for px, c in contornos:                       # do mais externo ao mais interno
            cam = cv2.resize(anel(m, px), (W, H), interpolation=cv2.INTER_AREA)
            out = out * (1 - cam[..., None]) + np.array(c, np.float32) * cam[..., None]
        let = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA)
        out = out * (1 - let[..., None]) + np.array(cor, np.float32) * let[..., None]
        bb = np.where(let > 0.5)
        rel.append(f"{nome}: ângulo {ang:.1f}°, centro ({cen[0]:.0f},{cen[1]:.0f}), letras x {bb[1].min()}–{bb[1].max()} y {bb[0].min()}–{bb[0].max()}")
    o = np.dstack([out.round().clip(0, 255), jp[..., 3]]).astype(np.uint8)
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    flat = o.reshape(-1, 4).astype(float)
    un, inv = np.unique(flat, axis=0, return_inverse=True)
    idx = ((un[:, None] - pal[None]) ** 2).sum(2).argmin(1)
    o = pal[idx][inv.ravel()].reshape(o.shape).astype(np.uint8)
    Image.fromarray(o, "RGBA").save(a.saida)
    print(Path(a.saida).name, f"| máscara {int(mask.sum())} px |", " | ".join(rel))


if __name__ == "__main__":
    main()
