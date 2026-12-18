#!/usr/bin/env python3
"""Extrai texturas GIM (por regex de caminho) de vários RES.DAT/first.dat e grava PNG RGBA + índice TSV.

Só leitura das fontes. Uso:
  build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/extrair_texturas.py SAIDA REGEX \
      rotulo=caminho_RES_ou_first [rotulo=caminho ...]
Cada rótulo vira uma subpasta de SAIDA. O TSV `indice.tsv` lista rótulo, caminho interno, formato GIM, tamanho, md5 do GIM, md5 do PNG.
"""
import hashlib
import io
import re
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
from imagens import percorrer  # noqa: E402
from oreimo_core.scene_images import peek_format  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402


def main():
    saida, padrao, fontes = Path(sys.argv[1]), re.compile(sys.argv[2]), sys.argv[3:]
    saida.mkdir(parents=True, exist_ok=True)
    linhas = []
    for f in fontes:
        rot, caminho = f.split("=", 1)
        blob = Path(caminho).read_bytes()
        for interno, gim in percorrer(blob):
            if not padrao.search(interno):
                continue
            with gim2png(gim, SimpleNamespace(verbose=False)) as im:
                im = im.convert("RGBA")
                b = io.BytesIO()
                im.save(b, format="PNG")
            destino = saida / rot / (interno.replace("/", "__") + ".png")
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_bytes(b.getvalue())
            linhas.append((rot, interno, str(peek_format(gim)), f"{im.width}x{im.height}",
                           hashlib.md5(gim).hexdigest(), hashlib.md5(im.tobytes()).hexdigest()))
    with open(saida / "indice.tsv", "a", encoding="utf-8") as t:
        for l in linhas:
            t.write("\t".join(l) + "\n")
    print(len(linhas), "texturas")


if __name__ == "__main__":
    main()
