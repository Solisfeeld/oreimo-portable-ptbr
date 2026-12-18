#!/usr/bin/env python3
"""Fase 14: imagens com texto do Disco 2 refeitas em PT-BR a partir dos ORIGINAIS JP do Disco 2 (só cópia isolada).

  * CG302A–CG305A, CG307A–CG311A (cartões de troca de ponto de vista, usados nas cenas — blocos 212): texto branco sobre a
    faixa translúcida. 「Changing Perspective」 (inglês no próprio JP, como o "Get!" do Disco 1) → "Mudança de perspectiva";
    「<nome> View」 → "Visão do/da <nome>" (nomes romanizados, como nas cenas); 「an intermission」 (CG307A) → "um interlúdio";
    「Another Story if route」 (CG302A) → "História alternativa" (as duas partes dizem "história/rota alternativa"; a forma
    completa "Outra história: rota alternativa" passa da área visível, x > 480). CG306A (沙織 View) não é usado em
    nenhuma cena (nenhum bloco 212/213) e CG301A também não: ficam fora.
    Medido no JP: letra branca (255) com sombra preta a ~50 % deslocada (+1, +1), sem desfoque; a faixa é uniforme na
    horizontal. Remoção: máscara = pixels que diferem > 10 da faixa (estimada em cada linha pela mediana móvel horizontal de
    41 px) dentro das caixas fixas do texto (leiaute igual nos 9 cartões) — letra e sombra —, dilatada 2 px; cada trecho mascarado é refeito por interpolação linear NA LINHA
    entre os pixels limpos dos dois lados (se uma ponta encosta na borda da caixa — curva da faixa —, cor da outra
    ponta); se os dois lados diferem (borda da silhueta sob a faixa), NA COLUNA entre os
    pixels limpos de cima e de baixo. Testados e descartados: inpaint do OpenCV (puxava o branco de fora da faixa) e
    interpolação só vertical (as âncoras caíam na sombra: riscos). Texto: Noto Sans JP
    Medium (gótica humanista como a do JP), branca com a mesma sombra, mesmo corpo do JP (largura de "Changing Perspective" = a do JP),
    desenhada a 8× e reduzida; a da esquerda alinhada à direita no mesmo x do JP (a faixa termina na curva),
    a da direita alinhada à esquerda no mesmo x do JP. Pixels fora das caixas: originais.
  * image_title/fl_info.gim.gz e fl_info2.gim.gz (cópias usadas pelos Extras): conteúdo GIM idêntico às de image_main
    (md5 após descompactar) → mesma imagem PT já gerada pelo construtor (disco2_imagens.py), sob o nome .gim.gz.
Todas as imagens passam por na_paleta (só os pixels editados mudam de cor; o resto fica idêntico ao JP).
Saída: CANDIDATA_RECURSOS/imagens/<NOME>.png (nome = chave de imagens_pt: "CG303A.gim", "fl_info.gim.gz"…) + cópia em
build/fase14/raiz/build/imagens/disco2/pt_ui/; _trabalho/img/medidas.json. Rodar com build/fase14/raiz/build/venv/bin/python.
"""
import json
import shutil
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo")
R14 = ROOT / "build/fase14/raiz"
F14 = Path(__file__).resolve().parents[1]
JP2 = ROOT / "build/imagens/disco2/jp"
OUT = F14 / "CANDIDATA_RECURSOS/imagens"
UI = R14 / "build/imagens/disco2/pt_ui"
FONTE = str(ROOT / "ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf")

PERSP = {"CG302A": "História alternativa", "CG303A": "Visão do Kyousuke", "CG304A": "Visão da Kirino",
         "CG305A": "Visão da Kuroneko", "CG307A": "um interlúdio", "CG308A": "Visão da Manami", "CG309A": "Visão da Ayase", "CG310A": "Visão da Kanako",
         "CG311A": "Visão da Sena"}
ESQ = "Mudança de perspectiva"
CX_ESQ = (100, 259, 216, 231)     # x0, x1, y0, y1 (texto da esquerda no JP: x 106–255, y 218–229)
CX_DIR = (314, 472, 233, 249)     # texto da direita (JP: começa em x 321 nos 9 cartões; termina em 383–469)
X_DIR = 321
K = 8


def fonte(tam):
    f = ImageFont.truetype(FONTE, int(round(tam * K)))
    f.set_variation_by_name(b"Medium")
    return f


def tinta(txt, tam):
    """máscara de cobertura (0..1) do texto, desenhada a 8× e reduzida; origem = início da linha de base."""
    f = fonte(tam)
    w = int(f.getlength(txt)) + 4 * K
    im = Image.new("L", (w + (8 - w % 8) % 8, 24 * K), 0)
    ImageDraw.Draw(im).text((2 * K, 18 * K), txt, font=f, anchor="ls", fill=255)
    m = np.array(im.resize((im.width // K, im.height // K), Image.BOX)) / 255.0
    return m, 18        # linha de base em y = 18 da máscara


def mascara_texto(a, cx):
    """letra branca + sombra: |pixel − faixa| > 10, com a faixa estimada em cada linha pela mediana móvel horizontal de 41 px
    (a tinta ocupa menos da metade da janela; a mediana preserva a borda da silhueta)."""
    from scipy.ndimage import median_filter
    x0, x1, y0, y1 = cx
    lum = a[..., :3].astype(float).mean(2)
    pad = 24
    sub = lum[y0:y1, max(0, x0 - pad):x1 + pad]
    ref = median_filter(sub, size=(1, 41), mode="nearest")
    d = np.abs(sub - ref)[:, x0 - max(0, x0 - pad):x0 - max(0, x0 - pad) + (x1 - x0)]
    m = np.zeros(lum.shape, bool)
    m[y0:y1, x0:x1] = d > 10
    return m


def perspectiva(nome, pt_dir, tam):
    jp = Image.open(JP2 / f"image_event__{nome}.gim.png").convert("RGBA")
    a = np.array(jp)
    m = mascara_texto(a, CX_ESQ) | mascara_texto(a, CX_DIR)
    ys, xs = np.where(mascara_texto(a, CX_DIR))
    x_dir = X_DIR                                           # início do rótulo da direita no JP (medido: 321 nos 9)
    b = a.copy().astype(float)
    for cx in (CX_ESQ, CX_DIR):
        mm = cv2.dilate(mascara_texto(a, cx).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        lum = a[..., :3].astype(float).mean(2)
        n_h = n_v = 0
        for y in np.where(mm.any(1))[0]:
            xs = np.where(mm[y])[0]
            # trechos contínuos mascarados na linha
            cortes = np.where(np.diff(xs) > 1)[0]
            for seg in np.split(xs, cortes + 1):
                xl, xr = seg[0] - 1, seg[-1] + 1
                x0c, x1c, y0c, y1c = cx
                if xr >= x1c - 1 or xl <= x0c:                   # uma ponta na borda da caixa (curva da faixa):
                    xo = xl if xr >= x1c - 1 else xr             # a faixa é uniforme na linha → cor da outra ponta
                    b[y, seg, :3] = a[y, xo, :3]
                    n_h += len(seg)
                elif abs(lum[y, xl] - lum[y, xr]) <= 20:          # mesma faixa dos dois lados: interpola na linha
                    t = ((seg - xl) / (xr - xl))[:, None]
                    b[y, seg, :3] = a[y, xl, :3] * (1 - t) + a[y, xr, :3] * t
                    n_h += len(seg)
                else:                                            # borda da silhueta no meio: interpola na coluna
                    for x in seg:
                        ya = y - 1
                        while mm[ya, x] and ya > y0c:
                            ya -= 1
                        yb = y + 1
                        while mm[yb, x] and yb < y1c - 1:
                            yb += 1
                        t = (y - ya) / (yb - ya)
                        b[y, x, :3] = a[ya, x, :3] * (1 - t) + a[yb, x, :3] * t
                        n_v += 1
        INFO.setdefault(nome, []).append({"pixels_linha": n_h, "pixels_coluna": n_v})
    b = np.clip(np.round(b), 0, 255).astype(np.uint8)
    LIMPO[nome] = b.copy()
    out = b.astype(float)
    for txt, alinhar, xref, base in ((ESQ, "dir", 255, 228), (pt_dir, "esq", x_dir, 245)):
        cob, bl = tinta(txt, tam)
        cols = np.where(cob.max(0) > 0.02)[0]
        c0, c1 = cols.min(), cols.max()
        x = xref - c1 if alinhar == "dir" else xref - c0
        y = base - bl
        h, w = cob.shape
        sombra = np.zeros_like(cob)
        sombra[1:, 1:] = cob[:-1, :-1]                     # sombra do JP: preta a ~50 %, deslocada (+1, +1), sem desfoque
        reg = out[y:y + h, x:x + w, :3] * (1 - 0.5 * sombra[:, :, None])
        al = cob[:, :, None]
        out[y:y + h, x:x + w, :3] = reg * (1 - al) + 255 * al
    im = Image.fromarray(np.clip(np.round(out), 0, 255).astype(np.uint8), "RGBA")
    fora = np.ones(m.shape, bool)
    fora[CX_ESQ[2] - 2:CX_ESQ[3] + 2, 60:300] = False
    fora[CX_DIR[2] - 2:CX_DIR[3] + 2, 280:480] = False
    alt_fora = int((np.abs(np.array(im).astype(int) - a.astype(int)).sum(-1)[fora] > 0).sum())
    return im, {"mascara_px": int(m.sum()), "x_rotulo_jp": x_dir, "pixels_alterados_fora_das_faixas": alt_fora}


LIMPO = {}
INFO = {}


def corpo_jp():
    """corpo em que "Changing Perspective" tem a largura do JP (x 106–255 = 150 px de tinta)."""
    melhor = None
    for t10 in range(100, 200):
        cob, _ = tinta("Changing Perspective", t10 / 10)
        cols = np.where(cob.max(0) > 0.02)[0]
        w = cols.max() - cols.min() + 1
        if melhor is None or abs(w - 150) < abs(melhor[1] - 150):
            melhor = (t10 / 10, w)
    return melhor


def et_bg2():
    """cabeçalho dos Extras na 2ª arte (et_bg2): o MESMO procedimento do et_bg (disco2_imagens.diversos_d2 = método aprovado do
    Disco 1: só 「おまけ」 → "_Extras", gótica regular 11 px, cor (126,107,113), paleta JP), no deslocamento medido por
    correlação com o cabeçalho do Disco 1: (−55, 0), diferença média 11,9 (et_bg: (−30, +1), 12,3)."""
    sys.path.insert(0, str(R14 / "ferramentas"))
    import arte_texto as at
    import imagens_texto as it
    import disco2_imagens as d2
    arq = "image_title__image_title__et_bg2.gim.gz.png"
    a = np.array(Image.open(JP2 / arq).convert("RGBA"))
    b1 = np.array(Image.open(ROOT / "build/imagens/jp/image_title__image_title__et_bg.gim.gz.png").convert("L")).astype(float)
    g = np.array(Image.fromarray(a).convert("L")).astype(float)
    melhor = min((np.abs(g[160 + dy:177 + dy, 110 + dx:372 + dx] - b1[160:177, 110:372]).mean(), dx, dy)
                 for dy in range(-8, 9) for dx in range(-90, 30) if 110 + dx >= 0)
    _d, dx, dy = melhor
    assert _d < 20, melhor
    reg = np.zeros(a.shape[:2], bool)
    reg[162 + dy:175 + dy, 342 + dx:372 + dx] = True
    escuro = a[..., :3].astype(int).mean(2) < 200
    a2 = at.remover(a, at.dilatar_mask(escuro & reg, 1), raio=3)
    im = Image.fromarray(a2, "RGBA")
    at.escrever(im, (342 + dx, 163 + dy, 390 + dx, 174 + dy), "_Extras",
                it.Estilo("gotica_reg", 11, tam_min=8, cor=(126, 107, 113, 255), contornos=[(0, (0, 0, 0, 0))], alinhar="esq"))
    im = d2._na_paleta(arq, im)
    alt = np.abs(np.array(im).astype(int) - a.astype(int)).sum(-1) > 0
    fora = alt.copy()
    fora[160 + dy:178 + dy, 330 + dx:400 + dx] = False
    return im, {"deslocamento": [dx, dy], "diferenca_media": round(float(_d), 1),
                "pixels_alterados": int(alt.sum()), "alterados_fora_da_area_do_cabecalho": int(fora.sum())}


ONOMATO = "AAAI~"


def cg201c():
    """CG201C (_KIFK_0002A @123/@124: a Ayase queima a cabeça da Kanako enterrada com uma lupa): 「ギャー」 = grito de dor →
    "AAAI~" ("ai" = interjeição de dor; maiúsculas e ~ como as onomatopeias latinas; o EN pôs "GYA~"). Medido no JP: letras
    arredondadas pesadas, sem contorno, degradê vertical POR LETRA de laranja (242,95,67) a amarelo (247,211,114), em diagonal
    descendente e diminuindo (ギ grande, ャ e ー menores), tudo sobre o branco do balão de pensamento (x 51–140, y 62–104).
    Remoção: pixels laranja/amarelos nessa área (R > 200, R − B > 90), dilatados 2 px, preenchidos com a mediana local do
    branco do balão (o inpaint puxava o cinza do contorno). Letras: M PLUS Rounded 1c Black, desenhadas a 8× e reduzidas."""
    sys.path.insert(0, str(R14 / "ferramentas"))
    import arte_texto as at
    a = np.array(Image.open(JP2 / "image_event__CG201C.gim.png").convert("RGBA"))
    ai = a.astype(int)
    m = (ai[..., 0] > 200) & (ai[..., 0] - ai[..., 2] > 90)
    zona = np.zeros(m.shape, bool)
    zona[55:110, 45:142] = True
    zona[50:84, 98:150] = False          # canto superior direito: contorno do balão e cabelo (cor parecida); JP lá: nada
    m &= zona
    md = at.dilatar_mask(m, 2)
    # preenchimento: mediana local do branco do balão (pixels claros não mascarados numa janela de 15 px); o inpaint puxava
    # o cinza do contorno preto do balão (testado e descartado)
    out = a.astype(float)
    claro = (ai[..., :3].mean(2) > 215) & ~md
    for y, x in zip(*np.where(md)):
        win = (slice(max(0, y - 7), y + 8), slice(max(0, x - 7), x + 8))
        sel = claro[win]
        if sel.sum() >= 5:
            out[y, x, :3] = np.median(ai[win][sel][:, :3], axis=0)
    topo, base_c = np.array([242, 95, 67.]), np.array([247, 211, 114.])
    f_path = str(ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Black.ttf")
    # (letra, corpo px, x, linha de base y): grande → pequena, em diagonal como o JP
    # corpo decrescente como o JP (ギ grande, depois menores); x pela largura real de cada letra; linha de base em diagonal;
    # a última letra termina antes de x 141 (borda direita do balão nessa altura)
    tams = [36, 31, 27, 25, 24]
    xs_, x = [], 52
    for ch, tam in zip(ONOMATO, tams):
        xs_.append(x)
        x += ImageFont.truetype(f_path, tam).getlength(ch) - 1
    assert x <= 141, x
    pos = [(ch, tam, xx, int(round(92 + (xx - 52) * 0.12))) for ch, tam, xx in zip(ONOMATO, tams, xs_)]
    for ch, tam, x, yb in pos:
        f = ImageFont.truetype(f_path, tam * K)
        im = Image.new("L", (60 * K, 60 * K), 0)
        ImageDraw.Draw(im).text((4 * K, 48 * K), ch, font=f, anchor="ls", fill=255)
        im = im.rotate(-8, resample=Image.BICUBIC, center=(4 * K, 48 * K))
        cob = np.array(im.resize((60, 60), Image.BOX)) / 255.0
        ys = np.where(cob.max(1) > 0.05)[0]
        y0, y1 = ys.min(), ys.max()
        t = np.clip((np.arange(60) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]
        cor = topo * (1 - t) + base_c * t
        X, Y = int(round(x)) - 4, int(yb) - 48
        reg = out[Y:Y + 60, X:X + 60, :3]
        al = cob[:, :, None]
        out[Y:Y + 60, X:X + 60, :3] = reg * (1 - al) + cor * al
    res = Image.fromarray(np.clip(np.round(out), 0, 255).astype(np.uint8), "RGBA")
    alt = np.abs(np.array(res).astype(int) - ai).sum(-1) > 0
    fora = alt.copy()
    fora[45:115, 40:150] = False
    return res, {"pt": ONOMATO, "mascara_px": int(m.sum()), "pixels_alterados": int(alt.sum()),
                 "alterados_fora_da_area": int(fora.sum())}


def na_paleta(arq, im):
    """método aprovado (imagens_texto.na_paleta_jp / disco2_imagens._na_paleta): só os pixels editados vão para a cor mais
    próxima da paleta JP desta imagem; o resto fica idêntico ao JP e o GIM P8 entra sem reconversão da arte inteira."""
    sys.path.insert(0, str(R14 / "ferramentas"))
    import disco2_imagens as d2
    return d2._na_paleta(arq, im)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    med = {}
    tam, w = corpo_jp()
    med["corpo"] = {"tam_px": tam, "largura_Changing_Perspective": int(w)}
    for nome, txt in PERSP.items():
        im, info = perspectiva(nome, txt, tam)
        im = na_paleta(f"image_event__{nome}.gim.png", im)
        im.save(OUT / f"{nome}.gim.png")
        med[nome] = {"pt": [ESQ, txt], **info, "reconstruido": INFO[nome]}
        Image.fromarray(LIMPO[nome], "RGBA").save(F14 / f"_trabalho/img/limpo_{nome}.png")
    im, info = cg201c()
    im = na_paleta("image_event__CG201C.gim.png", im)
    im.save(OUT / "CG201C.gim.png")
    med["CG201C.gim"] = info
    im, info = et_bg2()
    im.save(OUT / "et_bg2.gim.gz.png")
    med["et_bg2.gim.gz"] = info
    # cópias image_title/fl_info*.gim.gz = mesmo GIM das de image_main (md5 conferido em _trabalho/img/fl_info_md5.txt)
    for n in ("fl_info", "fl_info2"):
        shutil.copy2(UI / f"{n}.gim.png", OUT / f"{n}.gim.gz.png")
        med[f"{n}.gim.gz"] = {"origem": f"pt_ui/{n}.gim.png (gerada por disco2_imagens.py, mesma imagem JP)"}
    for p in OUT.glob("*.png"):
        shutil.copy2(p, UI / p.name)
    (F14 / "_trabalho/img/medidas.json").write_text(json.dumps(med, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(med, ensure_ascii=False)[:600])


if __name__ == "__main__":
    main()
