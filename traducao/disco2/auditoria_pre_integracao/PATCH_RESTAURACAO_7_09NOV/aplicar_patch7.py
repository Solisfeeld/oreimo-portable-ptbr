#!/usr/bin/env python3
"""Aplica o patch de restauração das 7 falas truncadas do Disco 2 a uma pasta de cenas.

Por padrão só SIMULA. Grava apenas com --aplicar.
Recusa a pasta oficial (traducao/disco2/cenas) sem --oficial-autorizado (exige autorização explícita do Mike).
Confere o SHA-256 de cada arquivo antes (tem de ser o estado auditado) e depois (tem de ser o da cópia restaurada).
Não toca em nenhum outro arquivo.

    python3 aplicar_patch7.py --destino /caminho/para/copia/das/cenas            # simulação
    python3 aplicar_patch7.py --destino /caminho/para/copia/das/cenas --aplicar
"""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
OFICIAL = Path("/home/mike/Documentos/Oreimo/traducao/disco2/cenas").resolve()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--destino", required=True, type=Path)
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--oficial-autorizado", action="store_true")
    a = ap.parse_args()
    dest = a.destino.resolve()
    if dest == OFICIAL and not a.oficial_autorizado:
        sys.exit("RECUSADO: destino é a pasta oficial de cenas; só com --oficial-autorizado após autorização do Mike")
    with open(AQUI / "SHA256_CENAS_ANTES_DEPOIS.tsv", encoding="utf-8") as f:
        tab = list(csv.DictReader(f, delimiter="\t"))
    erros = []
    for r in tab:
        alvo = dest / f"{r['cena']}.txt"
        novo = AQUI / "cenas_restauradas" / f"{r['cena']}.txt"
        if sha(novo) != r["sha256_depois_do_patch"]:
            erros.append(f"{r['cena']}: arquivo do patch corrompido")
        elif not alvo.exists():
            erros.append(f"{r['cena']}: não existe em {dest}")
        elif sha(alvo) == r["sha256_depois_do_patch"]:
            print(f"{r['cena']}: já restaurado")
        elif sha(alvo) != r["sha256_oficial_esperado_antes"]:
            erros.append(f"{r['cena']}: SHA-256 diferente do estado auditado — o arquivo mudou; não aplico")
        else:
            print(f"{r['cena']}: OK para aplicar ({r['indices']})")
    if erros:
        sys.exit("NADA APLICADO:\n  " + "\n  ".join(erros))
    if not a.aplicar:
        print("simulação: nada gravado (use --aplicar)")
        return
    for r in tab:
        alvo = dest / f"{r['cena']}.txt"
        if sha(alvo) != r["sha256_depois_do_patch"]:
            alvo.write_bytes((AQUI / "cenas_restauradas" / f"{r['cena']}.txt").read_bytes())
        assert sha(alvo) == r["sha256_depois_do_patch"], r["cena"]
    print(f"aplicado em {dest}: {len(tab)} arquivos, 7 unidades")


if __name__ == "__main__":
    main()
