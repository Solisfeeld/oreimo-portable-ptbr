#!/usr/bin/env python3
"""Auditoria final do Disco 1: registra o resultado da leitura de um lote (Claude, revisão automatizada — não humana).

  registrar_d1.py N achados.py      achados.py define ACHADOS = {"CENA@IDX": (resultado, pt_proposto_ou_"", fundamento)}
resultado: CORRECAO (erro real; pt_proposto obrigatório) | NOTA (sem mudança; observação) | SEM DIVERGENCIA
Toda unidade do lote N (fila_revisao.tsv, 120 por lote) recebe uma linha em _trabalho/lotes/registro.tsv: as que não estão em
ACHADOS ficam SEM DIVERGENCIA (lidas JP × PT com o contexto impresso por lote_d1.py ler N). Regravar um lote substitui as
linhas dele.
"""
import csv
import runpy
import sys
from pathlib import Path

A = Path(__file__).resolve().parents[1]
T = A / "_trabalho"
TAM = 120


def main():
    global TAM
    n = int(sys.argv[1])
    ach = runpy.run_path(sys.argv[2])["ACHADOS"]
    rom = len(sys.argv) > 3 and sys.argv[3] == "romance"   # fila de ROMANCE da triagem FORA DO ESCOPO (115 por lote)
    TAM = 115 if rom else 120
    arq_fila = A / "triagem_fora/fila_romance.tsv" if rom else T / "fila_revisao.tsv"
    fila = list(csv.DictReader(open(arq_fila, encoding="utf-8"), delimiter="\t"))
    lote = fila[(n - 1) * TAM:n * TAM]
    chaves = {f"{f['cena']}@{f['idx']}" for f in lote}
    fora = set(ach) - chaves
    assert not fora, f"achados fora do lote: {fora}"
    for k, (res, pt, fund) in ach.items():
        assert res in ("CORRECAO", "NOTA", "SEM DIVERGENCIA"), k
        assert res != "CORRECAO" or pt, k
    reg = A / "triagem_fora/registro_romance.tsv" if rom else T / "lotes/registro.tsv"
    reg.parent.mkdir(exist_ok=True)
    antigas = []
    if reg.exists():
        antigas = [r for r in csv.DictReader(open(reg, encoding="utf-8"), delimiter="\t") if r["lote"] != str(n)]
    novas = []
    for f in lote:
        k = f"{f['cena']}@{f['idx']}"
        res, pt, fund = ach.get(k, ("SEM DIVERGENCIA", "", "lido JP × PT com contexto; sentido, sujeito, negação/pergunta, "
                                                           "registro e termos conferidos"))
        novas.append({"lote": str(n), "cena": f["cena"], "idx": f["idx"], "motivo_da_leitura": f["motivo"],
                      "resultado": res, "pt_proposto": pt, "fundamento": fund, "revisor": "Claude (IA) — não humano"})
    with open(reg, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(novas[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(antigas + novas, key=lambda r: (int(r["lote"]), r["cena"], int(r["idx"]))))
    (reg.parent / (f"achados_r{n:02d}.py" if rom else f"achados_{n:02d}.py")).write_text(Path(sys.argv[2]).read_text(encoding="utf-8"), encoding="utf-8")
    from collections import Counter
    print(f"lote {n}: {len(novas)} unidades;", Counter(r["resultado"] for r in novas))


if __name__ == "__main__":
    main()
