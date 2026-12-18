#!/usr/bin/env python3
"""PIC1.PNG (fundo do menu do PSP, 480×272, D1 e D2) — créditos PT-BR no estilo dos créditos do EN (pedido do Mike, 18/11):
  * só duas linhas, sem link/versão/data:  "Tradução brasileira de fã" / "por Solisfeeld" (grafia do grupo: Solisfeeld, f minúsculo — Mike, 18/11);
  * base = PIC1 do JP (o EN só difere do JP no canto superior esquerdo, onde pôs o texto dele) → personagens, logo, selos e
    fundo ficam com os pixels do JP; só o bloco de texto muda;
  * fonte: o EN usa uma grotesca quadrada inclinada (tipo Eurostile: "o", "a", "n" de cantos retos). A mais próxima no projeto
    é a Saira (OFL, ferramentas/fontes/saira); o itálico é a inclinação medida no EN (cisalhamento 0,18 em torno da linha de
    base). Ajuste por mínimos quadrados contra a cobertura do texto EN (cobertura EN = projeção de JP−EN em JP−cor):
      versais com 10 px (o "E" do EN ocupa as linhas 3–12 no D1), peso 440 / largura 100 → tinta total das duas linhas
      EN = 0,995–0,999 da do EN (mesmo peso visual: nem mais fino nem mais leve); espaçamento único das duas linhas = o que dá a
      soma das larguras das linhas EN;
  * posição: tinta começando em x 5 (margem do EN); linhas de base = as do EN de cada disco (borda inferior do corpo das letras EN
    + fração de subpixel do antisserrilhado da linha seguinte — o D2 do EN está 1 px mais alto que o D1);
  * cor = a cor sólida do texto EN de cada disco (D1 verde 142,197,85; D2 laranja 231,147,63);
  * rasterização 8×8 amostras por pixel; composição sobre o fundo opaco: saída = JP·(1−c) + cor·c.
O PIC1 anterior (4 linhas com link, Liberation Sans Italic — gerado por creditos.py) fica em candidatas/_HISTORICO_PIC1/.
  build/venv/bin/python pic1_creditos.py
"""
import json, shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
HIST = OUT / "candidatas/_HISTORICO_PIC1"
SAIRA = ROOT / "ferramentas/fontes/saira/Saira[wdth,wght].ttf"
PESO, LARGURA, INCLINACAO, CORPO, TRACK = 440, 100, 0.18, 14.5, -0.49
X_TINTA = 5
K = 8
LINHAS_PT = ["Tradução brasileira de fã", "por Solisfeeld"]          # Solisfeeld = nome próprio do grupo (f minúsculo)
LINHAS_EN = [("English Fan Translation", "by Rinjinbu Translations")]
COR = {"1": (142, 197, 85), "2": (231, 147, 63)}
H, W = 60, 240                                     # área de trabalho (canto superior esquerdo)


def fonte():
    f = ImageFont.truetype(str(SAIRA), int(round(CORPO * K)))
    f.set_variation_by_axes([PESO, LARGURA])        # ordem dos eixos da Saira: [wght, wdth]
    return f


def linha(txt, base, f):
    """cobertura (H×W, 0–1) de uma linha: tinta começando em X_TINTA, linha de base em `base` (px), inclinada"""
    im = Image.new("L", (W * K, H * K), 0); d = ImageDraw.Draw(im); x = 20 * K
    for ch in txt:
        d.text((x, base * K), ch, font=f, anchor="ls", fill=255); x += f.getlength(ch) + TRACK * K
    im = im.transform(im.size, Image.AFFINE, (1, INCLINACAO, -INCLINACAO * base * K, 0, 1, 0), resample=Image.BILINEAR)
    a = np.array(im); cols = np.where(a.max(0) > 0)[0]; s = int(round(X_TINTA * K)) - cols.min()
    out = np.zeros_like(a)
    out[:, s:] = a[:, :a.shape[1] - s] if s >= 0 else 0
    if s < 0:
        out[:, :a.shape[1] + s] = a[:, -s:]
    return out.reshape(H, K, W, K).mean((1, 3)) / 255


def cobertura_en(d):
    j = np.array(Image.open(ROOT / f"build/extraido/disco{d}_jp/PIC1.PNG").convert("RGB")).astype(float)
    e = np.array(Image.open(ROOT / f"build/extraido/disco{d}_en/PIC1.PNG").convert("RGB")).astype(float)
    den = j - np.array(COR[d], float)
    c = ((j - e) * den).sum(-1) / np.maximum((den * den).sum(-1), 1e-6)
    return np.clip(c, 0, 1)


def bases_en(d, f):
    """linha de base de cada linha EN (passo 0,25 px), medida no perfil vertical da tinta do EN"""
    c = cobertura_en(d)[:H, :W]; out = []
    lin = np.where(c[:, :180].max(1) > 0.3)[0]
    grupos = np.split(lin, np.where(np.diff(lin) > 1)[0] + 1)          # faixas de linhas com tinta (3 linhas no EN)
    perfil = c[:, :180].sum(1)                                          # tinta por linha de pixels
    for txt, g in zip(LINHAS_EN[0], grupos):
        y0, y1 = int(g.min()), int(g.max())
        # linha de base = borda inferior do corpo das letras: última linha "cheia" (≥ metade da mais cheia da faixa; os
        # descendentes g/y/j dão linhas fracas) + a fração de subpixel dada pela linha seguinte (antisserrilhado), em ¼ px
        forte = 0.5 * perfil[y0:y1 + 1].max()
        r = max(y for y in range(y0, y1 + 1) if perfil[y] >= forte)
        base = r + 1 + round(min(perfil[r + 1] / perfil[r], 0.75) * 4) / 4
        out.append(dict(texto=txt, tinta_y=[y0, y1], ultima_linha_cheia=r, base=float(base)))
    return out, c


def main():
    HIST.mkdir(parents=True, exist_ok=True); f = fonte(); info = {}
    for d in ("1", "2"):
        dest = OUT / f"candidatas/d{d}/PIC1.PNG"
        if dest.exists() and not (HIST / f"PIC1_d{d}_4linhas_link_liberation.png").exists():
            shutil.copy2(dest, HIST / f"PIC1_d{d}_4linhas_link_liberation.png")
        bases, c_en = bases_en(d, f)
        jp_im = Image.open(ROOT / f"build/extraido/disco{d}_jp/PIC1.PNG")
        j = np.array(jp_im.convert("RGB")).astype(float)
        cov = np.zeros(j.shape[:2]); por_linha = []
        for txt, b in zip(LINHAS_PT, bases):
            cl = linha(txt, b["base"], f); por_linha.append(cl)
            cov[:H, :W] = np.maximum(cov[:H, :W], cl)
        out = j * (1 - cov[..., None]) + np.array(COR[d], float) * cov[..., None]
        out = np.clip(np.round(out), 0, 255).astype(np.uint8)
        Image.fromarray(out, "RGB").convert(jp_im.mode).save(dest)
        np.save(OUT / f"candidatas/d{d}/cobertura_PIC1.npy", cov)
        dif = (out != j.astype(np.uint8)).any(-1); ys, xs = np.where(dif)
        # tinta por linha (PT × EN) e altura das versais (T de "Tradução" × E de "English")
        def faixa(cv, y0, y1):
            cs = np.where(cv[y0:y1 + 1, :200].max(0) > 0.3)[0]
            return [int(cs.min()), int(cs.max())]
        # cada linha PT é medida na sua própria cobertura (na D1 a cedilha do ç termina na linha 15 e o "l" começa na 16:
        # agrupar por linhas vazias juntaria as duas)
        gp = [np.where(cl[:, :200].max(1) > 0.3)[0] for cl in por_linha]
        info[f"d{d}"] = dict(
            cor=COR[d], linhas_pt=LINHAS_PT, bases_en=bases,
            pt_linhas=[dict(tinta_y=[int(g.min()), int(g.max())], tinta_x=faixa(cl, int(g.min()), int(g.max())),
                            tinta=round(float(cl[:, :200].sum()), 1)) for g, cl in zip(gp, por_linha)],
            # menor distância (px) entre a tinta (≥ 0,3) da 1ª linha (cedilha, descendentes) e a da 2ª; sem sobreposição
            distancia_min_entre_linhas_px=round(float(np.sqrt(((np.argwhere(por_linha[0] > 0.3)[:, None] - np.argwhere(por_linha[1] > 0.3)[None]) ** 2)
                                                         .sum(-1)).min()), 2),
            px_com_tinta_das_duas_linhas=int(((por_linha[0] > 0) & (por_linha[1] > 0)).sum()),
            en_linhas=[dict(tinta_y=b["tinta_y"], tinta_x=faixa(c_en, *b["tinta_y"]),
                            tinta=round(float(c_en[b["tinta_y"][0] - 1:b["tinta_y"][1] + 2, :200].sum()), 1)) for b in bases],
            caixa_alterada=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())], px_alterados=int(dif.sum()),
            px_alterados_fora_de_x0_200_y0_45=int(dif[45:].sum() + dif[:, 200:].sum()), modo=jp_im.mode, tamanho=list(out.shape[:2][::-1]))
    info["fonte"] = dict(arquivo=str(SAIRA.relative_to(ROOT)), peso=PESO, largura=LARGURA, inclinacao=INCLINACAO, corpo_px=CORPO,
                         espacamento_px=TRACK, x_tinta=X_TINTA)
    json.dump(info, open(OUT / "candidatas/medidas_PIC1.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
