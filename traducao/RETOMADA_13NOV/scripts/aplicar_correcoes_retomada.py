#!/usr/bin/env python3
"""Retomada 13/11: aplica às CÓPIAS das cenas de uma raiz isolada as correções novas desta retomada (resultado CORRECAO
em _trabalho/registro_romance_restante.tsv). Troca condicionada: a linha PT: do bloco @idx tem de ser exatamente o PT da
cena OFICIAL (traducao/disco1/cenas, só lida); se já for o novo, 'JÁ APLICADA'; senão recusa. As 10 correções de 10/11
já estão na raiz copiada de build/d1final/raiz_candidata e não são reaplicadas aqui.

  aplicar_correcoes_retomada.py <raiz_isolada>
"""
import csv, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]
P = A.parents[1]
sys.path.insert(0, str(P / "ferramentas"))
import tradfile  # noqa: E402


def main(raiz):
    raiz = Path(raiz).resolve()
    assert raiz != P.resolve() and "build" in raiz.parts, "raiz inválida (precisa ser cópia isolada em build/)"
    regs = [r for r in csv.DictReader(open(A / "_trabalho/registro_romance_restante.tsv", encoding="utf-8"), delimiter="\t")
            if r["resultado"] == "CORRECAO"]
    out = []
    for r in regs:
        oficial = {u.idx: u for u in tradfile.parse(P / "traducao/disco1/cenas" / f"{r['cena']}.txt")[1]}[int(r["idx"])].pt
        arq = raiz / "traducao/disco1/cenas" / f"{r['cena']}.txt"
        ls = arq.read_text(encoding="utf-8").split("\n")
        ini = next(i for i, l in enumerate(ls) if l.startswith(f"@{r['idx']} "))
        j = next(i for i in range(ini + 1, len(ls)) if ls[i].startswith("PT: ") or ls[i].startswith("@"))
        assert ls[j].startswith("PT: ")
        if ls[j][4:] == oficial:
            ls[j] = "PT: " + r["pt_proposto"]
            arq.write_text("\n".join(ls), encoding="utf-8")
            est = "APLICADA"
        elif ls[j][4:] == r["pt_proposto"]:
            est = "JÁ APLICADA"
        else:
            est = "RECUSADA (PT da cópia ≠ PT oficial)"
        out.append({"cena": r["cena"], "idx": r["idx"], "origem": "retomada 13/11 (fila ROMANCE restante)", "lote": r["lote"],
                    "pt_antigo": oficial, "pt_novo": r["pt_proposto"], "fundamento": r["fundamento"], "estado": est})
        print(est, r["cena"], r["idx"])
    with open(A / "candidata/correcoes_aplicadas_retomada.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)


if __name__ == "__main__":
    main(sys.argv[1])
