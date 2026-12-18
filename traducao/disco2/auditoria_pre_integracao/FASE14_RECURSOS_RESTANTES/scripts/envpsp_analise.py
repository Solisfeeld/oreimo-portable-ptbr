#!/usr/bin/env python3
"""Fase 14 (somente leitura): estado de cada string do envpsp.dat do Disco 2 numa tabela envpsp.tsv.

Para cada token de string (estrutura do envpsp JP): o que o construtor grava (envpsp.construir): PT (linha do TSV com pt)
ou JP (o resto). O Disco 2 é construído com --base-jp → fallback_en=False (construir.py l.315): nada vem do envpsp EN;
a coluna "en" fica só como referência. Classifica as que ficam em JP/EN: título/resumo de cena
(mesma string JP de um bloco 700/302/… de cena), termo O.R.E., metadado (nome de arquivo, código de imagem, números,
música em inglês, ON/OFF…), interface com japonês, outro.
Uso: envpsp_analise.py <envpsp.tsv> <saida.json>
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import envpsp  # noqa: E402
import tradfile  # noqa: E402

JP_CHARS = re.compile(r"[぀-ヿ㐀-鿿ｦ-ﾟ]")


def categoria(jp):
    if re.fullmatch(r"[\w\-]+\.(obj|gim|at3|pmf|txt|dat|bin)(\.gz)?", jp, re.I) or re.fullmatch(r"_?[A-Z]{4}_\d{4}[A-Z]?", jp):
        return "metadado: nome de arquivo/cena"
    if re.fullmatch(r"(BG|CG|EV|ST|KI|KU|SA|MA|AY|KA|SE)[\w]*", jp):
        return "metadado: código de imagem"
    if re.fullmatch(r"[\d\s.,:;/+\-*%()#]*", jp):
        return "metadado: números/símbolos"
    if not JP_CHARS.search(jp):
        return "sem japonês (latim/inglês no próprio JP)"
    return "texto com japonês"


def main(tsv, saida):
    _h, tj = envpsp.tokenize((ROOT / "build/extraido/disco2_jp/envpsp.dat").read_bytes())
    _h2, te = envpsp.tokenize((ROOT / "build/extraido/disco2_en/envpsp.dat").read_bytes())
    amap = envpsp.align_strings(tj, te)
    pt = {int(r["token"]): r for r in csv.DictReader(open(tsv, encoding="utf-8"), delimiter="\t")}
    cena = {}
    for f in sorted((ROOT / "build/fase14/raiz/traducao/disco2/cenas").glob("*.txt")):
        for e in tradfile.parse(f)[1]:
            if e.type != 100:
                cena.setdefault(e.jp, []).append((f.stem, e.idx, e.type, e.pt))
    out = []
    for i, (k, v) in enumerate(tj):
        if k != "s":
            continue
        r = pt.get(i)
        p = r["pt"] if r else ""
        en = amap.get(i, [])
        mostra = "PT" if p else "JP"
        out.append({"token": i, "jp": v, "en": en[0] if len(en) == 1 else None, "pt": p, "nt": r["nt"] if r else "",
                    "exibido": mostra, "categoria": categoria(v), "cena": cena.get(v.replace("\n", "\\n")) or cena.get(v)})
    Path(saida).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    import collections
    print(collections.Counter((o["exibido"], o["categoria"]) for o in out))


if __name__ == "__main__":
    main(*sys.argv[1:])
