#!/usr/bin/env python3
"""Fase 12: diagnóstico das 4 falhas do teste_auditoria_d2 na raiz da Fase 11 (pós-importação simulada).

Roda a auditoria (mesmo módulo e mesmas chamadas do teste) numa CÓPIA DESCARTÁVEL da raiz da Fase 11 (argumento 1) e compara
com a linha de base de 07/11 (testes/auditoria_d2/base_original da cópia), separando cada diferença por causa:
  * unidade passou a ter PT na cena (consequência esperada da importação: a base é anterior a ela);
  * qualquer outra diferença (seria problema novo).
Saída: evidencias/auditoria_d2/ (sem texto de fala).
uso: diagnosticar_auditoria_d2.py <copia_da_raiz_f11>
"""
import collections
import csv
import json
import sys
import tempfile
from pathlib import Path

RAIZ = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(RAIZ / "testes"))
sys.path.insert(0, str(RAIZ / "ferramentas"))
import teste_auditoria_d2 as T  # noqa: E402
import tradfile  # noqa: E402

F12 = Path(__file__).resolve().parents[1]
OUT = F12 / "evidencias/auditoria_d2"
OUT.mkdir(parents=True, exist_ok=True)
A = T.A
assert Path(A.__file__).resolve().is_relative_to(RAIZ), "o módulo tem de ser o da cópia"
BASE = RAIZ / "testes/auditoria_d2/base_original"
F11 = Path("/home/mike/Documentos/Oreimo/traducao/disco2/auditoria_pre_integracao/FASE11_ENSAIO_IMPORTACAO")
importadas = {(r["cena"], r["idx"]) for r in csv.DictReader(open(F11 / "IMPORTACAO_SEGURA_2567.tsv", encoding="utf-8"),
                                                              delimiter="\t")}
com_pt = set()
for p in sorted((RAIZ / "traducao/disco2/cenas").glob("*.txt")):
    _, us = tradfile.parse(p)
    com_pt |= {(p.stem, str(u.idx)) for u in us if u.pt}

res = {}
with tempfile.TemporaryDirectory() as td:
    td = Path(td)
    T.rodar(td / "b")
    T.rodar(td / "c", "--consolidado", "revisao_final")
    T.rodar(td / "t", "--consolidado", "trabalho")
    tec = lambda rows: collections.Counter(  # noqa: E731
        (o["conjunto"], o["cena"], o["idx"], o["categoria"], o["gravidade"], o["descricao"])
        for o in rows if o["categoria"] not in A.LINGUISTICAS)
    oco = T.tsv(td / "b" / "OCORRENCIAS.tsv")
    ob = T.tsv(BASE / "OCORRENCIAS.tsv")
    a, b = tec(ob), tec(oco)
    so_novo = b - a
    so_base = a - b
    causa = collections.Counter()
    for k, n in so_novo.items():
        chave = (k[1], k[2])
        if "já tem PT no arquivo de cena" in k[5]:
            causa[("nova: unidade com PT na cena", "importada F11" if chave in importadas else "das 43 (V4)" if chave in com_pt else "outra")] += n
        else:
            causa[("nova: outra", k[3], k[5][:80])] += n
    for k, n in so_base.items():
        causa[("só na base", k[3], k[5][:80])] += n
    res["ocorrencias_tecnicas"] = {"base_07nov": sum(a.values()), "agora": sum(b.values()),
                                   "diferencas_por_causa": {" | ".join(map(str, k)): v for k, v in causa.items()}}
    cb = {(x["cena"], x["idx"]): x for x in T.tsv(BASE / "COBERTURA_AUDITORIA.tsv")}
    cob = T.tsv(td / "b" / "COBERTURA_AUDITORIA.tsv")
    dif = collections.Counter()
    for x in cob:
        y = cb[(x["cena"], x["idx"])]
        for c in ("validacao_estrutural", "apresentacao", "forma_no_consolidado", "origem"):
            if x[c] != y[c]:
                k = (x["cena"], x["idx"])
                tipo = "PT na cena" if "já tem PT no arquivo de cena" in x[c] else "outra"
                grupo = "importada F11" if k in importadas else "das 43 (V4)" if k in com_pt else "sem PT"
                dif[(c, tipo, grupo)] += 1
    res["cobertura"] = {" | ".join(k): v for k, v in dif.items()}
    cob2 = {(x["cena"], x["idx"]): x for x in T.tsv(td / "c" / "COBERTURA_AUDITORIA.tsv")}
    k = ("_GSEN_0009T", "184")
    oc2 = [o for o in T.tsv(td / "c" / "OCORRENCIAS.tsv") if (o["cena"], o["idx"]) == k]
    res["_GSEN_0009T@184"] = {
        "modo_revisao_final_validacao_estrutural": cob2[k]["validacao_estrutural"],
        "estado_linguistico": cob2[k]["estado_linguistico"],
        "ocorrencias_modo_revisao_final": [(o["categoria"], o["gravidade"], o["descricao"][:120]) for o in oc2],
        "tem_PT_na_cena": k in com_pt, "importada_F11": k in importadas}
    oco3 = [o for o in T.tsv(td / "t" / "OCORRENCIAS.tsv") if o["conjunto"] == "2610"
            and o["categoria"] not in A.LINGUISTICAS and o["gravidade"] in ("BLOQUEANTE", "ALTA")]
    res["modo_trabalho_bloqueante_alta"] = dict(collections.Counter(
        ("PT na cena" if "já tem PT no arquivo de cena" in o["descricao"] else o["descricao"][:80]) for o in oco3))
(OUT / "diagnostico.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
