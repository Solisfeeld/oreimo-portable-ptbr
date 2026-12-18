#!/usr/bin/env python3
"""AUDITORIA GRÁFICA (21/11) — PASSO 1b: as mesmas ocorrências GIM nas ISOs PT existentes (só leitura):
  entrega D1 (01/11), candidata D1 de 13/11 (D1_candidata_retomada) e F14 do D2 (10/11) — RES.DAT e first.dat lidos das ISOs.
Saída: dados/ocorrencias_pt_<rótulo>.tsv (mesmo formato de ocorrencias_d{n}.tsv) + PNGs no mesmo depósito dados/png/.
"""
import csv, gzip, hashlib, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from PIL import Image
ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent / "dados"
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(Path(__file__).parent))
import isofs  # noqa: E402
import enumerar as E  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
PT = {"entrega_d1": ("1", ROOT / "entrega/Oreimo_Disco1_PTBR.iso"), "cand13nov_d1": ("1", ROOT / "build/d1retomada/raiz/build/iso_teste/D1_candidata_retomada.iso"),
      "f14_d2": ("2", ROOT / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso")}


def main():
    cache = {}
    for rot, (d, iso) in PT.items():
        linhas = []
        for arq, cam in (("RES.DAT", "/PSP_GAME/INSDIR/RES.DAT"), ("first.dat", "/PSP_GAME/USRDIR/first.dat")):
            folhas, outras, erros = [], __import__("collections").Counter(), []
            E.walk(isofs.read_file(str(iso), cam), "", folhas, outras, erros)
            for p, nm, raw in folhas:
                hb = hashlib.md5(raw).hexdigest()
                if hb not in cache:
                    with gim2png(raw, SimpleNamespace(verbose=False)) as im:
                        a = np.array(im.convert("RGBA"))
                    h = E.px_hash(a); cache[hb] = (h, a.shape[1], a.shape[0])
                    if not (OUT / "png" / f"{h}.png").exists():
                        Image.fromarray(a, "RGBA").save(OUT / "png" / f"{h}.png")
                h, w, hh = cache[hb]
                linhas.append(dict(disco=d, versao=rot, arquivo=arq, caminho=p, nome=nm, md5_gim=hb, px=h, w=w, h=hh))
            print(rot, arq, len(folhas), "GIM", "erros", len(erros))
        with open(OUT / f"ocorrencias_pt_{rot}.tsv", "w", encoding="utf-8", newline="") as fo:
            w = csv.DictWriter(fo, fieldnames=list(linhas[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(linhas)


if __name__ == "__main__":
    main()
