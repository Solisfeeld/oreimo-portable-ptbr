#!/usr/bin/env python3
"""T-8 (17/12/2026) — medidas reais da v3 (revisão linguística) nas capturas software 1× (s25 D1, s26 D2), mesmos critérios de
t8_medir_dicas_17dez.py (tinta = |captura − SEM TEXTO| > 48; figura x 296–423, y 40–167; rodapé y ≥ 244; SEM TEXTO s16/s15).

* páginas ALTERADAS (tokens de REVISAO_LINGUISTICA_17DEZ.tsv) e páginas cujo TÍTULO mudou: tinta na figura, faixas no rodapé, x máximo
  das linhas ao lado da figura (y < 168), última tinta, rodapé y 244–253 × ANTES, x máximo do título (faixas com y0 < 100);
* páginas NÃO alteradas das mesmas entradas (regressão): captura v3 × captura v2 (D1: s17, exceto No05 = s18; D2: s19 nas entradas
  08–34, s14 nas demais) na área da página (x 40–440, y 30–243), pixels com diferença > 48 — esperado 0 (salvo o piscar do fundo).
Saída: T8_REVISAO_LINGUISTICA_17DEZ/MEDIDAS_V3.tsv e REGRESSAO_PAGINAS_IGUAIS_V3.tsv.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import t8_medir_dicas_17dez as M  # noqa: E402

V = ROOT / "testes/visuais/T8_17dez"
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_REVISAO_LINGUISTICA_17DEZ"
SEM = {1: V / "s16_D1_ANTES_estavel_sw1x/capturas", 2: V / "s15_D2_ANTES_estavel_sw1x/capturas"}
V3 = {1: V / "s25_D1_v3_revisao_sw1x/capturas", 2: V / "s26_D2_v3_revisao_sw1x/capturas"}
# D2 No. 50: o título 2753 voltou ao da v2 (a figura ORN149 é a arte "PODRE", aprovada); ISO v3 do D2 reconstruída e só o No. 50
# recapturado (s27); as capturas da s26 do No. 50 ficaram com o prefixo OBSOLETA_ (as demais valem: o envpsp só difere no título 2753)
V3_EXTRA = {(2, 50): V / "s27_D2_v3_No50_sw1x/capturas"}


def cap3(d, no, nome):
    return V3_EXTRA.get((d, no), V3[d]) / f"V3_{nome}_a.png"


def v2(d, no, pg):
    if d == 1:
        return (V / "s18_D1_v2_sw1x/capturas" / f"V2_D1_No05_p{pg}_a.png") if no == 5 else \
            (V / "s17_D1_DEPOIS_estavel_sw1x/capturas" / f"DEPOIS_D1_No{no:02d}_p{pg}_a.png")
    return (V / "s19_D2_v2_sw1x/capturas" / f"V2_D2_No{no:02d}_p{pg}_a.png") if 8 <= no <= 34 else \
        (V / "s14_D2_DEPOIS_teste_sw1x/capturas" / f"DEPOIS_D2_No{no:02d}_p{pg}_a.png")


def img(p):
    return np.asarray(Image.open(p).convert("RGB"), dtype=np.int16)


def main():
    mat = json.load(open(SAI / "MATERIAL_REVISAO.json", encoding="utf-8"))
    rev = list(csv.DictReader(open(SAI / "REVISAO_LINGUISTICA_17DEZ.tsv", encoding="utf-8"), delimiter="\t"))
    alt = {(int(r["disco"]), r["token"]) for r in rev}
    med, reg = [], []
    for e in mat:
        d, no = e["disco"], e["no"]
        tit_mudou = (d, str(e["token"])) in alt
        pags_alt = [(d, str(p["token"])) in alt for p in e["paginas"]]
        if not (tit_mudou or any(pags_alt)):
            continue
        for k, (p, mudou) in enumerate(zip(e["paginas"], pags_alt), 1):
            nome = f"D{d}_No{no:02d}_p{k}"
            cap = cap3(d, no, nome)
            if mudou or tit_mudou:
                r = M.medir(M.mascara(cap, SEM[d] / f"SEMTEXTO_{nome}_a.png"))
                fx = r["faixas"]
                tit = [f for f in fx if f[0] < 100 and f[0] < (fx[0][0] + 40)][:2 if d == 1 and no in (6, 8, 18, 46, 64) else 1]
                desc = [f for f in fx if f not in tit]
                lado = [f for f in desc if f[0] < 168]
                a, b = img(cap)[244:254], img(SEM[d] / f"ANTES_{nome}_a.png")[244:254]
                med.append([nome, p["token"], "página" if mudou else "só título", r["icone"], r["rodape"],
                            max((f[2] for f in lado), default=0), max(f[1] for f in fx), int((np.abs(a - b).max(axis=2) > M.LIMIAR).sum()),
                            max(f[2] for f in tit), len(fx), fx])
            else:
                dif = int((np.abs(img(cap)[30:244, 40:440] - img(v2(d, no, k))[30:244, 40:440]).max(axis=2) > M.LIMIAR).sum())
                reg.append([nome, p["token"], str(v2(d, no, k).relative_to(ROOT)), dif])
    with open(SAI / "MEDIDAS_V3.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pagina", "token", "alteracao", "tinta_na_figura_px", "faixas_no_rodape", "x_max_ao_lado_da_figura", "ultima_tinta_y",
                    "y244_253_dif_vs_ANTES_px", "x_max_titulo", "n_faixas", "faixas_y0_y1_xmax"])
        w.writerows(med)
    with open(SAI / "REGRESSAO_PAGINAS_IGUAIS_V3.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pagina", "token", "referencia_v2", "dif_px_area_da_pagina"])
        w.writerows(reg)
    ruins = [m for m in med if m[3] or m[4] or m[5] > 294 or m[6] > 243 or m[7] or m[8] > 292]
    print(json.dumps({"medidas": len(med), "fora_do_padrao": [m[:9] for m in ruins],
                      "x_max_lado": max(m[5] for m in med), "ultima_tinta_max": max(m[6] for m in med),
                      "titulo_x_max": max(m[8] for m in med),
                      "regressao_paginas": len(reg), "regressao_dif": [r for r in reg if r[3]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
