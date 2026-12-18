#!/usr/bin/env python3
"""Retomada 13/11 — leitura JP × PT das 2.748 unidades ROMANCE do Disco 1 que nenhuma auditoria anterior leu (somente leitura).

  lote_romance.py montar          -> _trabalho/fila_romance_restante.tsv (ordem do inventário de 10/11)
  lote_romance.py ler N [TAM]     -> imprime o lote N (padrão 200) agrupado por cena; uma fala de contexto antes de cada trecho
                                     não contíguo; EN só quando a unidade tem sinal objetivo do inventário
Fonte: ../disco1/auditoria_final_integridade/{_trabalho/inventario_d1.tsv, triagem_fora/classificacao_fora.tsv,
triagem_fora/fila_romance.tsv}. Nada é gravado fora de RETOMADA_13NOV/_trabalho.
"""
import csv, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]
F = A.parent / "disco1/auditoria_final_integridade"
T = A / "_trabalho"
csv.field_size_limit(10 ** 8)


def inv():
    return list(csv.DictReader(open(F / "_trabalho/inventario_d1.tsv", encoding="utf-8"), delimiter="\t"))


def montar():
    lidas = {(r["cena"], r["idx"]) for r in csv.DictReader(open(F / "triagem_fora/fila_romance.tsv", encoding="utf-8"), delimiter="\t")}
    rom = {(r["cena"], r["idx"]) for r in csv.DictReader(open(F / "triagem_fora/classificacao_fora.tsv", encoding="utf-8"), delimiter="\t")
           if r["classe"] == "ROMANCE"}
    fila = [u for u in inv() if (u["cena"], u["idx"]) in rom - lidas]
    with open(T / "fila_romance_restante.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow(["cena", "idx"])
        for u in fila: w.writerow([u["cena"], u["idx"]])
    print("fila:", len(fila))


def ler(n, tam=200):
    us = inv()
    pos = {(u["cena"], u["idx"]): i for i, u in enumerate(us)}
    fila = list(csv.DictReader(open(T / "fila_romance_restante.tsv", encoding="utf-8"), delimiter="\t"))
    lote = fila[(n - 1) * tam:n * tam]
    print(f"### lote {n}: {len(lote)} (fila {(n-1)*tam+1}-{(n-1)*tam+len(lote)} de {len(fila)})")
    ant = None
    for f in lote:
        i = pos[(f["cena"], f["idx"])]
        u = us[i]
        if ant is None or ant != i - 1:
            print(f"== {u['cena']}")
            if i > 0 and us[i - 1]["cena"] == u["cena"]:
                c = us[i - 1]
                print(f"  <{c['idx']} {c['locutor_jp'] or '-'}: {c['jp'][:60]} | {c['pt'][:70]}")
        lj = u["locutor_jp"] or "-"
        print(f"@{u['idx']} {lj}: {u['jp']}\n   PT: {u['pt']}")
        if u["n_sinais"] != "0":
            print(f"   EN: {u['en'][:110]}\n   !! {u['sinais'][:110]}")
        ant = i


if __name__ == "__main__":
    if sys.argv[1] == "montar":
        montar()
    else:
        ler(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 200)
