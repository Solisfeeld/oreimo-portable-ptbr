#!/usr/bin/env python3
"""Folhas de comparação JP | PT (1:1 e ampliada) das imagens com texto geradas por imagens_texto.py.

    build/venv/bin/python ferramentas/comparar_imagens.py <dir_saida> NOME [NOME ...]

NOME = chave de saída de imagens_texto (ex.: sg_hint_bad.gim, image_ornament@ORN29.gim, CUT_ORN28.gim, CG200A.gim).
Fundo cinza (60,60,60) para mostrar o alfa; ampliação = maior fator inteiro que cabe em ~900 px de largura por imagem.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import imagens_texto as it  # noqa: E402
import ornamentos  # noqa: E402

FUNDO = (60, 60, 60, 255)


def _gerar(nomes):
    pt = {}
    pt.update(ornamentos.gerar())
    for fn in (it.cursores_e_dicas, it.diversos, it.indicadores, it.icones_ore, it.cortes_conversa):
        if any(n not in pt for n in nomes):
            pt.update(fn())
    return pt


def folha(nome, jp, pt):
    w, h = jp.size
    z = max(1, min(8, 450 // w, 400 // h))
    m = 8
    W = 2 * w + 3 * m + 2 * w * z + m
    H = 18 + max(h, h * z) + m
    sh = Image.new("RGBA", (W, H), FUNDO)
    d = ImageDraw.Draw(sh)
    d.text((2, 2), f"{nome}: JP | PT (1:1)  e  JP | PT ({z}x)", fill=(255, 255, 0, 255))
    x = m
    for im in (jp, pt):
        sh.alpha_composite(im, (x, 18))
        x += w + m
    for im in (jp, pt):
        sh.alpha_composite(im.resize((w * z, h * z), Image.NEAREST), (x, 18))
        x += w * z + m
    return sh


def main():
    saida = Path(sys.argv[1])
    nomes = sys.argv[2:]
    saida.mkdir(parents=True, exist_ok=True)
    pt = _gerar(nomes)
    for n in nomes:
        img = pt[n].convert("RGBA")
        folha(n, it.jp(n), img).save(saida / (n.replace("@", "_") + ".png"))
        print(saida / (n.replace("@", "_") + ".png"))


if __name__ == "__main__":
    main()
