#!/usr/bin/env python3
"""Cobertura das capturas por caixa dos Cenários extras (_JDAI) do D2 (11/12/2026).

Uso: d2_jdai_cobertura_11dez.py PASTA_CAPTURAS SAIDA.tsv [ISO]
Para cada _JDAI: falas (bloco tipo 100 do OBJ PT da ISO; padrão = EXP do D2) × capturas f_<cena>_<bloco>_a.png do piloto
(`shot_falas`). _JDAI_0003A: a variante (5–278 se sis[5] != 1; 279–552 se = 1) é deduzida das capturas. Grava a lista completa
de faltas no TSV e imprime o resumo.
"""
import glob
import re
import sys
from pathlib import Path

import rotas_estatico_08dez as R

sys.path.insert(0, str(R.ROOT / "ferramentas"))
import isofs  # noqa: E402

CENAS = ["_JDAI_0000A", "_JDAI_0001A", "_JDAI_0002A", "_JDAI_0003A", "_JDAI_0004A", "_JDAI_0006A", "_JDAI_0007A"]


def main():
    pasta, saida = Path(sys.argv[1]), Path(sys.argv[2])
    iso = sys.argv[3] if len(sys.argv) > 3 else str(R.ROOT / "build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso")
    rp = R.osc.ResDat(isofs.read_file(iso, "/PSP_GAME/INSDIR/RES.DAT"))
    cp = R.decodificar(rp, R.script_names(isofs.read_file(iso, "/PSP_GAME/USRDIR/first.dat")))
    linhas = ["cena\tvariante\tfalas\tcapturadas\tfaltam\tblocos_faltando"]
    tot_f = tot_c = 0
    for c in CENAS:
        bl = cp[c]
        cap = {int(re.search(r"_(\d{4})_a\.png$", f).group(1)) for f in glob.glob(str(pasta / f"f_{c}_*_a.png"))}
        rng, var = range(len(bl)), "única"
        if c == "_JDAI_0003A":
            v2 = any(b >= 279 for b in cap)
            rng, var = (range(279, len(bl)), "2 (279–552, sis[5]=1)") if v2 else (range(0, 279), "1 (5–278, sis[5]≠1)")
        falas = [i for i in rng if bl[i][0] == 100]
        falt = [i for i in falas if i not in cap]
        tot_f += len(falas)
        tot_c += len(falas) - len(falt)
        linhas.append(f"{c}\t{var}\t{len(falas)}\t{len(falas) - len(falt)}\t{len(falt)}\t{' '.join(map(str, falt))}")
    linhas.append(f"# total\t\t{tot_f}\t{tot_c}\t{tot_f - tot_c}\t")
    saida.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(l[:160] for l in linhas))


if __name__ == "__main__":
    main()
