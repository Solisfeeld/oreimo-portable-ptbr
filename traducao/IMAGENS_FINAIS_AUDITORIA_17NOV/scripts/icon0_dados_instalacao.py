#!/usr/bin/env python3
"""D1 ICON0.PNG (144×80, ícone do jogo no menu do PSP) — legenda 「インストールデータ」 → "DADOS DE INSTALAÇÃO" (pedido do Mike, 18/11:
nada de "INSTALL DATA" na versão final). Base = o ÍCONE JAPONÊS inteiro; muda só a legenda inferior.
  * a faixa da legenda JP (y 63–77, só texto verde; o pé do círculo de 続 em y 62 fica) volta ao branco do fundo;
  * fonte: Noto Sans JP (OFL; ferramentas/fontes/notosansjp) — a que mais reproduz o "INSTALL DATA" do EN entre as fontes
    livres testadas (Nimbus Sans, Liberation Sans, DejaVu Sans, Noto Sans JP 800/900; erro de cobertura 0,136); peso 900
    (o máximo): no tamanho menor que o PT exige, é o que mais se aproxima do traço do EN (800 ficava mais leve);
    cor = o verde-escuro do texto EN (0, 113, 48), com o antisserrilhado sobre o branco;
  * espaço entre letras proporcional ao do EN (0,064 × versal); versal = a maior em que o texto cabe com MARGEM px de cada
    lado e com o til do Ã e a cedilha do Ç dentro de y 63–76 (y 77 livre, como no JP; o traço em y 78–79 intocado);
  * centralizado no traço (x = 72); uma única rasterização (8×8 amostras por pixel).
  build/venv/bin/python icon0_dados_instalacao.py
"""
import json, shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
FONTE = ROOT / "ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"; PESO = 900
TXT = "DADOS DE INSTALAÇÃO"
COR = np.array([0, 113, 48], float)              # texto do EN
MARGEM = 3.0
Y_TOPO, Y_BASE = 63, 76                           # linhas permitidas para a tinta (inclusive)
TRACK_REL = 0.70 / 11.0                           # espaço entre letras do EN (ajuste: 0,70 px em versal 11)
K = 8


def fonte(cap):
    f = ImageFont.truetype(str(FONTE), 400); f.set_variation_by_axes([PESO])
    ch = -f.getbbox("H", anchor="ls")[1]
    f = ImageFont.truetype(str(FONTE), max(1, int(round(400 * cap * K / ch)))); f.set_variation_by_axes([PESO])
    return f


def tinta(cap):
    """texto em alta-res com a linha de base em y = 30·K -> (máscara, x0, x1, y0, y1) da tinta em px de alta-res"""
    f = fonte(cap); tr = TRACK_REL * cap
    im = Image.new("L", (240 * K, 60 * K), 0); d = ImageDraw.Draw(im); x = 20 * K; base = 30 * K
    for c in TXT:
        d.text((x, base), c, font=f, anchor="ls", fill=255); x += f.getlength(c) + tr * K
    a = np.array(im); ys = np.where(a.max(1) > 0)[0]; xs = np.where(a.max(0) > 0)[0]
    return a, xs.min(), xs.max() + 1, ys.min(), ys.max() + 1


def cabe(cap):
    a, x0, x1, y0, y1 = tinta(cap)
    return (x1 - x0) / K <= 144 - 2 * MARGEM and (y1 - y0) / K <= (Y_BASE - Y_TOPO + 1) - 0.25


def main():
    sai = OUT / "candidatas/d1"; hist = OUT / "candidatas/_HISTORICO_ICON0"; hist.mkdir(parents=True, exist_ok=True)
    ant = sai / "ICON0.PNG"
    if ant.exists() and not (hist / "ICON0_INSTALL_DATA.png").exists():
        shutil.copy2(ant, hist / "ICON0_INSTALL_DATA.png")                 # candidata anterior (ainda em inglês)
    jp_img = Image.open(ROOT / "build/extraido/disco1_jp/ICON0.PNG"); modo = jp_img.mode
    j = np.array(jp_img.convert("RGB")).astype(float)
    faixa = j[Y_TOPO:Y_BASE + 2]; nb = faixa.min(-1) < 245
    assert (faixa[nb][:, 1] >= faixa[nb][:, 0]).all(), "há arte não verde na faixa da legenda"
    lo, hi = 6.0, 11.0
    for _ in range(30):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if cabe(c) else (lo, c)
    def compoe(cap):
        """-> (cobertura 80×144, erro de centralização) com o melhor ajuste subpixel na horizontal"""
        a, x0, x1, y0, y1 = tinta(cap)
        w = (x1 - x0) / K
        # posição: tinta centrada em x = 72; tinta terminando na linha Y_BASE (inclusive), sem passar de Y_TOPO
        dx = int(round((72 - w / 2) * K)) - x0
        dy = int(np.floor((Y_BASE + 1) * K)) - y1

        def cobertura(dx):
            tela = np.zeros((80 * K, 144 * K), np.float32)
            tela[y0 + dy:y1 + dy, x0 + dx:x1 + dx] = a[y0:y1, x0:x1] / 255
            return tela.reshape(80, K, 144, K).mean((1, 3))
        melhor = None
        for ddx in range(-K, K + 1):
            cv = cobertura(dx + ddx); xs_ = np.where((cv > 0.02).any(0))[0]
            e_ = abs((xs_.min() + xs_.max() + 1) / 2 - 72)
            if xs_.min() >= MARGEM and 143 - xs_.max() >= MARGEM and (melhor is None or e_ + 0.01 * abs(ddx) < melhor[0]):
                melhor = (e_ + 0.01 * abs(ddx), e_, cv)
        return melhor[2], melhor[1]
    # a tinta visível só fica exatamente centrada (margens iguais) com largura par em pixels: se não der, a versal desce em
    # passos de 0,02 px até dar (no máximo 0,3 px)
    cap = lo
    cov, erro = compoe(cap)
    for _ in range(15):
        if erro < 0.01:
            break
        cap -= 0.02
        cov, erro = compoe(cap)
    out = j.copy()
    out[Y_TOPO:Y_BASE + 2] = 255.0                                           # tira a legenda JP
    out = out * (1 - cov[..., None]) + COR * cov[..., None]
    out = np.clip(np.round(out), 0, 255).astype(np.uint8)
    Image.fromarray(out, "RGB").convert(modo).save(sai / "ICON0.PNG")
    ys, xs = np.where(cov > 0.02)
    jj = j.astype(np.uint8)
    fora = (out != jj).any(-1); fora[Y_TOPO:Y_BASE + 2] = False
    info = dict(texto=TXT, fonte=f"Noto Sans JP peso {PESO}", versal_px=round(cap, 2), espaco_entre_letras_px=round(TRACK_REL * cap, 2),
                tinta_x=[int(xs.min()), int(xs.max())], tinta_y=[int(ys.min()), int(ys.max())],
                margem_esquerda_px=int(xs.min()), margem_direita_px=int(143 - xs.max()),
                centro_texto_x=round((xs.min() + xs.max() + 1) / 2, 2), centro_traco_x=72.0,
                linhas_livres_ate_o_traco=int(78 - (ys.max() + 1)), traco_y=[78, 79],
                traco_igual_JP=bool((out[78:80] == jj[78:80]).all()), px_alterados_fora_da_faixa_da_legenda=int(fora.sum()),
                tamanho=list(out.shape[:2][::-1]), modo=modo)
    json.dump(info, open(sai / "medidas_ICON0.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
