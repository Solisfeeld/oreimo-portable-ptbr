#!/usr/bin/env python3
"""Etapa gráfica (13/11) — ISO de TESTE com texturas corrigidas (só teste; nunca entrega).

  iso_teste_texturas.py <ISO base> <saida.iso> NOME.gim=arquivo.png [NOME2.gim=arq2.png ...] [--frases ARQ --cena CENA]

Codifica cada PNG no formato da textura JP correspondente (P8, como o construtor: imagens_pt._formatos + encode_to_gim)
e troca TODAS as entradas com esse nome (cópias globais e por cena). Confere que cada GIM gravado decodifica igual ao PNG
(sem requantização: os PNGs corrigidos já estão na paleta). A ISO base não muda.
"""
import argparse
import io
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image

P = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(P / "ferramentas"))
import imagens_pt  # noqa: E402
import isofs  # noqa: E402
from oreimo_core import iso_grow, seekmap  # noqa: E402
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base"); ap.add_argument("saida"); ap.add_argument("trocas", nargs="+")
    ap.add_argument("--disco", default="1")
    a = ap.parse_args()
    saida = Path(a.saida)
    assert not saida.exists() and "entrega" not in str(saida.resolve())
    res = isofs.read_file(a.base, "/PSP_GAME/INSDIR/RES.DAT")
    first = isofs.read_file(a.base, "/PSP_GAME/USRDIR/first.dat")
    res_jp = (P / f"build/extraido/disco{a.disco}_jp/RES.DAT").read_bytes()
    pngs = dict(t.split("=", 1) for t in a.trocas)
    fmt = imagens_pt._formatos(res_jp, set(pngs))
    novos = {}
    for nome, f in pngs.items():
        gim, aviso = encode_to_gim(Path(f).read_bytes(), fmt[nome])
        with gim2png(gim, SimpleNamespace(verbose=False)) as im:
            dec = np.array(im.convert("RGBA"))
        orig = np.array(Image.open(f).convert("RGBA"))
        vis = lambda x: np.where(x[..., 3:] == 0, 0, x)        # RGB de pixel 100 % transparente não conta
        dif = int((vis(dec) != vis(orig)).any(2).sum())
        print(f"{nome}: formato {fmt[nome]}, aviso de quantização {bool(aviso)}, pixels ≠ PNG após decodificar: {dif}")
        novos[nome] = gim
    rep = []
    novo = imagens_pt._trocar(res, novos, "", rep)
    print("entradas trocadas:", len(rep))
    arqs = {"/PSP_GAME/INSDIR/RES.DAT": novo, "/PSP_GAME/USRDIR/first.dat": seekmap.update_for(novo, first)}
    iso_grow.write_files_into_iso(a.base, arqs, str(saida))
    assert isofs.read_file(str(saida), "/PSP_GAME/INSDIR/RES.DAT") == novo
    print("ISO:", saida)


if __name__ == "__main__":
    main()
