#!/usr/bin/env python3
"""Etapa gráfica (lote 8): lê uma textura do RES.DAT JP de um disco pelo caminho/nome (só leitura) → PIL RGBA.

  from textura_jp import textura   ;  textura(2, "image_block/game_sharing/bd_gbg.gim")
  build/venv/bin/python textura_jp.py DISCO CAMINHO SAIDA.png
"""
import gzip
import sys
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

from PIL import Image

P = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(P / "ferramentas"))
import imagens_pt  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402


@lru_cache(maxsize=2)
def _indice(disco):
    blob = (P / f"build/extraido/disco{disco}_jp/RES.DAT").read_bytes()
    out = {}

    def walk(b, c):
        for x in imagens_pt.gpda.parse_gpda(b):
            d = b[x.data_offset:x.data_offset + x.data_size]
            n = x.name.strip()
            cc = f"{c}/{n}" if c else n
            if d[:4] == b"GPDA":
                walk(d, cc)
            else:
                out.setdefault(cc, d)
    walk(blob, "")
    return out


def textura(disco, caminho):
    idx = _indice(disco)
    chave = caminho if caminho in idx else next(k for k in idx if k.endswith("/" + caminho))
    d = idx[chave]
    if d[:2] == b"\x1f\x8b":
        d = gzip.decompress(d)
    with gim2png(d, SimpleNamespace(verbose=False)) as im:
        return im.convert("RGBA").copy()


if __name__ == "__main__":
    textura(int(sys.argv[1]), sys.argv[2]).save(sys.argv[3])
