#!/usr/bin/env python3
"""Folhas JP | PT anterior | PT corrigido dos recursos da rodada de ajustes finais (mesma escala, sem deformar).

    build/venv/bin/python ferramentas/folha_ajustes.py <pasta_saida> [pasta_pt_anterior]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
JPD = ROOT / "build" / "imagens" / "jp"
NOVO = ROOT / "build" / "imagens" / "pt_ui"
GS = "image_block__game_sharing__"
BG = (70, 90, 120, 255)
TITULOS = ("JP original", "PT anterior", "PT corrigido")


def abre(caminho, p4=False):
    im = Image.open(caminho).convert("RGBA")
    if p4:                      # o decodificador do projeto troca cada par de pixels em P4
        a = np.array(im)
        a[:, 0::2], a[:, 1::2] = a[:, 1::2].copy(), a[:, 0::2].copy()
        im = Image.fromarray(a, "RGBA")
    return im


def recorte(im, caixa, k):
    b = Image.new("RGBA", im.size, BG)
    b.alpha_composite(im)
    c = b.convert("RGB").crop(caixa)
    return c.resize((c.width * k, c.height * k), Image.NEAREST)


def folha(saida, nome, linhas):
    W = sum(c.width + 8 for c in linhas[0])
    H = sum(max(c.height for c in l) + 8 for l in linhas) + 20
    o = Image.new("RGB", (W, H), (25, 25, 25))
    d = ImageDraw.Draw(o)
    x = 4
    for t, c in zip(TITULOS, linhas[0]):
        d.text((x, 4), t, fill=(255, 255, 120))
        x += c.width + 8
    y = 20
    for l in linhas:
        x = 4
        for c in l:
            o.paste(c, (x, y))
            x += c.width + 8
        y += max(c.height for c in l) + 8
    o.save(saida / f"{nome}.png")
    print(nome, o.size)


def main():
    saida = Path(sys.argv[1])
    saida.mkdir(parents=True, exist_ok=True)
    ant = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "build" / "backup_antes_ajustes_finais" / "pt_ui"

    def trio(jp, nome, caixa, k, p4=False):
        return [recorte(abre(JPD / jp, p4), caixa, k), recorte(abre(ant / f"{nome}.png"), caixa, k), recorte(abre(NOVO / f"{nome}.png"), caixa, k)]
    folha(saida, "avisos_autossalvar_pular_auto", [trio("image_main__sg_systex.gim.png", "sg_systex.gim", (0, 0, 90, 56), 4)])
    folha(saida, "missoes_as_quatro", [trio(f"{GS}{n}.gim.png", f"{n}.gim", (0, 0, 256, 88), 2)
                                       for n in ("bd_mclear", "bd_mcomp", "bd_mlost", "bd_mstart")])
    folha(saida, "botoes_estado_normal", [trio(f"{GS}bd_pmenu.gim.png", "bd_pmenu.gim", (0, 0, 128, 280), 2)])
    folha(saida, "botoes_estado_selecionado", [trio(f"{GS}bd_pmenu.gim.png", "bd_pmenu.gim", (128, 0, 256, 280), 2)])
    folha(saida, "nomes_personagens", [trio("image_block__select__bd_smenu.gim.png", "bd_smenu.gim", (0, 0, 128, 192), 2)])
    folha(saida, "ruim_e_boa", [trio(f"image_main__sg_hint_{n}.gim.png", f"sg_hint_{n}.gim", (0, 0, 64, 32), 5, True) for n in ("bad", "good")])


if __name__ == "__main__":
    main()
