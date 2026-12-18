#!/usr/bin/env python3
"""Retomada 15/11 — correção 1: rótulos e ícones dos Extras do DISCO 2 (et_icon.gim.gz: 6 opções; et_icon2.gim.gz: 7).
Cópia isolada; substitui, como candidata, as versões v1 de RECURSOS_CORRIGIDOS/imagens (que ficam preservadas).

  build/venv/bin/python extras_d2.py PASTA_SAIDA [--tres-linhas] [--icones-jp]

Medido no PPSSPP (execução L8b_minijogo_depois, diferença entre quadros com a seleção em cada opção):
  * a textura é desenhada na tela em (78, 178) (casamento do ícone JP: erro 0,9);
  * o seletor amarelo tem 62 px de largura e fica, na tela, em x 71–132 / 124–185 / 180–241 / 233–294 / 290–351 /
    346–407 → centros, em coordenadas da textura: 23,5 / 76,5 / 132,5 / 185,5 / 242,5 / 298,5;
  * os ícones JP ficam a −1,5 / +0,5 / −0,5 / +2,5 / −1,5 / −1,5 px desses centros (o próprio JP não é exato).
Causa do defeito da v1: o 1º rótulo estava centrado em x 30 (6,5 px à direita do bloco) e media 58 px (saía 5 px do
bloco); os outros estavam nos centros dos rótulos JP (até 2 px fora do bloco).
Correção:
  * ÍCONES: pixels do JP deslocados por inteiro (sem reamostragem) +1 / 0 / 0 / −2 / +1 / +1 px → todos a ±0,5 px do
    centro do bloco (--icones-jp mantém as posições do JP, alternativa);
  * RÓTULOS: centrados pela tinta no centro do bloco; fonte e corpo dos rótulos aprovados do Disco 1 (M PLUS Rounded
    1c Medium, 7,25 px, maiúsculas, marrom do JP) em TODOS — o corpo não foi reduzido;
  * 1º rótulo (着せ替え／ブロック崩し = "quebra-blocos troca-roupa", termo do GLOSSARIO e do título do minijogo do
    Disco 1; o Disco 1 não tem essa opção nos Extras): centrado no bloco só há 47 px (o bloco começa 7,5 px antes da
    borda esquerda da textura). No corpo 7,25, "QUEBRA-BLOCOS" mede 58 px e "TROCA-ROUPA" 49,5.
    Ordem de tentativa pedida pelo Mike (15/11): espaçamento → centralização/margens → largura moderada → só então
    reduzir a fonte.
      v4 (pedido do Mike, 15/11 — compactar mais): --compacto=−0,6,44 → espaçamento −0,6 px e largura das letras só
        até 44 px (v3: 49), corpo 7,25 mantido, centrado no bloco; regra única: nenhum rótulo passa de 44 px
        (FLUXOGRAMA recebe −0,3 px; os curtos não mudam). Alternativa B: --compacto=−0,5,44,6,9 (corpo 6,9).
      CANDIDATA (duas linhas, como o JP): TROCA-ROUPA / QUEBRA-BLOCOS com −0,35 px de espaçamento entre letras
        (58 → 53,8 px), centro em x 24,5 (1 px à direita do centro do bloco, o que dá 49 px) e largura das letras a
        91 % — o mínimo que falta; corpo 7,25 mantido. Só com espaçamento seriam −0,9 px por letra (as letras se
        encavalam).
      --tres-linhas (alternativa, sem condensar nada): QUEBRA- / BLOCOS / TROCA-ROUPA, −0,35 px de espaçamento.
  * 7º rótulo (só et_icon2): CENÁRIOS / EXTRAS, centrado no ícone JP (bloco não visto no jogo).
Paleta: os ícones ocupam 249–251 das 256 cores; o rótulo usa as livres (marrom em poucos níveis de alfa), como no JP.
"""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
FONTE = "/home/mike/Documentos/Oreimo/ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Medium.ttf"
K, CORPO = 8, 7.25
BLOCOS = [23.5, 76.5, 132.5, 185.5, 242.5, 298.5, 352.0]
ICONES = [(5, 39), (60, 94), (115, 149), (171, 205), (223, 259), (281, 313), (335, 369)]
DESLOC = [1, 0, 0, -2, 1, 1, 0]
ROT3 = [("QUEBRA-", "BLOCOS", "TROCA-ROUPA"), ("ÁLBUM",), ("MÚSICAS",), ("CENAS",), ("FLUXOGRAMA",), ("LISTA O.R.E.",), ("CENÁRIOS", "EXTRAS")]
ROT2 = [("TROCA-ROUPA", "QUEBRA-BLOCOS")] + ROT3[1:]
LIMITE1 = 47.0


def linha(texto, tracking=0.0, escala=1.0, corpo=None):
    """tinta de uma linha (L, a K×) com espaçamento extra `tracking` (px a 1×) e escala horizontal `escala`"""
    f = ImageFont.truetype(FONTE, int((corpo or CORPO) * K))
    r = Image.new("L", (int(f.getlength(texto)) + 16 * K, 16 * K), 0)
    d = ImageDraw.Draw(r)
    x = 4.0 * K
    for i, c in enumerate(texto):
        d.text((x, 12 * K), c, font=f, anchor="ls", fill=255)
        x += f.getlength(c) + tracking * K
    b = r.getbbox()
    r = r.crop((b[0], 0, b[2], 16 * K))
    if escala != 1.0:
        r = r.resize((max(1, int(round(r.width * escala))), r.height), Image.LANCZOS)
    return r


def main():
    sai = Path(sys.argv[1]); sai.mkdir(parents=True, exist_ok=True)
    duas, icjp = "--tres-linhas" not in sys.argv, "--icones-jp" in sys.argv
    # v4 (pedido do Mike, 15/11: compactar mais TROCA-ROUPA / QUEBRA-BLOCOS): --compacto TRACKING,ALVO[,CORPO]
    comp = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--compacto=")), None)
    if comp:
        v = [float(x) for x in comp.split(",")]
        TRK1, ALVO1, CORPO1 = v[0], v[1], (v[2] if len(v) > 2 else CORPO)
    suf = ("" if duas else "_alt_tres_linhas") + ("_alt_icones_jp" if icjp else "")
    versao = "v3"
    if comp:
        versao = "v4" + next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--sufixo=")), "")
    for nome, n in (("et_icon.gim.gz", 6), ("et_icon2.gim.gz", 7)):
        a = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d2/jp/*__{nome}.png"))[0]).convert("RGBA"))
        rgb = a[..., :3].astype(int)
        lab = (a[..., 3] > 200) & (rgb[..., 0] - rgb[..., 2] > 60) & (rgb[..., 1] < 120) & (np.arange(56)[:, None] >= 35)
        cor = np.median(a[lab][:, :3], 0).round().astype(int)
        a[35:, :] = 0
        if not icjp:
            topo = a[:35].copy(); novo = np.zeros_like(topo)
            for (x0, x1), dx in zip(ICONES[:n], DESLOC[:n]):
                novo[:, x0 + dx:x1 + dx] = topo[:, x0:x1]
            a[:35] = novo
        tinta = Image.new("L", (a.shape[1] * K, 56 * K), 0)
        rel = []
        for i in range(n):
            linhas = (ROT2 if duas else ROT3)[i]
            trk, esc, cx = 0.0, 1.0, BLOCOS[i]
            bases = {1: (43,), 2: (43, 50), 3: (41, 48, 55)}[len(linhas)]
            corpo_i = CORPO
            if i == 0 and comp:
                # compactação: espaçamento TRK1 e largura das letras reduzida só até a linha mais larga medir ALVO1;
                # centro no centro do bloco (23,5) — sobra margem dos dois lados
                trk, corpo_i, cx = TRK1, CORPO1, BLOCOS[0]
                w = max(linha(t, trk, 1.0, corpo_i).width for t in linhas) / K
                esc = min(1.0, ALVO1 / w)
            elif comp and max(linha(t).width for t in linhas) / K > ALVO1:
                # regra única da v4: nenhum rótulo passa de ALVO1 px — primeiro espaçamento (até TRK1), depois largura;
                # rótulos curtos não são tocados
                lg = max(linhas, key=lambda t: linha(t).width)
                w0 = linha(lg).width / K
                trk = max(TRK1, -(w0 - ALVO1) / max(1, len(lg) - 1))
                w1 = max(linha(t, trk).width for t in linhas) / K
                esc = min(1.0, ALVO1 / w1)
            elif i == 0:
                trk = -0.35
                if duas:
                    cx = 24.5                                  # 1 px à direita do centro do bloco → 49 px úteis
                    w = max(linha(t, trk).width for t in linhas) / K
                    esc = min(1.0, 2 * cx / w)
                else:
                    while max(linha(t, trk).width for t in linhas) / K > LIMITE1:
                        trk -= 0.05
            for j, t in enumerate(linhas):
                r = linha(t, trk, esc, corpo_i)
                tinta.paste(r, (int(round(cx * K - r.width / 2)), (bases[j] - 12) * K), r)
            w = max(linha(t, trk, esc, corpo_i).width for t in linhas) / K
            if i == 0:
                # menor distância (px a 1×) entre letras vizinhas da linha mais larga: nada pode encostar
                import cv2
                r = np.array(linha(max(linhas, key=len), trk, esc, corpo_i)) > 127
                n_, lab = cv2.connectedComponents(r.astype(np.uint8), connectivity=8)
                dmin = 99.0
                for q in range(1, n_):
                    dq = cv2.distanceTransform((lab != q).astype(np.uint8), cv2.DIST_L2, 3)
                    o = (lab > 0) & (lab != q)
                    if o.any():
                        dmin = min(dmin, float(dq[o].min()) / K)
                rel.append(f"      distância mínima entre letras: {dmin:.2f} px")
            rel.append(f"{' / '.join(linhas)}: corpo {corpo_i}, espaçamento {trk:+.2f} px, escala horizontal {esc:.3f}, largura {w:.1f} → x {cx - w / 2:.1f}–{cx + w / 2:.1f} (bloco {BLOCOS[i] - 31:.1f}–{BLOCOS[i] + 31:.1f})")
        alfa = (np.array(tinta.resize((a.shape[1], 56), Image.BOX)) / 255.0) ** 0.8
        m = alfa > 0
        a[m, :3] = cor
        a[m, 3] = (alfa[m] * 255).astype(np.uint8)
        a[a[..., 3] == 0] = 0
        pal_ic = np.unique(a[:35].reshape(-1, 4), axis=0).astype(float)
        livres = 256 - len(pal_ic)
        al = a[35:, :, 3][a[35:, :, 3] > 0].astype(float)
        niv = np.quantile(al, np.linspace(0, 1, livres + 2)[1:-1])
        for _ in range(30):
            lb = np.abs(al[:, None] - niv[None]).argmin(1)
            niv = np.array([al[lb == k].mean() if (lb == k).any() else niv[k] for k in range(livres)])
        niv[np.argmax(niv)] = 255
        pal = np.unique(np.concatenate([pal_ic, np.array([[*cor, round(v)] for v in niv], float)]), axis=0)
        pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
        reg = a[35:].reshape(-1, 4).astype(float)
        a[35:] = pal[((pre(reg)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)].reshape(a[35:].shape).astype(np.uint8)
        a[a[..., 3] == 0] = 0
        arq = f"d2_{nome.split('.')[0]}_{versao}{suf}.png"
        Image.fromarray(a, "RGBA").save(sai / arq)
        print(arq, "| cores", len(np.unique(a.reshape(-1, 4), axis=0)), "| ícones deslocados:", "não (JP)" if icjp else DESLOC[:n])
        for r_ in rel:
            print("   ", r_)


if __name__ == "__main__":
    main()
