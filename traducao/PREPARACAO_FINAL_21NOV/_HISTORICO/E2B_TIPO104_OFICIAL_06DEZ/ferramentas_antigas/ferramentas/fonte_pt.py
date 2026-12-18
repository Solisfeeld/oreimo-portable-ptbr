#!/usr/bin/env python3
"""Gera a fonte PGF do jogo a partir de fonte livre (Noto Sans JP, SIL OFL 1.1), sem usar nenhum glifo de outra fonte.

    build/venv/bin/python ferramentas/fonte_pt.py [saida.pgf]

Cada caractere usa o avanço de traducao/disco1/sistema/avancos_fonte.tsv: com a mesma largura, nenhuma quebra de linha muda.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import pgf  # noqa: E402

FONTE = ROOT / "ferramentas" / "fontes" / "notosansjp" / "NotoSansJP[wght].ttf"
AVANCOS = ROOT / "traducao" / "disco1" / "sistema" / "avancos_fonte.tsv"
SAIDA = ROOT / "build" / "fonte" / "FONTE.PGF"
PESO, TAM, K = 500, 18.4, 8               # escolhidos em comparação lado a lado na escala de jogo
MARGEM, BASE, ALTURA = 4, 24, 32
# limites declarados no cabeçalho: o motor calcula o entrelinhamento com eles, então mudam a posição de todas as linhas de texto
LIMITES = dict(ascendente=1013, descendente=-139, esq=1008, base=1200, centro=-576, topo=1136,
               avanco=(1184, 1152), tam=(1152, 1232), glifo=(19, 20))


def main():
    saida = Path(sys.argv[1]) if len(sys.argv) > 1 else SAIDA
    saida.parent.mkdir(parents=True, exist_ok=True)
    f = ImageFont.truetype(str(FONTE), int(round(TAM * K)))
    f.set_variation_by_axes([PESO])
    existentes = set(f.getmask("͸").getbbox() or ())           # só para forçar o carregamento da fonte
    del existentes
    from fontTools.ttLib import TTFont
    cmap = TTFont(FONTE).getBestCmap()
    glifos, faltam = {}, []
    for ln in AVANCOS.read_text(encoding="utf-8").splitlines():
        if ln.startswith("#"):
            continue
        cod, av64 = ln.split("\t")
        cod, av64 = int(cod, 16), int(av64)
        g = pgf.Glifo(dim=(0, 0), avanco=(av64, 1152))
        glifos[cod] = g
        if cod not in cmap:
            faltam.append(cod)
            continue
        c = chr(cod)
        av = av64 / 64
        larg = int(av) + 2 * MARGEM + 6
        L = Image.new("L", (larg * K, ALTURA * K), 0)
        nat = f.getlength(c) / K
        ImageDraw.Draw(L).text(((MARGEM + (av - nat) / 2) * K, BASE * K), c, font=f, fill=255, anchor="ls")
        a = np.array(L.resize((larg, ALTURA), Image.BOX))
        v = np.rint(a / 17).astype(np.uint8)
        ys, xs = np.where(v > 0)
        if not len(ys):
            continue
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        g.w, g.h = int(x1 - x0), int(y1 - y0)
        g.left, g.top = int(x0 - MARGEM), int(BASE - y0)
        g.pixels = v[y0:y1, x0:x1].tobytes()
        g.dim = (g.w * 64, g.h * 64)
        g.bearing_x = (g.left * 64, -g.w * 32)
        g.bearing_y = (g.top * 64, 1152 - g.top * 64)
    dados = pgf.escrever(glifos, "Noto Sans JP Medium", limites=LIMITES)
    saida.write_bytes(dados)
    print(f"{saida}: {len(dados):,} bytes, {len(glifos)} caracteres, sem desenho na Noto: {len(faltam)} {[f'{c:04X}' for c in faltam[:24]]}")


if __name__ == "__main__":
    main()
