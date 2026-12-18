#!/usr/bin/env python3
"""Fase 13: imprime um lote de leitura (escopo COMPLETA), na ordem das cenas, com os sinais objetivos de cada unidade.
uso: lote.py N   (lotes de 110 unidades; N começa em 1). Registra a composição em _trabalho/lotes/LNN_composicao.tsv."""
import csv
import sys
from pathlib import Path

F13 = Path(__file__).resolve().parents[1]
TAM = 110
csv.field_size_limit(10 ** 8)
NOME = {}
for p in ("/home/mike/Documentos/Oreimo/traducao/nomes.tsv", "/home/mike/Documentos/Oreimo/traducao/disco2/nomes.tsv"):
    for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"):
        NOME[r["jp"]] = r["pt"]


def main():
    n = int(sys.argv[1])
    base = [r for r in csv.DictReader(open(F13 / "_trabalho/base_2610.tsv", encoding="utf-8"), delimiter="\t")
            if r["escopo"] == "COMPLETA"]
    ver = {(r["cena"], r["idx"]): r for r in csv.DictReader(open(F13 / "_trabalho/verificacoes_2610.tsv", encoding="utf-8"),
                                                              delimiter="\t")}
    lote = base[(n - 1) * TAM:n * TAM]
    (F13 / "_trabalho/lotes").mkdir(exist_ok=True)
    with open(F13 / f"_trabalho/lotes/L{n:02d}_composicao.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["lote", "cena", "idx"])
        for r in lote:
            w.writerow([f"L{n:02d}", r["cena"], r["idx"]])
    print(f"L{n:02d}: {len(lote)} unidades (de {len(base)}; {(len(base) + TAM - 1) // TAM} lotes)")
    cena = None
    for r in lote:
        if r["cena"] != cena:
            cena = r["cena"]
            print(f"## {cena}")
        loc = NOME.get(r["locutor_jp"], r["locutor_jp"]) or ("título" if r["tipo"] == "titulo" else "narr")
        s = ver[(r["cena"], r["idx"])]["sinais_de_atencao"]
        print(f"@{r['idx']} [{loc}] {r['jp']}\n   → {r['pt']}" + (f"\n   EN: {r['en']}\n   ⚑ {s}" if s else ""))


if __name__ == "__main__":
    main()
