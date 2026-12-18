#!/usr/bin/env python3
"""Folha de avaliação do tt_cesa corrigido (18/11): JP × EN × PT atual × PT corrigida — tela inteira (2×), zoom do título e
do corpo (4×, com guias: magenta = linha de base, azul = topo das versais, verde = topo da altura-x, medidos sem diacríticos)
e a tabela de medidas (corpo da letra × altura total com diacríticos). Lê candidatas/_testes_TTCESA/medidas_tt_cesa_corrigida.json.
Saída: folhas/tt_cesa_JP_EN_PTatual_PTcorrigida.png
  build/venv/bin/python folhas_tt_cesa.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
FMB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 15)


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (40, 40, 40, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def rot(t, w, fo=FT, h=24, cor="black"):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill=cor, font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=16):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def zoom(im, caixa, s, guias=()):
    """guias: (base, versal, altura_x) em px da textura (absolutos)"""
    x0, y0, x1, y1 = caixa; z = im.crop(caixa).resize(((x1 - x0) * s, (y1 - y0) * s), Image.NEAREST); d = ImageDraw.Draw(z)
    for base, v, xh in guias:
        for y, cor in ((base, (230, 0, 140)), (base - v, (0, 110, 255)), (base - xh, (0, 170, 60))):
            yy = int(round((y - y0) * s)); d.line([(0, yy), (z.size[0], yy)], fill=cor, width=1)
    return z


def main():
    m = json.load(open(OUT / "candidatas/_testes_TTCESA/medidas_tt_cesa_corrigida.json")); g = m["geometria"]
    P = dict(JP=OUT / "dados/d1_jp_tt_cesa.png", EN=OUT / "dados/d2_en_tt_cesa.png",
             PT_atual=OUT / "candidatas/_HISTORICO_TTCESA/tt_cesa_PT_anterior_mplus.png", PT_corrigida=OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png")
    nomes = dict(JP="JP original", EN="EN original (D2)", PT_atual="PT atual (M PLUS Rounded 1c)", PT_corrigida="PT corrigida (Saira, estilo EN)")
    ims = {k: sobre(p) for k, p in P.items()}
    en, pa, pc = m["en_resumo"], m["pt_atual_resumo"], m["pt_corrigida_resumo"]
    # caixas de zoom e guias (base, versal, altura-x) — EN: bases medidas no ajuste (título 48, corpo 98/115/132)
    tit = dict(JP=((60, 14, 420, 50), []), EN=((118, 26, 458, 76), [(48, en["titulo"]["versal"], en["titulo"]["altura_x"]), (68, en["titulo"]["versal"], en["titulo"]["altura_x"])]),
               PT_atual=((60, 14, 420, 50), [(39, pa["titulo"]["versal"], pa["titulo"]["altura_x"])]),
               PT_corrigida=((60, 14, 420, 50), [(g["base_titulo"], pc["titulo"]["versal"], pc["titulo"]["altura_x"])]))
    cor = dict(JP=((64, 52, 420, 126), []), EN=((150, 82, 440, 140), [(b, en["corpo"]["versal"], en["corpo"]["altura_x"]) for b in (98, 115, 132)]),
               PT_atual=((64, 52, 420, 126), [(b, pa["corpo"]["versal"], pa["corpo"]["altura_x"]) for b in (73, 97, 121)]),
               PT_corrigida=((64, 52, 420, 126), [(b, pc["corpo"]["versal"], pc["corpo"]["altura_x"]) for b in g["bases_corpo"][:3]]))
    cheia = lado([pilha([rot(nomes[k] + " (2×)", 1024, FB, 26), ims[k].resize((1024, 544), Image.NEAREST)], 0) for k in P])
    zt = lado([pilha([rot(nomes[k], 1440, FB, 26), zoom(ims[k], *[tit[k][0], 4], guias=tit[k][1])], 0) for k in P])
    zc = lado([pilha([rot(nomes[k], 1440, FB, 26), zoom(ims[k], *[cor[k][0], 4], guias=cor[k][1])], 0) for k in P])
    j = m["jp"]; f2 = lambda v: "—" if v is None else f"{v:.2f}"
    tot = lambda d, pref: f"{np.median([v['total_com_diacriticos'] for k, v in d.items() if k.startswith(pref)]):.2f}"
    cab = "                          │ TÍTULO: versal  altura-x │ total c/ diacríticos ║ CORPO: versal  altura-x │ total c/ diacríticos ║ passo  vão título→corpo"
    lin = [f"EN original (referência)  │        {f2(en['titulo']['versal']):>6}  {f2(en['titulo']['altura_x']):>8} │ {tot(m['en'], 'titulo'):>20} ║        {f2(en['corpo']['versal']):>6}  {f2(en['corpo']['altura_x']):>8} │ {tot(m['en'], 'corpo'):>20} ║ 17     (layout próprio)",
           f"PT atual                  │        {f2(pa['titulo']['versal']):>6}  {f2(pa['titulo']['altura_x']):>8} │ {tot(m['pt_atual'], 'titulo'):>20} ║        {f2(pa['corpo']['versal']):>6}  {f2(pa['corpo']['altura_x']):>8} │ {tot(m['pt_atual'], 'corpo'):>20} ║ 24     20",
           f"PT corrigida              │        {f2(pc['titulo']['versal']):>6}  {f2(pc['titulo']['altura_x']):>8} │ {tot(m['pt_corrigida'], 'titulo'):>20} ║        {f2(pc['corpo']['versal']):>6}  {f2(pc['corpo']['altura_x']):>8} │ {tot(m['pt_corrigida'], 'corpo'):>20} ║ {g['passo']:<6} 16",
           f"JP original (ritmo)       │ kanji do título {j['titulo_kanji_注意']:.2f} (s/ dakuten)│ {j['titulo_total_com_dakuten']:>20.2f} ║ quadro dos caracteres {j['corpo_linha1_altura_do_quadro']:.2f}     │ {'—':>20} ║ 24     16"]
    expl = ["Medida principal = CORPO DA LETRA: versal = maiúsculas sem acento; altura-x = minúsculas sem haste, sem descendente e sem acento "
            "(a c e m n o r s u v w x z). Cedilha, til, acentos, hastes e descendentes NÃO entram; 'total c/ diacríticos' é só informativo.",
            "Método: em cada letra, extensão vertical da tinta ≥ 0,5 nas colunas internas da letra + frações do antisserrilhado das linhas vizinhas; "
            "mediana das letras; a mesma régua nas quatro imagens.",
            f"PT corrigida: título Saira peso 600 · {g['corpo_titulo_px']} px (antes M PLUS ExtraBold 17,5) · x {g['titulo_x'][0]}–{g['titulo_x'][1]} centrado; "
            f"corpo Saira peso 500 largura 112 · {g['corpo_texto_px']} px (antes M PLUS Medium 13,2) · margem x 71, maior linha até x {g['linha_mais_a_direita_x']}.",
            f"Ritmo do JP: vão livre título→1ª linha 16 px; vão livre entre o corpo de linhas consecutivas 8 px (JP: 24 − 16) → passo {g['passo']} px; "
            f"sem espaço extra entre parágrafos (JP); 10 linhas (link quebrado no '/'), bases {g['bases_corpo'][0]}–{g['bases_corpo'][-1]} (painel até 263).",
            f"Fora do interior do painel: {m['px_alterados_fora_do_interior']} px alterados (moldura, fundo e transparência = JP). Grafia do grupo: Solisfeeld."]
    tab = pilha([rot(cab, 2400, FMB, 22)] + [rot(l, 2400, FM, 22) for l in lin] + [rot(e, 2400, FT, 22) for e in expl], 2)
    leg = rot("Zoom 4× — guias medidas: magenta = linha de base · azul = topo das versais · verde = topo da altura-x (sem diacríticos)", 2400, FT)
    folha = pilha([rot("tt_cesa — JP × EN × PT atual × PT corrigida (D1 = D2)", 2400, FB, 30), cheia, tab,
                   rot("Zoom do título", 600, FB, 26), leg, zt, rot("Zoom do corpo (3 primeiras linhas)", 600, FB, 26), leg, zc], 10)
    folha.save(OUT / "folhas/tt_cesa_JP_EN_PTatual_PTcorrigida.png"); print(folha.size)


if __name__ == "__main__":
    main()
