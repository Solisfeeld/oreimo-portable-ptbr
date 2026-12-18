#!/usr/bin/env python3
"""Retomada 13/11: compara arquivo a arquivo duas ISOs (somente leitura) e, no RES.DAT, as entradas internas.
  comparar_isos.py <ISO A> <ISO B>
"""
import hashlib, sys
from pathlib import Path
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import isofs, oreimo_script as osc  # noqa: E402


def main(a, b):
    ea, eb = list(isofs.entries(a)), list(isofs.entries(b))
    na = {x.path for x in ea if not x.is_dir}
    nb = {x.path for x in eb if not x.is_dir}
    print("só em A:", sorted(na - nb)); print("só em B:", sorted(nb - na))
    dif = []
    for n in sorted(na & nb):
        try:
            da, db = isofs.read_file(a, n), isofs.read_file(b, n)
        except Exception as e:  # diretórios
            continue
        if da != db:
            dif.append((n, len(da), len(db)))
    print("arquivos diferentes:", dif)
    if any(n.endswith("RES.DAT") for n, *_ in dif):
        ra, rb = osc.ResDat(isofs.read_file(a, "/PSP_GAME/INSDIR/RES.DAT")), osc.ResDat(isofs.read_file(b, "/PSP_GAME/INSDIR/RES.DAT"))
        cen = [s for s in ra.scene_names() if ra.obj(s) != rb.obj(s)]
        print("cenas (OBJ) diferentes:", len(cen), cen)


if __name__ == "__main__":
    main(*sys.argv[1:3])
