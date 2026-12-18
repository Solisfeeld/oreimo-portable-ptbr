#!/usr/bin/env python3
"""T-8 (17/12/2026) — material da revisão linguística das Dicas (pedido AG/PROMPT_MIKE_17DEZ_T8_REVISAO_LINGUISTICA_DICAS.md).

Para cada uma das 120 entradas (D1 64, D2 56): JP (envpsp.dat JP), EN (envpsp.dat EN, PELO NÚMERO DA ENTRADA — a coluna en do
envpsp.tsv do D1 está desalinhada) e PT vigente do T-8 v2 (T8_CORRECAO_COMPLETA_17DEZ/envpsp_D{d}_T8.tsv), título e páginas.
Só leitura. Saída: AG/T8_REVISAO_LINGUISTICA_17DEZ/MATERIAL_REVISAO_D{1,2}.md (para leitura) e MATERIAL_REVISAO.json.
"""
import csv
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(ROOT / "ferramentas"))
from t8_levantamento_titulos_16dez import entradas  # noqa: E402
import envpsp  # noqa: E402

AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
SAI = AG / "T8_REVISAO_LINGUISTICA_17DEZ"


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    tudo = []
    for d in (1, 2):
        _, tjp = envpsp.tokenize((ROOT / f"build/extraido/disco{d}_jp/envpsp.dat").read_bytes())
        _, ten = envpsp.tokenize((ROOT / f"build/extraido/disco{d}_en/envpsp.dat").read_bytes())
        pt = {r["token"]: r["pt"] for r in csv.DictReader(open(AG / f"T8_CORRECAO_COMPLETA_17DEZ/envpsp_D{d}_T8.tsv", encoding="utf-8"),
                                                          delimiter="\t", quoting=csv.QUOTE_NONE)}
        ejp, een = entradas(d, "jp"), entradas(d, "en")
        md = [f"# Material da revisão linguística — Dicas D{d} (JP / EN / PT T-8 v2)\n"]
        for a, b in zip(ejp, een):
            assert a["no"] == b["no"]
            e = dict(disco=d, no=a["no"], token=a["token"], jp=tjp[a["token"]][1], en=ten[b["token"]][1], pt=pt[str(a["token"])],
                     paginas=[dict(token=p, jp=tjp[p][1], pt=pt[str(p)]) for p in a["paginas"]],
                     en_paginas=[ten[p][1] for p in b["paginas"]])
            tudo.append(e)
            md.append(f"## D{d} No.{a['no']:02d} — token {a['token']}\n")
            md.append(f"* JP: {e['jp']}\n* EN: {e['en']}\n* PT: {e['pt']}\n")
            md.append("EN (todas as páginas): " + " ‖ ".join(e["en_paginas"]) + "\n")
            for k, p in enumerate(e["paginas"], 1):
                md.append(f"### p{k} — token {p['token']}\n* JP: {p['jp']}\n* PT: {p['pt']}\n")
        (SAI / f"MATERIAL_REVISAO_D{d}.md").write_text("\n".join(md), encoding="utf-8")
    json.dump(tudo, open(SAI / "MATERIAL_REVISAO.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("entradas:", len(tudo), "páginas:", sum(len(e["paginas"]) for e in tudo))


if __name__ == "__main__":
    main()
