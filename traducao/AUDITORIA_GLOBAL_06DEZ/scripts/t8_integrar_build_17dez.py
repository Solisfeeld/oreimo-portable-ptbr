#!/usr/bin/env python3
"""T-8 — integração da v5 APROVADA (AG/T8_APROVADO_V5_26DEZ/) aos envpsp oficiais, para o build consolidado.

Uso: t8_integrar_build_17dez.py            → só VERIFICA (padrão; não grava nada)
     t8_integrar_build_17dez.py --aplicar  → SÓ no build consolidado, com autorização do Mike: backup dos oficiais em
                                             PF/_HISTORICO/ e troca, token a token, SÓ o campo pt dos 285 tokens das Dicas
                                             (o resto do TSV oficial fica como estiver, inclusive mudanças posteriores a 17/12).
Depois de aplicar: o build gera o envpsp.dat; no D1 o EBOOT recebe ferramentas/eboot_dicas_titulo.aplicar(); conferir com
testes/teste_t8_dicas_aprovado.py <disco> <ISO> (tem de dar OK)."""
import csv
import io
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REF = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ"
HIST = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO"


def linha(campos):
    b = io.StringIO()
    csv.writer(b, delimiter="\t", lineterminator="").writerow(campos)
    return b.getvalue()


def main(aplicar):
    dic = {}
    for r in csv.DictReader(open(REF / "TOKENS_DICAS.tsv", encoding="utf-8"), delimiter="\t"):
        dic.setdefault(int(r["disco"]), set()).add(r["token"])
    for d in (1, 2):
        ofi = ROOT / f"traducao/disco{d}/sistema/envpsp.tsv"
        apr = {r["token"]: r for r in csv.DictReader(open(REF / f"envpsp_D{d}_T8_v5.tsv", encoding="utf-8"), delimiter="\t")}
        linhas = ofi.read_bytes().decode("utf-8").split("\n")
        ip, ij = linhas[0].split("\t").index("pt"), linhas[0].split("\t").index("jp")
        trocar, vistos = 0, 0
        for k, ln in enumerate(linhas):
            if not ln or "\t" not in ln:
                continue
            c = next(csv.reader([ln], delimiter="\t"))
            if c[0] not in dic[d]:
                continue
            vistos += 1
            assert linha(c) == ln, (d, c[0], "round-trip")
            assert c[ij] == apr[c[0]]["jp"], (d, c[0], "JP do oficial ≠ JP da referência")
            if c[ip] != apr[c[0]]["pt"]:
                trocar += 1
                c[ip] = apr[c[0]]["pt"]
                linhas[k] = linha(c)
        assert vistos == len(dic[d]), (d, vistos)
        print(f"D{d}: {vistos} tokens das Dicas no oficial; {trocar} a trocar pelo aprovado; demais linhas intocadas")
        if aplicar and trocar:
            shutil.copy2(ofi, HIST / f"envpsp_D{d}_antes_integracao_T8_{datetime.now():%Y%m%d_%H%M}.tsv")
            ofi.write_bytes("\n".join(linhas).encode("utf-8"))
            print(f"D{d}: APLICADO (backup em {HIST.relative_to(ROOT)})")


if __name__ == "__main__":
    main("--aplicar" in sys.argv[1:])
