#!/usr/bin/env python3
"""Diagnóstico por unidade de uma execução da estratégia en_pt_revisao_jp.

  python3 -B ferramentas/tradutor_contextual/benchmark/diagnostico.py <pasta da execução> [--referencia referencia.tsv]
Saída: <pasta>/diagnostico.tsv com JP, EN usado, rascunho (base en|jp), PT final, se a revisão mudou, problemas
citados (trecho JP → trecho PT → correção), justificativas descartadas, motivo, status/validação e tempo.
A classificação "correto/errado" de rascunho e final NÃO é automática: vem de avaliacoes.py (avaliador identificado).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from tc.planilha import Planilha  # noqa: E402

BENCH = AQUI.parents[2] / "build" / "tradutor_contextual" / "benchmark"


def main():
    pasta = Path(sys.argv[1])
    if not pasta.is_absolute():
        pasta = BENCH / pasta
    trab = json.loads((pasta / "saida.tsv.trabalho.json").read_text(encoding="utf-8"))
    ent = Planilha.ler(trab["entrada"])
    ref = {}
    rarq = BENCH / "referencia.tsv"
    if rarq.exists():
        r = Planilha.ler(rarq)
        ref = {f"{r.valor(i, 'cena')}|{r.valor(i, 'idx')}": r.valor(i, "pt_referencia") for i in range(len(r.linhas))}
    regs = {}
    for lin in (pasta / "saida.tsv.checkpoint.jsonl").read_text(encoding="utf-8").splitlines():
        if lin.strip():
            x = json.loads(lin)
            regs[x["chave"]] = x
    cab = ["cena", "idx", "jp", "en_usado", "base", "rascunho", "pt_final", "revisao_mudou", "refazer", "similaridade",
           "problemas_citados", "justificativas_descartadas", "motivo_revisao", "status", "validacao_avisos",
           "sinais_sentido", "segundos", "pt_referencia"]
    linhas = []
    for i in range(len(ent.linhas)):
        chave = f"{ent.valor(i, 'cena')}|{ent.valor(i, 'idx')}"
        r = regs.get(chave)
        if not r:
            continue
        et = r.get("etapas") or {}
        rv = et.get("revisao") or {}
        cit = " ‖ ".join(f"[{p['tipo']}] 「{p['trecho_jp']}」 «{p['trecho_pt']}» → {p['correcao']}"
                         for p in rv.get("problemas_validos", []))
        desc = " ‖ ".join(f"[{p['tipo']}] 「{p['trecho_jp']}」 «{p['trecho_pt']}» ({p['falha']})"
                          for p in rv.get("problemas_invalidos", []))
        linhas.append([str(x).replace("\t", " ").replace("\n", " ") for x in [
            ent.valor(i, "cena"), ent.valor(i, "idx"), ent.valor(i, "jp"), ent.valor(i, "en"), et.get("base", ""),
            et.get("rascunho", ""), r.get("pt", ""), rv.get("mudou", ""), rv.get("refazer", ""),
            rv.get("similaridade", ""), cit, desc, rv.get("motivo", "") or r.get("motivo", ""),
            r["status"], " / ".join(r.get("avisos", [])), " / ".join(r.get("verificacao", [])),
            (r.get("meta") or {}).get("segundos", ""), ref.get(chave, "")]])
    Planilha(cab, linhas).salvar(pasta / "diagnostico.tsv", backups=0)
    print(f"{len(linhas)} unidades -> {pasta / 'diagnostico.tsv'}")


if __name__ == "__main__":
    main()
