#!/usr/bin/env python3
"""Aplica as correções comprovadas (resultado CORRECAO dos registros) às CÓPIAS das cenas numa raiz isolada.

  aplicar_correcoes_d1.py <raiz_isolada>
Troca condicional: só substitui a linha PT: do bloco @idx se ela for exatamente o PT antigo (inventário de 10/11).
Nunca toca traducao/ do projeto oficial (recusa se a raiz for o próprio projeto). Gera CANDIDATA_DISCO1/correcoes_aplicadas.tsv.
"""
import csv, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]
P = A.parents[2]
csv.field_size_limit(10 ** 8)


def main(raiz):
    raiz = Path(raiz).resolve()
    assert raiz != P.resolve() and (raiz / "traducao/disco1/cenas").is_dir(), "raiz inválida (precisa ser cópia isolada)"
    inv = {(u["cena"], u["idx"]): u for u in csv.DictReader(open(A / "_trabalho/inventario_d1.tsv", encoding="utf-8"), delimiter="\t")}
    corr = []
    for f, origem in ((A / "_trabalho/lotes/registro.tsv", "fila geral"), (A / "triagem_fora/registro_romance.tsv", "triagem ROMANCE")):
        corr += [dict(r, origem=origem) for r in csv.DictReader(open(f, encoding="utf-8"), delimiter="\t") if r["resultado"] == "CORRECAO"]
    out = []
    for r in corr:
        arq = raiz / "traducao/disco1/cenas" / f"{r['cena']}.txt"
        ls = arq.read_text(encoding="utf-8").split("\n")
        ini = next(i for i, l in enumerate(ls) if l.startswith(f"@{r['idx']} "))
        j = next(i for i in range(ini + 1, len(ls)) if ls[i].startswith("PT: ") or ls[i].startswith("@"))
        antigo = inv[(r["cena"], r["idx"])]["pt"]
        assert ls[j].startswith("PT: "), (r["cena"], r["idx"])
        if ls[j][4:] == antigo:
            ls[j] = "PT: " + r["pt_proposto"]
            arq.write_text("\n".join(ls), encoding="utf-8")
            est = "APLICADA"
        elif ls[j][4:] == r["pt_proposto"]:
            est = "JÁ APLICADA"
        else:
            est = "RECUSADA (PT atual difere do PT antigo)"
        out.append({"cena": r["cena"], "idx": r["idx"], "origem": r["origem"], "lote": r["lote"], "pt_antigo": antigo,
                    "pt_novo": r["pt_proposto"], "fundamento": r["fundamento"], "estado": est})
        print(est, r["cena"], r["idx"])
    with open(A / "CANDIDATA_DISCO1/correcoes_aplicadas.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main(sys.argv[1])
