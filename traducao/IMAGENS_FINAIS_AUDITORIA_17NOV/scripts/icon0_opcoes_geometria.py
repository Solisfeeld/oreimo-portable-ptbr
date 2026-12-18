#!/usr/bin/env python3
"""ICON0 D1 — MAQUETES para decisão do Mike (18/11): "DADOS DE INSTALAÇÃO" com o espaçamento do EN e a altura/posição do JP
não cabe na fonte atual. Gera as opções lado a lado (nada é promovido; candidatas/d1/ICON0.PNG não muda).
Espaçamento do EN medido nos pixels: vão real 1–2 px entre letras (usado 1,5) e 7 px entre palavras.
JP medido: caracteres em y 64/65–75/76 (altura 12–13 px), linha de base y 76; traço y 78–79; pé do círculo de 続 em y ≤ 62.
  1 = Noto Sans JP 900, altura do JP (12 px), espaçamento EN, base do JP — 196 px: SAI da textura e a cedilha cai no traço;
  2 = Noto Sans JP 900, espaçamento EN, maior altura que cabe em 140 px — a cedilha termina em y 76 (letras menores que o JP);
  3 = Barlow Condensed ExtraBold (OFL, no projeto), espaçamento EN, maior altura que cabe — cedilha em y 76;
  4 = Saira estreita (wdth 50, peso 900), altura do JP (12 px), base do JP (y 76) — cabe na largura, a cedilha encosta no traço;
  5 = Saira estreita, altura do JP (12 px), linha de base subida para a cedilha terminar em y 76.
  build/venv/bin/python icon0_opcoes_geometria.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
SAI = OUT / "candidatas/_testes_ICON0"; F = OUT / "folhas"
TXT = "DADOS DE INSTALAÇÃO"; COR = np.array([0, 113, 48], float); K = 8
VAO, VAO_PAL = 1.5, 7.0
NOTO = (str(ROOT / "ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"), [900])
BARLOW = (str(ROOT / "ferramentas/fontes/barlowcondensed/BarlowCondensed-ExtraBold.ttf"), None)
SAIRA = (str(ROOT / "ferramentas/fontes/saira/Saira[wdth,wght].ttf"), [900, 50])


def fonte(fd, cap):
    p, v = fd; f = ImageFont.truetype(p, 400)
    if v: f.set_variation_by_axes(v)
    ch = -f.getbbox("H", anchor="ls")[1]; f = ImageFont.truetype(p, int(round(400 * cap * K / ch)))
    if v: f.set_variation_by_axes(v)
    return f


def texto(fd, cap):
    """máscara alta-res da frase (letras pela tinta real, vão VAO e VAO_PAL), linha de base em y = 4·cap·K -> (a, x0, x1, ytop, ybot, base)"""
    f = fonte(fd, cap); H = int(cap * K * 6); W = int(cap * K * 30); base = int(cap * K * 4)
    tela = np.zeros((H, W), np.float32); x = cap * K; prev = None
    for c in TXT:
        if c == " ":
            prev = "esp"; continue
        im = Image.new("L", (int(cap * K * 3), H), 0); ImageDraw.Draw(im).text((int(cap * K), base), c, font=f, anchor="ls", fill=255)
        a = np.array(im); xs = np.where(a.max(0) > 0)[0]
        if prev is not None:
            x += (VAO_PAL if prev == "esp" else VAO) * K
        x0 = int(round(x)); seg = a[:, xs.min():xs.max() + 1]
        tela[:, x0:x0 + seg.shape[1]] = np.maximum(tela[:, x0:x0 + seg.shape[1]], seg / 255)
        x += seg.shape[1]; prev = c
    ys = np.where(tela.max(1) > 0)[0]; xs = np.where(tela.max(0) > 0)[0]
    return tela, xs.min(), xs.max() + 1, ys.min(), ys.max() + 1, base


def compoe(fd, cap, base_y=None, fim_y=None, largura_tela=144):
    """posiciona: linha de base em base_y (px) OU tinta terminando em fim_y; centro no traço; -> cobertura (80 × largura_tela)"""
    t, x0, x1, y0, y1, base = texto(fd, cap)
    dy = int(round(base_y * K)) - base if base_y is not None else int((fim_y + 1) * K) - y1
    cx = largura_tela / 2
    dx = int(round((cx - (x1 - x0) / K / 2) * K)) - x0
    tela = np.zeros((80 * K, largura_tela * K), np.float32)
    ya, yb = max(0, y0 + dy), min(80 * K, y1 + dy); xa, xb = max(0, x0 + dx), min(largura_tela * K, x1 + dx)
    tela[ya:yb, xa:xb] = t[ya - dy:yb - dy, xa - dx:xb - dx]
    return tela.reshape(80, K, largura_tela, K).mean((1, 3)), dict(largura_px=round((x1 - x0) / K, 1), topo_y=round((y0 + dy) / K, 1),
                                                                     fim_y=round((y1 + dy) / K - 1, 1), base_y=round((base + dy) / K, 2))


def maior_que_cabe(fd, lim=140.0):
    lo, hi = 5.0, 14.0
    for _ in range(25):
        c = (lo + hi) / 2
        t, x0, x1, *_ = texto(fd, c)
        lo, hi = (c, hi) if (x1 - x0) / K <= lim else (lo, c)
    return lo


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    j = np.array(Image.open(ROOT / "build/extraido/disco1_jp/ICON0.PNG").convert("RGB")).astype(float)
    base_jp = 76.9                                                            # linha de base do JP (tinta até y 76)
    ops = {}
    c2 = maior_que_cabe(NOTO); c3 = maior_que_cabe(BARLOW)
    ops["1"] = ("Noto 900 · altura JP 12 px · espaçamento EN · base JP (NÃO cabe)", NOTO, 12.0, dict(base_y=base_jp), 220)
    ops["2"] = (f"Noto 900 · espaçamento EN · maior que cabe ({c2:.1f} px)", NOTO, c2, dict(fim_y=76), 144)
    ops["3"] = (f"Barlow Condensed ExtraBold · espaçamento EN · maior que cabe ({c3:.1f} px)", BARLOW, c3, dict(fim_y=76), 144)
    ops["4"] = ("Saira estreita 900 · altura JP 12 px · base JP (cedilha no traço)", SAIRA, 12.0, dict(base_y=base_jp), 144)
    ops["5"] = ("Saira estreita 900 · altura JP 12 px · base subida (cedilha até y 76)", SAIRA, 12.0, dict(fim_y=76), 144)
    med = {}
    for k, (nome, fd, cap, pos, W) in ops.items():
        cov, info = compoe(fd, cap, largura_tela=W, **pos)
        base = np.full((80, W, 3), 255.0); off = (W - 144) // 2; base[:, off:off + 144] = j
        base[63:78, off:off + 144] = 255.0
        out = base * (1 - cov[..., None]) + COR * cov[..., None]
        out[78:80, off:off + 144] = np.where(cov[78:80, off:off + 144, None] > 0.05, out[78:80, off:off + 144], j[78:80])   # traço do JP por baixo
        out = np.clip(np.round(out), 0, 255).astype(np.uint8)
        Image.fromarray(out).save(SAI / f"opcao{k}.png")
        xs = np.where((cov > 0.02).any(0))[0] - off
        med[k] = dict(nome=nome, versal_px=round(cap, 2), **info, tinta_x=[int(xs.min()), int(xs.max())],
                      cabe_na_textura=bool(xs.min() >= 0 and xs.max() <= 143), toca_o_traco=bool((cov[78:80] > 0.05).any()))
    json.dump(med, open(SAI / "medidas_opcoes.json", "w"), indent=1, ensure_ascii=False)
    # folha
    FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    s = 5; blocos = []
    def guia(img_arr, off, rot_):
        im = Image.fromarray(np.kron(img_arr, np.ones((s, s, 1), np.uint8)))
        d = ImageDraw.Draw(im); Wp = im.size[0]
        for y, cor in ((64, (220, 0, 160)), (77, (220, 0, 160)), (78, (255, 140, 0))):
            d.line([(0, y * s), (Wp, y * s)], fill=cor, width=1)
        d.line([((off + 72) * s, 55 * s), ((off + 72) * s, 80 * s)], fill=(0, 90, 255), width=1)
        d.rectangle([off * s, 0, (off + 144) * s - 1, 80 * s - 1], outline=(0, 0, 0), width=1)
        lab = Image.new("RGB", (max(Wp, 900), 20), (255, 255, 255)); ImageDraw.Draw(lab).text((3, 3), rot_, fill=(0, 0, 0), font=FT)
        canvas = Image.new("RGB", (max(Wp, 900), im.size[1] + 20), (255, 255, 255)); canvas.paste(lab, (0, 0)); canvas.paste(im, (0, 20))
        return np.array(canvas)
    refs = [("JP original", ROOT / "build/extraido/disco1_jp/ICON0.PNG"), ("EN original", ROOT / "build/extraido/disco1_en/ICON0.PNG"),
            ("PT atual", OUT / "candidatas/d1/ICON0.PNG")]
    for n, p in refs:
        blocos.append(guia(np.array(Image.open(p).convert("RGB")), 0, f"{n} — 5× · magenta = topo (y 64) e fim (y 76) do JP · laranja = traço (y 78) · azul = centro"))
    for k, (nome, fd, cap, pos, W) in ops.items():
        m = med[k]
        blocos.append(guia(np.array(Image.open(SAI / f"opcao{k}.png")), (W - 144) // 2,
                           f"OPÇÃO {k}: {nome} — largura {m['largura_px']} px · tinta y {m['topo_y']}–{m['fim_y']} · "
                           f"{'cabe' if m['cabe_na_textura'] else 'NÃO CABE'} · {'TOCA O TRAÇO' if m['toca_o_traco'] else 'livre do traço'}"))
    Wm = max(b.shape[1] for b in blocos)
    folha = np.vstack([np.pad(b, ((0, 10), (0, Wm - b.shape[1]), (0, 0)), constant_values=255) for b in blocos])
    Image.fromarray(folha).save(F / "D1_ICON0_opcoes_geometria.png")
    print(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
