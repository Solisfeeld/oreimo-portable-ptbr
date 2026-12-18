#!/usr/bin/env python3
"""Resume a avaliação de fidelidade do benchmark.

Entrada: build/tradutor_contextual/benchmark/avaliacao.tsv — uma linha por (unidade, receita), preenchida por um
AVALIADOR identificado na coluna `avaliador` (a avaliação de sentido não é automática). Colunas:
  cena idx receita sentido registro omissao acrescimo termo codigo naturalidade avaliador nota
  (sentido/registro/omissao/acrescimo/termo/codigo/naturalidade: 0 = sem problema, 1 = problema; "-" = não se aplica/pendente)
Cruza com comparacao.tsv para medir os sinais do verificador linguístico: quantos problemas confirmados tinham
sinal (acerto) e quantos sinais caíram em unidades sem problema (falso positivo).
Saída: resumo_avaliacao.md e impressão na tela.
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from tc.planilha import Planilha  # noqa: E402

BENCH = AQUI.parents[2] / "build" / "tradutor_contextual" / "benchmark"
CAT = ["sentido", "registro", "omissao", "acrescimo", "termo", "codigo", "naturalidade"]


def main():
    av = Planilha.ler(BENCH / "avaliacao.tsv")
    cmp_ = Planilha.ler(BENCH / "comparacao.tsv")
    sinais = {}
    for i in range(len(cmp_.linhas)):
        ch = f"{cmp_.valor(i, 'cena')}|{cmp_.valor(i, 'idx')}"
        for c in cmp_.cabecalho:
            if c.startswith("sinais_"):
                sinais[(ch, c[7:])] = cmp_.valor(i, c)
    por = collections.defaultdict(lambda: collections.Counter())
    avaliadores = set()
    for i in range(len(av.linhas)):
        rec = av.valor(i, "receita")
        ch = f"{av.valor(i, 'cena')}|{av.valor(i, 'idx')}"
        avaliadores.add(av.valor(i, "avaliador"))
        c = por[rec]
        c["unidades"] += 1
        if av.valor(i, "sentido") == "-":
            c["pendente/sem PT"] += 1
            continue
        algum = False
        for k in CAT:
            if av.valor(i, k) == "1":
                c[k] += 1
                algum = True
        c["com_algum_problema"] += algum
        c["sem_problema"] += not algum
        s = sinais.get((ch, rec), "")
        if s:
            c["sinal_em_problema" if algum else "sinal_falso_positivo"] += 1
        elif algum:
            c["problema_sem_sinal"] += 1
    recursos = {}
    for d in BENCH.iterdir():
        f = d / "recursos.json"
        if f.exists():
            recursos[d.name] = json.loads(f.read_text(encoding="utf-8"))
    cols = ["unidades", "pendente/sem PT", "sem_problema", "com_algum_problema"] + CAT + \
           ["sinal_em_problema", "problema_sem_sinal", "sinal_falso_positivo"]
    linhas = ["| receita | " + " | ".join(cols) + " | s/unid. | RSS máx (MB) | VRAM máx (MB) | swap máx (MB) |",
              "|" + "---|" * (len(cols) + 5)]
    for rec in sorted(por):
        r = recursos.get(rec, {})
        rr = r.get("recursos", {})
        linhas.append(f"| {rec} | " + " | ".join(str(por[rec][k]) for k in cols) +
                      f" | {r.get('media_s_por_unidade', '')} | {rr.get('rss_llama_max_mb', '')} | "
                      f"{rr.get('vram_max_mb', '')} | {rr.get('swap_usado_max_mb', '')} |")
    txt = (f"Avaliador(es): {', '.join(sorted(avaliadores))}\n\n" + "\n".join(linhas) + "\n")
    (BENCH / "resumo_avaliacao.md").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
