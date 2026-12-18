#!/usr/bin/env python3
"""(SÓ TESTE) ISO em que o cut-in "Início da Conversa a Dois" mostra selos de 64×32 inteiros, em tamanho real e sem nada por cima.

    python3 ferramentas/iso_selo_inteiro.py <iso> <saida.iso> [--passo N] <selo1.png> [selo2.png ...]

O cut-in é uma textura 512×128 desenhada inteira: é o jeito de ver o selo completo, já que o uso real (opção Dicas) não foi reproduzido. Nunca entra na entrega.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from oreimo_core.scene_images import encode_to_gim, FORMAT_P8  # noqa: E402


def main():
    iso, saida, *pngs = sys.argv[1:]
    passo, x0 = 80, 130
    if pngs[0] == "--passo":                  # texturas mais largas que os selos (sg_systex: 128×56)
        passo, x0, pngs = int(pngs[1]), 100, pngs[2:]
    tela = Image.new("RGBA", (512, 128), (0, 0, 0, 0))
    for i, png in enumerate(pngs):
        tela.alpha_composite(Image.open(png).convert("RGBA"), (x0 + passo * (i % 4), 40))
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "c.png"
        tela.save(p)
        gim, _w = encode_to_gim(p.read_bytes(), FORMAT_P8)
        g = Path(t) / "c.gim"
        g.write_bytes(gim)
        subprocess.run([sys.executable, str(Path(__file__).parent / "iso_troca_textura.py"), iso, saida, "CUT_PCUT03.gim", str(g)], check=True)


if __name__ == "__main__":
    main()
