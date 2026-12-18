#!/usr/bin/env python3
"""Retomada 15/11 — correção 3: CG312A do DISCO 2, título da rota do Daisuke, refeito em PT-BR com a composição e o
acabamento de pincel da VERSÃO INGLESA como referência (pedido do Mike). Cópia isolada.

  build/venv/bin/python cg312a.py SAIDA.png [--cap 44] [--largura 0.86] [--semente 5]

JP: 「高坂大介のぼっこぼこ人生相談室」 — nome + ぼっこぼこ (surrar até ficar roxo) em gótica pesada pequena; 人生相談室 em pincel
sumi grande. EN: "Kousaka / Daisuke's" pequeno em duas linhas (x 43–130, y 50–89), "BASHING" pesado e irregular ao lado
(x 137–319), e "LIFE CONSULTATION / HOUSE" em maiúsculas de pincel estreitas e ásperas, em duas linhas a partir de
x 35 (y 92–151 e 150–211).
PT-BR (redação do Mike, 15/11): nome pequeno em cima · "CONSELHOS DE VIDA" · "NA BASE DA PORRADA".
  人生相談 = conselhos de vida (termo do GLOSSARIO); ぼっこぼこ = surrar até deixar roxo → "na base da porrada", com o
  mesmo exagero cômico; 高坂大介 = o pai, Daisuke (não Kyousuke). O 室 ("sala") não aparece na frase — o inglês também
  o trocou por "house"; registrado como diferença aceita. A versão anterior ("NA PORRADA / SALA DE CONSELHOS / DE
  VIDA") está em _intermediarias/.
  Ordem do nome: o JP, o EN e o resto do jogo (GLOSSARIO; 40 ocorrências no Disco 2) usam sobrenome primeiro,
  "Kousaka Daisuke" → candidata; "Daisuke Kousaka", como o Mike escreveu no pedido, é gerada com --nome e fica como
  alternativa pronta.
Fontes (OFL, em fontes_experimentais/pincel_dl2/): Protest Revolution nas linhas grandes — a mais próxima do
letreiro inglês entre 15 comparadas (maiúsculas de pincel estreitas, traço seco); Protest Strike na palavra pesada;
Noto Sans JP Black no nome. Como o letreiro inglês é mais estreito e mais pesado que a fonte, as linhas grandes usam
--largura (0,72) da largura natural e o traço é engrossado (--peso 1,3 px); falhas de pincel seco dentro do traço (seco()); cada letra recebe um pequeno desvio de altura e de rotação (semente fixa) e a borda
ganha aspereza, para não ficar uma linha reta de tipografia limpa.
Papel: reconstrução já feita em ../scripts/refazer_cg312a.py (baixa frequência do inpaint + textura fina de faixas
limpas da própria imagem); fora da máscara do texto JP, pixels JP.
"""
import argparse
import glob
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
import refazer_cg312a as base  # noqa: E402  (papel, mascara_texto, aspero, engrossa)

D = E / "fontes_experimentais/pincel_dl2"
F_PINCEL, F_PESADA = D / "ProtestRevolution-Regular.ttf", D / "ProtestStrike-Regular.ttf"
F_NOME = (Path("/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"), "Black")
K = 4


def corpo_para_cap(fonte, cap):
    c = 40.0
    for _ in range(8):
        f = ImageFont.truetype(str(fonte), int(c * K))
        c *= cap / (-f.getbbox("H", anchor="ls")[1] / K)
    return ImageFont.truetype(str(fonte), int(c * K))


def letreiro(W, H, texto, f, x0, base, largura, rng, desvio=1.2, giro=2.0, espaco=0.0):
    """máscara (float, a 4×) de uma linha: cada letra desenhada à parte, com a largura `largura`, um desvio vertical
    (±desvio px) e uma rotação (±giro graus) próprios — irregular como letra pintada"""
    m = np.zeros((H * K, W * K), np.float32)
    x = x0 * K
    for ch in texto:
        av = f.getlength(ch)
        if ch != " ":
            g = Image.new("L", (int(av) + 60 * K, 90 * K), 0)
            ImageDraw.Draw(g).text((30 * K, 70 * K), ch, font=f, anchor="ls", fill=255)
            g = g.rotate(rng.uniform(-giro, giro), resample=Image.BICUBIC, center=(30 * K + av / 2, 50 * K))
            if largura != 1.0:
                g = g.resize((max(1, int(round(g.width * largura))), g.height), Image.LANCZOS)
            dy = rng.uniform(-desvio, desvio) * K
            px, py = int(round(x - 30 * K * largura)), int(round(base * K - 70 * K + dy))
            a = np.array(g).astype(np.float32) / 255
            y0, x0_ = max(0, py), max(0, px)
            sub = a[y0 - py:y0 - py + m.shape[0] - y0, x0_ - px:x0_ - px + m.shape[1] - x0_]
            m[y0:y0 + sub.shape[0], x0_:x0_ + sub.shape[1]] = np.maximum(m[y0:y0 + sub.shape[0], x0_:x0_ + sub.shape[1]], sub)
        x += (av + espaco * K) * largura
    return m, x / K


def engrossa2(m, ph, pv):
    """dilatação elíptica com raios horizontal ph e vertical pv (px a 1×): reforça mais os traços horizontais, que na
    fonte comprimida ficavam mais finos que os do letreiro inglês"""
    rx, ry = max(0, int(round(ph * K))), max(0, int(round(pv * K)))
    if rx == 0 and ry == 0:
        return m
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rx + 1, 2 * ry + 1)))


def seco(m, rng, forca=0.45):
    """pincel seco: tinta rala em manchas suaves e irregulares DENTRO do traço (sem riscos regulares — a 1ª tentativa,
    com riscos cruzados, virava uma grade), como as áreas acinzentadas do letreiro inglês. m = máscara 0–1 a 4×."""
    h, w = m.shape
    n = lambda a: (a - a.mean()) / (a.std() + 1e-6)
    manchas = n(cv2.GaussianBlur(rng.standard_normal((h, w)).astype(np.float32), (0, 0), 5.0 * K))
    grao = n(cv2.GaussianBlur(rng.standard_normal((h, w)).astype(np.float32), (0, 0), 0.8 * K))
    falha = np.clip((manchas + 0.55 * grao - 1.25) / 0.9, 0, 1)
    dentro = cv2.erode(m, np.ones((3, 3), np.uint8))
    return m * (1 - forca * falha * dentro)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida")
    ap.add_argument("--cap", type=float, default=48); ap.add_argument("--largura", type=float, default=0.74)
    ap.add_argument("--semente", type=int, default=5); ap.add_argument("--aspereza", type=float, default=0.7)
    ap.add_argument("--seco", type=float, default=0.18, help="força das falhas de pincel seco (0 = sem)")
    ap.add_argument("--nome", default="Kousaka Daisuke"); ap.add_argument("--linha1", default="CONSELHOS DE VIDA")
    ap.add_argument("--linha2", default="NA BASE DA PORRADA")
    ap.add_argument("--peso", type=float, default=2.0, help="engrossa o traço das linhas grandes, na horizontal (px)")
    ap.add_argument("--peso-v", type=float, default=2.6, help="engrossa o traço das linhas grandes, na vertical (px)")
    ap.add_argument("--nome-fonte", action="store_true", help="nome desenhado com a fonte (alternativa; padrão: pixels do EN)")
    a = ap.parse_args()
    jp = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__CG312A.gim.png"))[0]).convert("RGBA"))
    H, W = jp.shape[:2]
    rgb = base.papel(jp, base.mascara_texto(jp))
    rng = np.random.default_rng(a.semente)
    # v3 (redação do Mike, 15/11): nome pequeno em cima; "CONSELHOS DE VIDA" e "NA BASE DA PORRADA" como as duas
    # linhas grandes de pincel (no EN: nome pequeno + palavra pesada em cima, e duas linhas grandes embaixo)
    # v4 (pedido do Mike, 15/11): o nome usa o LETREIRO DO PRÓPRIO INGLÊS — os pixels de "Kousaka" (x 43–123,
    # y 52–65) e de "Daisuke" (x 43–116, y 71–84; sem o "'s"), na mesma posição e nas mesmas duas linhas. A tinta é
    # tirada do EN como cobertura (1 − luminância/papel do EN, com o papel do EN estimado por inpaint) e aplicada em
    # preto sobre o papel reconstruído — nada é redesenhado. --nome-fonte usa a fonte (alternativa).
    nome = np.zeros((H * K, W * K), np.float32)
    fim_nome = 123
    cob_nome = None
    if a.nome_fonte:
        fn = ImageFont.truetype(str(F_NOME[0]), int(19 * K)); fn.set_variation_by_name(F_NOME[1])
        im_n = Image.new("L", (W * K, H * K), 0); dn = ImageDraw.Draw(im_n)
        dn.text((37 * K, 80 * K), a.nome, font=fn, anchor="ls", fill=255)
        fim_nome = dn.textbbox((37 * K, 80 * K), a.nome, font=fn, anchor="ls")[2] / K
        nome = np.array(im_n).astype(np.float32) / 255
    else:
        en = np.array(Image.open(glob.glob(str(E / "_trabalho/png/d2/en/*__CG312A.gim.png"))[0]).convert("RGB")).astype(np.float32)
        lum = en.mean(-1)
        caixas = ((43, 50, 124, 68), (43, 69, 117, 87))               # x0, y0, x1, y1 (exclusivo)
        tinta_en = np.zeros(lum.shape, bool)
        for x0, y0, x1, y1 in caixas:
            tinta_en[y0:y1, x0:x1] = lum[y0:y1, x0:x1] < 200
        msk = cv2.dilate(tinta_en.astype(np.uint8), np.ones((5, 5), np.uint8))
        papel_en = cv2.inpaint(np.clip(lum, 0, 255).astype(np.uint8), msk, 5, cv2.INPAINT_TELEA).astype(np.float32)
        cob_nome = np.clip(1 - lum / np.maximum(papel_en, 1), 0, 1)
        cob_nome[cob_nome < 0.08] = 0
        dentro = np.zeros(lum.shape, bool)
        for x0, y0, x1, y1 in caixas:
            dentro[y0:y1, x0:x1] = True
        cob_nome[~dentro] = 0
    pes, fim_pes = np.zeros_like(nome), 0
    fg = corpo_para_cap(F_PINCEL, a.cap)
    # largura: a pedida, reduzida só o necessário para a linha mais longa terminar em x ≤ 464 (margem do papel)
    larg = a.largura
    while True:
        fins = [letreiro(W, H, t, fg, 35, 140, larg, np.random.default_rng(a.semente))[1] for t in (a.linha1, a.linha2)]
        if max(fins) <= 464 - a.peso - 1 or larg < 0.6:
            break
        larg -= 0.01
    g1, fim1 = letreiro(W, H, a.linha1, fg, 35, 141, larg, rng)
    g2, fim2 = letreiro(W, H, a.linha2, fg, 35, 141 + a.cap + 12, larg, rng)
    gra = seco(base.aspero(engrossa2(np.maximum(g1, g2), a.peso, a.peso_v), a.aspereza, semente=a.semente + 2), rng, a.seco)
    print(f"   largura das letras usada: {larg:.2f}")
    cob = cv2.resize(np.maximum(np.maximum(nome, pes), gra), (W, H), interpolation=cv2.INTER_AREA)
    if cob_nome is not None:
        cob = np.maximum(cob, cob_nome)
    out = rgb * (1 - cob[..., None])
    o = np.dstack([out.round().clip(0, 255), jp[..., 3]]).astype(np.uint8)
    o[:, 480:] = jp[:, 480:]
    pal = np.unique(jp.reshape(-1, 4), axis=0).astype(float)
    un, inv = np.unique(o.reshape(-1, 4).astype(float), axis=0, return_inverse=True)
    o = pal[((un[:, None] - pal[None]) ** 2).sum(2).argmin(1)][inv.ravel()].reshape(o.shape).astype(np.uint8)
    Image.fromarray(o, "RGBA").save(a.saida)
    ys, xs = np.where(cob[:, :480] > 0.5)
    print(Path(a.saida).name, f"| nome até x {fim_nome:.0f} | linha 1 até x {fim1:.0f} | linha 2 até x {fim2:.0f} | tinta x {xs.min()}–{xs.max()} y {ys.min()}–{ys.max()} | cores {len(np.unique(o.reshape(-1, 4), axis=0))}")


if __name__ == "__main__":
    main()
