#!/usr/bin/env python3
"""D2 Record 126 「オタクっ娘あつまれ〜」 (nome da comunidade de SNS da Saori) — EN "Otaku Girls Unite".
RODADA 17/11-E (decisão final do Mike): "Garotas otaku, unidas!" em UMA linha (substitui "unam-se!" da 17/11-B) (sem quebra), mesmo corpo, cor, fonte e inclinação
do EN; para caber, só composição e espaçamento: começa no início do campo branco (x 16, 2 px depois da barra verde, sobre a MESMA linha inclinada do
EN) e o espaçamento entre letras fica 0,35 px mais justo (corpo 11 = o do EN). (A rodada A tinha 2 linhas — substituída.)
Pedido original: mesma fonte, corpo, cor e inclinação do EN (JP como apoio).

Medido no EN: Arial (→ Liberation Sans Regular, clone métrico), corpo 11 px ("Otaku Girls Unite" = 84,9 px ao longo da
linha; Liberation 11 px = 83,7), cinza (pixel mais escuro 113, mediana 168 — calibrado abaixo), inclinação 14,9° (desce para
a direita; o JP tem 14,2°), início do texto em x 24, linha central em y 36,0 nesse ponto.
O PT tem 25 caracteres (o EN 17): no mesmo corpo não cabe numa linha (passaria da borda da textura) → 2 linhas no mesmo
campo branco, "Garotas Otaku," / "Juntem-se!", alinhadas à esquerda no início do EN e centradas, juntas, na linha do EN.
Base = textura JP (EN e JP só diferem no texto); o texto JP sai (componentes pequenas escuras no campo branco → branco do
campo por inpaint), as bordas do campo e o cursor não são tocados.
  build/venv/bin/python records_126.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
JP = ROOT / "build/imagens/disco2/jp/image_ornament__ORN126.gim.png"
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN126.gim.png"
FONTE = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
K = 8
ANG, X0, YC, CORPO, ENTRE = 14.9, 24.0, 36.0, 11, 12.0
DESCE = 2.0          # bloco de 2 linhas: centro 2 px abaixo da linha do EN (centrado entre as bordas do campo)
LINHAS = ["Garotas Otaku,", "Juntem-se!"]          # rodada A (substituída)
FRASE, X_INICIO, ESPAC = "Garotas otaku, unidas!", 17.0, 0.0      # 17/11-E (Mike): frase final; espaçamento natural (sem apertar)


def texto_jp(a):
    dark = (a[..., :3].astype(int).max(-1) < 225) & (a[..., 3] > 200)
    yy, xx = np.mgrid[0:128, 0:128]
    zona = (yy > 18 + 0.25 * xx) & (yy < 52 + 0.25 * xx) & (xx > 18)
    n, lab, st, _ = cv2.connectedComponentsWithStats((dark & zona).astype(np.uint8), 8)
    return np.isin(lab, [i for i in range(1, n) if st[i][2] < 20 and st[i][3] < 20 and st[i][4] >= 3])


def render(linhas, cor, desce=0.0):
    """cobertura do texto girado (supersample 8×)"""
    f = ImageFont.truetype(FONTE, CORPO * K)
    im = Image.new("L", (128 * K, 128 * K), 0); d = ImageDraw.Draw(im)
    n = len(linhas)
    for i, t in enumerate(linhas):
        yc = YC + desce + (i - (n - 1) / 2) * ENTRE
        d.text((X0 * K, yc * K), t, font=f, anchor="lm", fill=255)
    im = im.rotate(-ANG, resample=Image.BICUBIC, center=(X0 * K, (YC + desce) * K))
    return np.array(im.resize((128, 128), Image.BOX)).astype(float) / 255


def render_linha(t, x0, espac):
    """uma linha sobre a linha central inclinada do EN (passa por (24; 36,0) com 14,9°), começando em x0"""
    f = ImageFont.truetype(FONTE, CORPO * K)
    yc = YC + np.tan(np.radians(ANG)) * (x0 - X0)
    PAD = 64                                   # tela com folga: o fim da linha passa de x 128 ANTES do giro
    im = Image.new("L", ((128 + 2 * PAD) * K, (128 + 2 * PAD) * K), 0); d = ImageDraw.Draw(im)
    x = (x0 + PAD) * K
    for ch in t:
        d.text((x, (yc + PAD) * K), ch, font=f, anchor="lm", fill=255); x += f.getlength(ch) + espac * K
    im = im.rotate(-ANG, resample=Image.BICUBIC, center=((x0 + PAD) * K, (yc + PAD) * K))
    im = im.crop((PAD * K, PAD * K, (PAD + 128) * K, (PAD + 128) * K))
    return np.array(im.resize((128, 128), Image.BOX)).astype(float) / 255, (x - espac * K) / K - x0 - PAD


def main():
    j = np.array(Image.open(JP).convert("RGBA")); e = np.array(Image.open(EN).convert("RGBA"))
    # calibra a cor: o EN re-renderizado com a mesma régua deve ter a mesma mediana/mínimo dos pixels de texto
    cob_en = render(["Otaku Girls Unite"], None)
    me = texto_jp(e)
    alvo_med = np.median(e[me][:, :3].astype(float))
    melhor = None
    for c in range(40, 160, 2):
        v = 255 * (1 - cob_en) + c * cob_en
        sel = v < 225
        err = abs(np.median(v[sel]) - alvo_med) + 0.5 * abs(v.min() - e[me][:, :3].min())
        if melhor is None or err < melhor[0]:
            melhor = (err, c)
    cor = melhor[1]
    mj = texto_jp(j)
    buraco = cv2.dilate(mj.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    limpo = cv2.inpaint(np.ascontiguousarray(j[..., :3][..., ::-1]), buraco.astype(np.uint8), 2, cv2.INPAINT_TELEA)[..., ::-1]
    out = j.copy(); out[buraco, :3] = limpo[buraco]
    cob, larg = render_linha(FRASE, X_INICIO, ESPAC)
    f3 = out[..., :3].astype(float) * (1 - cob[..., None]) + cor * cob[..., None]
    out[..., :3] = np.clip(np.round(f3), 0, 255).astype(np.uint8)
    mudou = (out.astype(int) != j.astype(int)).any(-1)
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(float)
    idx = ((out[mudou].astype(float)[:, None] - pal[None]) ** 2).sum(2).argmin(1)
    out[mudou] = pal[idx].astype(np.uint8)
    sai = OUT / "candidatas/d2/records"; sai.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, "RGBA").save(sai / "ORN126_ornament.png")
    ys, xs = np.where(cob > 0.3)
    info = dict(texto=FRASE, largura_ao_longo_da_linha=round(larg, 1), espacamento_extra_px=ESPAC, inicio_x=X_INICIO, fonte="Liberation Sans Regular", corpo_px=CORPO, inclinacao_graus=ANG, cor_cinza=cor,
                caixa_texto=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], px_texto_jp_removidos=int(buraco.sum()),
                px_alterados_vs_JP=int(mudou.sum()), cores=len(np.unique(out.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_126.json", "w"), indent=1, ensure_ascii=False)
    print(info)


if __name__ == "__main__":
    main()
