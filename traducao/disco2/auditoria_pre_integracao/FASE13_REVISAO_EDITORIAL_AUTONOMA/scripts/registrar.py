#!/usr/bin/env python3
"""Fase 13: registra achados de um lote de leitura. Uso: python3 registrar.py LNN <<< 'cena|idx|resultado|nota|pt_proposto' (uma por linha)
resultado: CORRECAO | NOTA | DUVIDA | FORA_DO_ESCOPO_NA_LEITURA"""
import csv, sys
from pathlib import Path
F13 = Path(__file__).resolve().parents[1]
lote = sys.argv[1]
linhas = [l.rstrip("\n").split("|") for l in sys.stdin if l.strip()]
with open(F13 / "_trabalho/lotes/achados.tsv", "a", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    for l in linhas:
        assert len(l) == 5 and l[2] in ("CORRECAO", "NOTA", "DUVIDA", "FORA_DO_ESCOPO_NA_LEITURA"), l
        w.writerow([lote] + l)
(F13 / f"_trabalho/lotes/{lote}_status.txt").write_text(f"{lote} lido: {len(linhas)} achado(s)\n", encoding="utf-8")
print(lote, len(linhas), "achado(s)")
