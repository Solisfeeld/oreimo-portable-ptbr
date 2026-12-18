#!/usr/bin/env python3
"""T-8 (17/12/2026): medidas reais das 5 páginas da redação revisada (capturas software 1× da ISO v2), com a mesma máscara e os mesmos
critérios de t8_medir_dicas_17dez.py (tinta = |captura − SEM TEXTO| > 48; figura x 296–423, y 40–167; rodapé y ≥ 244).
SEM TEXTO: s16 (D1) e s15 (D2). Também compara o rodapé y 244–253 com o ANTES (s16/s15). Saída: cinco_paginas_17dez/MEDIDAS_V2.tsv"""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t8_medir_dicas_17dez as M  # noqa: E402

V = ROOT / "testes/visuais/T8_17dez"
SEM = {"1": V / "s16_D1_ANTES_estavel_sw1x/capturas", "2": V / "s15_D2_ANTES_estavel_sw1x/capturas"}
V2 = {"1": V / "s18_D1_v2_sw1x/capturas", "2": V / "s19_D2_v2_sw1x/capturas"}
PAGS = [("1", "No05_p1"), ("2", "No08_p1"), ("2", "No08_p2"), ("2", "No09_p1"), ("2", "No34_p2")]
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_CORRECAO_COMPLETA_17DEZ/cinco_paginas_17dez/MEDIDAS_V2.tsv"


def main():
    linhas = []
    for d, p in PAGS:
        cap = V2[d] / f"V2_D{d}_{p}_a.png"
        m = M.mascara(cap, SEM[d] / f"SEMTEXTO_D{d}_{p}_a.png")
        r = M.medir(m)
        lado = [f for f in r["faixas"] if f[0] < 168]
        a = np.asarray(Image.open(cap).convert("RGB"), dtype=np.int16)[244:254]
        b = np.asarray(Image.open(SEM[d] / f"ANTES_D{d}_{p}_a.png").convert("RGB"), dtype=np.int16)[244:254]
        linhas.append([f"D{d}_{p}", r["icone"], r["rodape"], max(f[2] for f in lado), max(f[1] for f in r["faixas"]),
                       int((np.abs(a - b).max(axis=2) > M.LIMIAR).sum()), len(r["faixas"]), r["faixas"]])
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pagina", "tinta_na_figura_px", "faixas_no_rodape", "x_max_ao_lado_da_figura", "ultima_tinta_y",
                    "y244_253_dif_vs_ANTES_px", "n_faixas", "faixas_y0_y1_xmax"])
        w.writerows(linhas)
    for ln in linhas:
        print(ln[:7])


if __name__ == "__main__":
    main()
