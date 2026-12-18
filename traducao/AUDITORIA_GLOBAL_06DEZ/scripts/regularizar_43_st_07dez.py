#!/usr/bin/env python3
"""Regulariza as 43 unidades da V4 sem ST (decisão do Mike, 07/12/2026): acrescenta 'NT:' de procedência e 'ST: rev1' ao fim do bloco.
Não altera PT/JP/EN; confere com tradfile.parse que todos os PT de todas as cenas tocadas ficam idênticos. --aplicar grava (com backup
feito antes, fora deste script)."""
import csv
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

CENAS = ROOT / "traducao/disco2/cenas"
LISTA = ROOT / "traducao/disco2/auditoria_pre_integracao/INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv"
RESTAURADAS = {("_GSEN_0003A", 69), ("_GSEN_0013T", 124), ("_GSEN_0022A", 28), ("_GSEN_0023A", 77), ("_GSEN_0025A", 156),
               ("_GSEN_0027E", 13), ("_GSEN_0027E", 15)}
aplicar = "--aplicar" in sys.argv
itens = [(r["cena"], int(r["idx"]), r["classificacao"]) for r in csv.DictReader(open(LISTA, encoding="utf-8"), delimiter="\t")]
assert len(itens) == 43
por_cena = {}
for c, i, cl in itens:
    por_cena.setdefault(c, []).append((i, cl))
total = 0
for cena, lst in sorted(por_cena.items()):
    f = CENAS / f"{cena}.txt"
    antes_txt = f.read_text(encoding="utf-8")
    _, ent_antes = tradfile.parse(f)
    linhas = antes_txt.split("\n")
    for idx, cl in lst:
        ini = next(k for k, l in enumerate(linhas) if l.startswith(f"@{idx} "))
        fim = ini + 1
        while fim < len(linhas) and linhas[fim].strip() != "" and not linhas[fim].startswith("@"):
            fim += 1
        bloco = linhas[ini:fim]
        assert any(l.startswith("PT:") for l in bloco), (cena, idx)
        assert not any(l.startswith("ST:") for l in bloco), (cena, idx, "já tem ST")
        extra = "; restaurada completa pelo patch 7 da A6 em 06/12 (AG12)" if (cena, idx) in RESTAURADAS else ""
        nt = (f"NT: V4 integrada em 08/11 (autorização de integração do Mike; parecer editorial da IA: {cl}){extra}; grupo das 303 "
              f"reservadas — revisão humana pendente; ST ausente por omissão do script da integração V4, regularizado como rev1 em "
              f"07/12 por decisão do Mike (NÃO é aprovação editorial)")
        linhas[fim:fim] = [nt, "ST: rev1"]
        total += 1
    novo = "\n".join(linhas)
    if aplicar:
        f.write_text(novo, encoding="utf-8")
        _, ent_dep = tradfile.parse(f)
    else:
        tmp = Path("/dev/shm") / f"{cena}.txt"; tmp.write_text(novo, encoding="utf-8"); _, ent_dep = tradfile.parse(tmp); tmp.unlink()
    A = {e.idx: (e.pt, e.jp, e.type) for e in ent_antes}; B = {e.idx: (e.pt, e.jp, e.type) for e in ent_dep}
    assert A == B, cena
    st = {e.idx: e.st for e in ent_dep}
    assert all(st[i] == "rev1" for i, _ in lst), cena
print("unidades regularizadas:", total, "cenas:", len(por_cena), "(aplicado)" if aplicar else "(simulação)")
