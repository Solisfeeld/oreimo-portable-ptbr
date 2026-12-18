#!/usr/bin/env python3
"""Etapa gráfica (lote 8): rótulos dos Extras do DISCO 2 (et_icon.gim.gz: 6 ícones; et_icon2.gim.gz: 7) — cópia isolada.

  build/venv/bin/python refazer_et_icon_d2.py PASTA_SAIDA

Estilo = o dos rótulos do Disco 1 aprovados (imagens_texto, 31/10): M PLUS Rounded 1c Medium em maiúsculas, 7,25 px,
desenhado a 8× e reduzido, alfa^0,8, cor marrom amostrada do JP. Os ícones ficam (pixels JP); só os rótulos mudam.
Medido no JP do Disco 2 (512×56): ícones até a linha 34; rótulos de uma linha nas linhas 36–43 (base 44), de duas
linhas 36–43 e 46–53 (base 54); centros 22 / 76 / 130,5 / 187 / 241 / 297,5 / 351,5.
Textos (Disco 1 + envpsp do Disco 2 + GLOSSARIO):
  着せ替え／ブロック崩し → TROCA-ROUPA / QUEBRA-BLOCOS (GLOSSARIO: "quebra-blocos troca-roupa"; duas linhas como o JP)
  アルバム ÁLBUM · ミュージック MÚSICAS · シーンリスト CENAS · フローチャート FLUXOGRAMA · O.R.E.リスト LISTA O.R.E.
  おまけ／シナリオ → CENÁRIOS / EXTRAS (envpsp D2 token 6191 "Cenários extras"; duas linhas como o JP)
O 1º rótulo só tem 44 px até a borda esquerda (o JP vai de x 1 a 44): no corpo comum (7,25) "QUEBRA-BLOCOS" mede
~56 px. Decisão provisória: esse rótulo no maior corpo em que as duas linhas cabem com 1 px de margem à esquerda e sem
encostar em ÁLBUM, centrado o mais perto possível do centro do ícone; os outros no corpo comum.
"""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo")
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
FONTE = ROOT / "ferramentas/fontes/mplusrounded1c/MPLUSRounded1c-Medium.ttf"
K = 8
CENTROS = [22, 76, 130.5, 187, 241, 297.5, 351.5]          # v1: centros dos rótulos JP
# v2 (pedido do Mike, 15/11): medido no PPSSPP (L8b) — a textura é desenhada em (78, 178) e o seletor amarelo tem 62 px,
# com centros, em coordenadas da textura, abaixo (o 7º, só no et_icon2, não foi visto no jogo: centro do ícone JP)
BLOCOS = [23.5, 76.5, 132.5, 185.5, 242.5, 298.5, 352.0]
ICONES = [(5, 39), (60, 94), (115, 149), (171, 205), (223, 259), (281, 313), (335, 369)]   # faixas de colunas de cada ícone (com folga)
DESLOC_ICONE = [1, 0, 0, -2, 1, 1, 0]      # px inteiros: leva o centro de cada ícone JP a ±0,5 px do centro do bloco
ROTULOS_V2 = [("QUEBRA-", "BLOCOS", "TROCA-ROUPA"), ("ÁLBUM",), ("MÚSICAS",), ("CENAS",), ("FLUXOGRAMA",), ("LISTA O.R.E.",), ("CENÁRIOS", "EXTRAS")]
BASES_V2 = (42, 49, 56)
CORPO_V2 = 6.9                                # um corpo só para todos os rótulos do Disco 2
ROTULOS = [("TROCA-ROUPA", "QUEBRA-BLOCOS"), ("ÁLBUM",), ("MÚSICAS",), ("CENAS",), ("FLUXOGRAMA",), ("LISTA O.R.E.",),
           ("CENÁRIOS", "EXTRAS")]
BASES = (44, 54)
CORPO = 7.25


def largura(t, corpo):
    f = ImageFont.truetype(str(FONTE), corpo * K)
    r = Image.new("L", (int(f.getlength(t)) + 16 * K, 16 * K), 0)
    ImageDraw.Draw(r).text((2 * K, 12 * K), t, font=f, anchor="ls", fill=255)
    b = r.getbbox()
    return (b[2] - b[0]) / K, r.crop((b[0], 0, b[2], 16 * K))


def main(saida, versao="v2", icones_jp=False):
    sai = Path(saida); sai.mkdir(parents=True, exist_ok=True)
    for nome, n in (("et_icon.gim.gz", 6), ("et_icon2.gim.gz", 7)):
        a = np.array(Image.open(glob.glob(str(E / f"_trabalho/png/d2/jp/*__{nome}.png"))[0]).convert("RGBA"))
        rgb = a[..., :3].astype(int)
        lab = (a[..., 3] > 200) & (rgb[..., 0] - rgb[..., 2] > 60) & (rgb[..., 1] < 120) & (np.arange(56)[:, None] >= 35)
        cor = np.median(a[lab][:, :3], 0).round().astype(int)
        a[35:, :] = 0
        tinta = Image.new("L", (a.shape[1] * K, 56 * K), 0)
        rel = []
        if versao == "v2" and not icones_jp:
            # ícones: os pixels do JP, deslocados por inteiro (sem reamostragem) para o centro do bloco amarelo
            topo = a[:35].copy()
            novo_topo = np.zeros_like(topo)
            for (x0, x1), dx in zip(ICONES[:n], DESLOC_ICONE[:n]):
                novo_topo[:, x0 + dx:x1 + dx] = topo[:, x0:x1]
            a[:35] = novo_topo
        for i in range(n):
            if versao == "v2":
                linhas, cx, corpo, bases = ROTULOS_V2[i], BLOCOS[i], CORPO_V2, BASES_V2
            else:
                linhas, cx, corpo, bases = ROTULOS[i], CENTROS[i], CORPO, BASES
                if i == 0:
                    lim = CENTROS[1] - largura("ÁLBUM", CORPO)[0] / 2 - 4 - 1
                    while max(largura(t, corpo)[0] for t in linhas) > lim:
                        corpo -= 0.25
                    w = max(largura(t, corpo)[0] for t in linhas)
                    cx = max(cx, 1 + w / 2)
            for j, t in enumerate(linhas):
                w, r = largura(t, corpo)
                tinta.paste(r, (int(round(cx * K - r.width / 2)), (bases[j] - 12) * K), r)
            wmax = max(largura(t, corpo)[0] for t in linhas)
            rel.append(f"{'/'.join(linhas)}: corpo {corpo}, centro {cx:.1f}, largura {wmax:.1f} → x {cx - wmax / 2:.1f}–{cx + wmax / 2:.1f}"
                       + (f" (bloco x {BLOCOS[i] - 31:.1f}–{BLOCOS[i] + 31:.1f})" if versao == "v2" else ""))
        alfa = (np.array(tinta.resize((a.shape[1], 56), Image.BOX)) / 255.0) ** 0.8
        novo = alfa > 0
        a[novo, :3] = cor
        a[novo, 3] = (alfa[novo] * 255).astype(np.uint8)
        # P8: o JP usa 256 cores, 249–251 delas nos ícones (y < 35); os rótulos do JP cabem nas 5–7 que sobram (antialias
        # grosso). Aqui igual: os ícones ficam pixel a pixel; o marrom do rótulo recebe os níveis de alfa que cabem nas
        # cores livres (k-médias 1D sobre o alfa desenhado) e cada pixel do rótulo vai à cor mais próxima (pré-multiplicada)
        # entre essas e as cores dos ícones
        a[a[..., 3] == 0] = 0
        pal_ic = np.unique(a[:35].reshape(-1, 4), axis=0).astype(float)
        livres = 256 - len(pal_ic)
        al = a[35:, :, 3][a[35:, :, 3] > 0].astype(float)
        niveis = np.quantile(al, np.linspace(0, 1, livres + 2)[1:-1])
        for _ in range(30):
            lab_ = np.abs(al[:, None] - niveis[None]).argmin(1)
            niveis = np.array([al[lab_ == k].mean() if (lab_ == k).any() else niveis[k] for k in range(livres)])
        niveis[np.argmax(niveis)] = 255
        pal = np.concatenate([pal_ic, np.array([[*cor, round(v)] for v in niveis], float)])
        pal = np.unique(pal, axis=0)
        pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
        reg = a[35:].reshape(-1, 4).astype(float)
        idx = ((pre(reg)[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
        a[35:] = pal[idx].reshape(a[35:].shape).astype(np.uint8)
        a[a[..., 3] == 0] = 0
        print("   cores:", len(np.unique(a.reshape(-1, 4), axis=0)), "| níveis de alfa do rótulo:", sorted(int(round(v)) for v in niveis))
        Image.fromarray(a, "RGBA").save(sai / f"d2_{nome.split('.')[0]}_{versao}{'_alt_icones_jp' if icones_jp else ''}.png")
        print(nome, "cor", tuple(cor), "| cores:", len(np.unique(a.reshape(-1, 4), axis=0)))
        for r in rel:
            print("  ", r)


if __name__ == "__main__":
    main(sys.argv[1], versao="v1" if "--v1" in sys.argv else "v2", icones_jp="--icones-jp" in sys.argv)
