#!/usr/bin/env python3
"""Auditoria final do Disco 1: monta e imprime lotes de leitura JP × PT (somente leitura).

  lote_d1.py montar               -> _trabalho/fila_revisao.tsv (ordem: CONFIRMADA/SUSPEITA, sinais objetivos, variantes,
                                     amostra estratificada das VERIFICADA sem sinal), só unidades DENTRO do escopo de leitura
  lote_d1.py ler N [TAM]          -> imprime o lote N (TAM unidades, padrão 120) com 2 falas de contexto antes/depois
Escopo de leitura (critério do projeto, RELATORIO_GERAL §4 refinado na Fase 13): unidades FORA DO ESCOPO de 06/11 não entram
aqui; são triadas à parte (triagem_fora_d1.py).
Amostra: semente fixa 20261110; 4 % das VERIFICADA sem sinal de cada rota (prefixo de cena), mínimo 15 por rota.
"""
import collections
import csv
import random
import sys
from pathlib import Path

A = Path(__file__).resolve().parents[1]
T = A / "_trabalho"
csv.field_size_limit(10 ** 8)


def inv():
    return list(csv.DictReader(open(T / "inventario_d1.tsv", encoding="utf-8"), delimiter="\t"))


def montar():
    us = inv()
    var = {(r["cena"], r["idx"]) for r in csv.DictReader(open(T / "variantes_d1.tsv", encoding="utf-8"), delimiter="\t")}
    fila, vistos = [], set()

    def add(u, motivo):
        k = (u["cena"], u["idx"])
        if k not in vistos:
            vistos.add(k)
            fila.append({**{c: u[c] for c in ("cena", "idx")}, "motivo": motivo})
    dentro = [u for u in us if not u["estado_0611"].startswith("FORA")]
    for u in dentro:
        if u["estado_0611"].startswith(("CONFIRMADA", "SUSPEITA")):
            add(u, "CONFIRMADA/SUSPEITA de 06/11")
    for u in dentro:
        if u["n_sinais"] != "0":
            add(u, "sinal objetivo: " + u["sinais"][:120])
    for u in dentro:
        if (u["cena"], u["idx"]) in var:
            add(u, "variante (mesmo JP, PT diferente)")
    rnd = random.Random(20261110)
    por_rota = collections.defaultdict(list)
    for u in dentro:
        if (u["cena"], u["idx"]) not in vistos and u["estado_0611"] == "VERIFICADA":
            por_rota[u["cena"][:4]].append(u)
    for rota, lst in sorted(por_rota.items()):
        n = max(15, round(len(lst) * 0.04))
        for u in rnd.sample(lst, min(n, len(lst))):
            add(u, f"amostra aleatória da rota {rota} (VERIFICADA sem sinal)")
    ordem = {(u["cena"], u["idx"]): i for i, u in enumerate(us)}
    fila.sort(key=lambda f: (0 if f["motivo"].startswith("CONF") else 1, ordem[(f["cena"], f["idx"])]))
    with open(T / "fila_revisao.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["cena", "idx", "motivo"], delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(fila)
    print("fila:", len(fila), collections.Counter(f["motivo"].split(":")[0][:30] for f in fila))


def ler(n, tam=120, arq=None):
    us = inv()
    pos = {(u["cena"], u["idx"]): i for i, u in enumerate(us)}
    fila = list(csv.DictReader(open(arq or (T / "fila_revisao.tsv"), encoding="utf-8"), delimiter="\t"))
    lote = fila[(n - 1) * tam:n * tam]
    print(f"### lote {n}: {len(lote)} unidades (fila {(n - 1) * tam + 1}–{(n - 1) * tam + len(lote)} de {len(fila)})")
    for f in lote:
        i = pos[(f["cena"], f["idx"])]
        u = us[i]
        ctx = [us[j] for j in range(max(0, i - 1), i) if us[j]["cena"] == u["cena"]]
        print(f"== {u['cena']}@{u['idx']} [{u['locutor_jp'] or 'n'}] {f['motivo'][:28]}")
        for c in ctx:
            print(f"   < {c['locutor_jp'] or '-'}: {c['jp'][:35]} | {c['pt'][:45]}")
        print(f"   JP: {u['jp']}")
        print(f"   EN: {u['en'][:80]}")
        print(f"   PT: {u['pt']}")


if __name__ == "__main__":
    if sys.argv[1] == "montar":
        montar()
    else:
        # lote_d1.py ler N [TAM]  |  lote_d1.py romance N [TAM]  (fila triagem_fora/fila_romance.tsv)
        arq = A / "triagem_fora/fila_romance.tsv" if sys.argv[1] == "romance" else None
        ler(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 120, arq)
