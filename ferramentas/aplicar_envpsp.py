#!/usr/bin/env python3
"""Aplica PT ao envpsp.tsv de um disco a partir de um lote Python: E = {token: "PT"}, opcional N = {token: "nota"}.

    python3 ferramentas/aplicar_envpsp.py --disco 2 lote.py

Descrições (JP com "_" e sem "＿"): se o PT vier sem "_", é quebrado aqui com a medição real da fonte, no limite
usado na Lista O.R.E. do Disco 1 (≤560 unidades por linha, ≤7 linhas); estouro é relatado. Com "_" ou "＿" no PT,
o texto é gravado como veio. Só grava o token se o JP do TSV existir (a chave é o número do token).
"""
import argparse
import csv
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402
import quebra  # noqa: E402

LARG, LINHAS = 560, 7


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--disco", required=True)
    ap.add_argument("lote")
    a = ap.parse_args()
    if a.disco == "1":
        raise SystemExit("o Disco 1 é aprovado: este aplicador só grava em discos em andamento")
    d = runpy.run_path(a.lote)
    E, N = d["E"], d.get("N", {})
    tsv = ROOT / "traducao" / f"disco{a.disco}" / "sistema" / "envpsp.tsv"
    R = list(csv.DictReader(open(tsv, encoding="utf-8"), delimiter="\t"))
    lay = quebra.Layout(construir.width, LARG)
    por_tok = {int(r["token"]): r for r in R}
    estouros, feitos = [], 0
    for tok, pt in E.items():
        r = por_tok.get(int(tok))
        if r is None:
            raise KeyError(f"token {tok} não existe no {tsv.name}")
        if "_" in r["jp"] and "＿" not in r["jp"] and "_" not in pt and "＿" not in pt:
            linhas = lay.lines(pt.split(" "), False)
            if len(linhas) > LINHAS or max(construir.width(x, False) for x in linhas) > LARG:
                estouros.append((tok, len(linhas)))
            pt = "_".join(linhas)
        r["pt"] = pt.replace("\n", "\\n")
        if int(tok) in N:
            r["nt"] = N[int(tok)]
        feitos += 1
    with open(tsv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(R[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(R)
    print(f"{feitos} strings gravadas em {tsv}; estouros (>{LINHAS} linhas ou >{LARG}): {estouros}")


if __name__ == "__main__":
    main()
