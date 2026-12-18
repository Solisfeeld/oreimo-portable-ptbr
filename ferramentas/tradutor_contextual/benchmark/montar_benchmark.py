#!/usr/bin/env python3
"""Monta o benchmark de fidelidade a partir de cenas JÁ TRADUZIDAS do projeto (somente leitura).

Saídas em build/tradutor_contextual/benchmark/:
  entrada.tsv      formato humana_d2 (gerado por humana_disco2.linha), com PT VAZIO em todas as linhas e sem
                   o PT de nenhuma fala da cena no contexto (antes/depois) — nada da resposta chega ao modelo;
  referencia.tsv   cena, idx, origem, estado da referência, PT de referência, categorias do teste.
Falha se qualquer PT de referência aparecer em qualquer campo da entrada.
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "ferramentas"))
import construir  # noqa: E402
import humana_disco2 as h  # noqa: E402
import tradfile  # noqa: E402

SAIDA = RAIZ / "build" / "tradutor_contextual" / "benchmark"

# (disco, cena, idx, categorias) — unidades neutras escolhidas por variedade (ver README §Benchmark)
UNIDADES = [
    # Disco 2, prólogo (referência rev1): onde apareceram os erros conhecidos
    (2, "_AKYO_0000A", 11, "rubi; 我が=meu; 稀人; EN diverge"), (2, "_AKYO_0000A", 12, "狭間; EN 'valley'"),
    (2, "_AKYO_0000A", 13, "imperativo teatral"), (2, "_AKYO_0000A", 39, "registro Kiririn; ♪ ～"),
    (2, "_AKYO_0000A", 45, "coloquial"), (2, "_AKYO_0000A", 47, "título da obra; ♪"),
    (2, "_AKYO_0000A", 50, "rubi; ouvinte indeterminado; autoapresentação"), (2, "_AKYO_0000A", 56, "curta"),
    (2, "_AKYO_0000A", 62, "ouvinte indeterminado (conhecê-lo(a))"), (2, "_AKYO_0000A", 73, "pergunta; あたしたち"),
    (2, "_AKYO_0000A", 75, "っつーの; registro rude; ♪"), (2, "_AKYO_0000A", 81, "pergunta retórica; つーか"),
    # Disco 2, blocos de fonte (referência rev1)
    (2, "_BKIR_0004T", 82, "bloco inteiro"), (2, "_BKIR_0004T", 136, "bloco inteiro; ！！"),
    (2, "_BKIR_0011A", 107, "bloco + texto fora; ＿"), (2, "_BKIR_0016A", 66, "onda de blocos repetidos"),
    (2, "_BKIR_0018A", 190, "blocos repetidos com texto fora"), (2, "_BKIR_0019A", 232, "bloco no fim"),
    (2, "_BKIR_0020T", 25, "gagueira + blocos por sílaba"), (2, "_BKIR_0032A", 227, "bloco no meio da frase"),
    # Disco 1 (referência verificada, ST: ok)
    (1, "AKYO_0000A", 83, "narração; rubi 体よく"), (1, "AKYO_0030A", 60, "【】; pergunta curta"),
    (1, "AKYO_0030A", 106, "narração; rubi irregular; negação"), (1, "AKYO_0035A", 228, "【】 dentro de 『』; Saori"),
    (1, "AKYO_0038T", 96, "rubi; negação; なんか"), (1, "AKYO_0038T", 109, "rubi duplo 莫迦; pergunta"),
    (1, "AKYO_0039A", 132, "EN errado (bawling); pergunta; ouvinte feminina"), (1, "AKYO_0045A", 72, "【】; ～; Manami"),
    (1, "AKYO_0010A", 33, "Kirino curta; ！"), (1, "AKYO_0010A", 35, "Kirino pergunta longa; gagueira"),
    (1, "AKYO_0010A", 43, "Saori ござる; pergunta"), (1, "AKYO_0010A", 59, "narração descritiva"),
    (1, "AKYO_0010A", 63, "narração; かな"), (1, "AKYO_0010A", 72, "negação enfática; コイツ"),
    (1, "AKYO_0010A", 74, "じゃん; sugestão"), (1, "AKYO_0010A", 84, "pergunta irritada"),
    (1, "AKYO_0010A", 91, "チッ; desdém"), (1, "AKYO_0010A", 103, "pergunta sarcástica longa"),
    (1, "AKYO_0035A", 17, "fala longa; だろ"), (1, "AKYO_0035A", 37, "sarcasmo Kuroneko"),
    (1, "AKYO_0035A", 38, "Saori; -shi"), (1, "AKYO_0035A", 64, "Kirino rude; くんない"),
    (1, "AKYO_0035A", 89, "insulto Kuroneko; negação"), (1, "AKYO_0035A", 91, "insulto Kirino; 『だけ』"),
    (1, "AKYO_0035A", 94, "pergunta retórica negativa; narração"), (1, "AKYO_0039A", 23, "Kuroneko 人間風情"),
    (1, "AKYO_0039A", 36, "repetição わかれば"), (1, "AKYO_0039A", 70, "Saori ござらん; pergunta"),
    (1, "AKYO_0039A", 72, "あるっちゃある (expressão)"), (1, "AKYO_0039A", 74, "negação; はずもねえ"),
]


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    nomes = {1: construir.load_names(disco="1"), 2: construir.load_names(disco="2")}
    cache, linhas, refs = {}, [], []
    for disco, cena, idx, cat in UNIDADES:
        arq = RAIZ / "traducao" / f"disco{disco}" / "cenas" / f"{cena}.txt"
        if arq not in cache:
            _s, ents = tradfile.parse(arq)
            cache[arq] = (ents, [copy.copy(e) for e in ents])
            for e in cache[arq][1]:
                e.pt = ""          # nenhuma resposta (nem das vizinhas) entra no contexto
        orig, cegas = cache[arq]
        i = next(k for k, e in enumerate(orig) if e.idx == idx and e.type == 100)
        ref = orig[i].pt
        if not ref:
            sys.exit(f"{cena}@{idx} sem PT de referência")
        r = h.linha(cena, cegas, i, nomes[disco], {}, pt="")
        r["observacoes"] = ""
        r["estado"] = "PENDENTE DE TRADUÇÃO EXTERNA"
        linhas.append(r)
        refs.append({"cena": cena, "idx": str(idx), "origem": f"disco{disco}", "estado_ref": orig[i].st,
                     "pt_referencia": ref, "categorias": cat})
    cab = list(linhas[0].keys())
    vazamentos = [(r["cena"], r["idx"]) for r in refs
                  if any(r["pt_referencia"] in str(v) for x in linhas for v in x.values())]
    if vazamentos:
        sys.exit(f"VAZAMENTO de referência na entrada: {vazamentos}")

    def tsv(caminho, cab, rows):
        txt = "\n".join(["\t".join(cab)] + ["\t".join(str(r[c]).replace("\t", " ").replace("\n", " ") for c in cab)
                                            for r in rows]) + "\n"
        caminho.write_text(txt, encoding="utf-8")

    tsv(SAIDA / "entrada.tsv", cab, linhas)
    tsv(SAIDA / "referencia.tsv", list(refs[0].keys()), refs)
    print(f"{len(linhas)} unidades -> {SAIDA}/entrada.tsv (sem vazamento de referência); referencia.tsv")


if __name__ == "__main__":
    main()
