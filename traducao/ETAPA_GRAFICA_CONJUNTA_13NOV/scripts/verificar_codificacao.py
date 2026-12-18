#!/usr/bin/env python3
"""Etapa gráfica (13/11): confere que cada PNG corrigido entra no formato da textura JP (P8) SEM perda.

  build/venv/bin/python verificar_codificacao.py DISCO NOME.gim=arquivo.png [...]   ou   --lista ARQ.tsv (disco<TAB>nome<TAB>png)

Codifica como o construtor (imagens_pt._formatos + encode_to_gim), decodifica e compara pixel a pixel (pixels 100 %
transparentes: só o alfa conta). Não grava nada em ISO.
"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

P = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(P / "ferramentas"))
import imagens_pt  # noqa: E402
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402


def main():
    if sys.argv[1] == "--lista":
        itens = [l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf-8") if l.strip()]
    else:
        itens = [(sys.argv[1],) + tuple(t.split("=", 1)) for t in sys.argv[2:]]
    ruins = 0
    for d in sorted({i[0] for i in itens}):
        res_jp = (P / f"build/extraido/disco{d}_jp/RES.DAT").read_bytes()
        meus = [i for i in itens if i[0] == d]
        fmt = imagens_pt._formatos(res_jp, {i[1] for i in meus})
        for _, nome, f in meus:
            gim, aviso = encode_to_gim(Path(f).read_bytes(), fmt[nome])
            with gim2png(gim, SimpleNamespace(verbose=False)) as im:
                dec = np.array(im.convert("RGBA"))
            orig = np.array(Image.open(f).convert("RGBA"))
            vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
            dif = int((vis(dec) != vis(orig)).any(2).sum())
            ruins += dif > 0
            if dif or aviso:
                print(f"D{d} {nome} <- {Path(f).name}: {dif} px diferentes; aviso {aviso}")
    print(len(itens), "arquivos conferidos;", ruins, "com perda")


if __name__ == "__main__":
    main()
