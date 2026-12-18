"""Auxiliar dos lotes da rota Manami: devolve as unidades ainda NÃO EXAMINADAS de uma cena, exceto as neutras listadas
(que o lote marca como VERIFICADAS). Só lê o registro; não grava nada."""
import csv
from pathlib import Path

REG = Path(__file__).resolve().parent.parent / "registro_auditoria.tsv"


def restantes(cena, neutras):
    with open(REG, encoding="utf-8") as f:
        return [int(r["idx"]) for r in csv.DictReader(f, delimiter="\t")
                if r["cena"] == cena and r["estado"] == "NÃO EXAMINADA" and int(r["idx"]) not in neutras]
