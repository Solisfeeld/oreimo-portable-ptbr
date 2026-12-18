#!/usr/bin/env python3
"""Auditoria final do Disco 1 (somente leitura): inventário de TODAS as unidades de texto das cenas + verificações objetivas.

Fonte: traducao/disco1/cenas/*.txt (oficiais; lidas, nunca gravadas). Para cada unidade: cena, idx (bloco JP), tipo (100 fala/
narração, 700 título, 302 aviso), locutor JP e PT (nomes.tsv), JP, EN, PT, ST, nº de caixas e de linhas e maior largura pelo
layout do construtor, códigos especiais (｛N：｝, ①…, ♪, 【】, ＿, ¶), estado na auditoria de 06/11
(auditoria_fidelidade/registro_auditoria.tsv) e as verificações objetivas da Fase 13 do Disco 2 (FASE13…/scripts/verificacoes.py:
códigos, glifos da fonte, marca de truncamento, nomes, honoríficos, negação, pergunta, números, risada, termos, layout).
Também: variantes (mesmo JP com PT diferente dentro do Disco 1).
Saídas: _trabalho/inventario_d1.tsv, _trabalho/variantes_d1.tsv, resumo na tela.
"""
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
A = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "traducao/disco2/auditoria_pre_integracao/FASE13_REVISAO_EDITORIAL_AUTONOMA/scripts"))
import verificacoes as V  # noqa: E402  (checar + listas da Fase 13; importa o construtor da raiz F11 = layout oficial)
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 8)
TIPO = {100: "fala/narração", 700: "título", 302: "aviso"}


def main():
    nomes = {}
    for r in csv.DictReader(open(ROOT / "traducao/nomes.tsv", encoding="utf-8"), delimiter="\t"):
        nomes[r["jp"]] = r["pt"]
    reg = {(r["cena"], int(r["idx"])): r for r in csv.DictReader(
        open(ROOT / "traducao/disco1/auditoria_fidelidade/registro_auditoria.tsv", encoding="utf-8"), delimiter="\t")}
    linhas, por_jp = [], collections.defaultdict(list)
    for p in sorted((ROOT / "traducao/disco1/cenas").glob("*.txt")):
        for u in tradfile.parse(p)[1]:
            if not u.jp:
                continue
            fala = bool(u.speaker_jp)
            ev, sin = V.checar(u.jp, u.pt, fala) if u.pt else ([], ["SEM PT"])
            try:
                cx = V.construir.layout(u.pt, fala) if u.pt else []
                ncx, nl = len(cx), sum(len(c) for c in cx)
                larg = max((V.construir.width(l, fala) for c in cx for l in c), default=0)
            except Exception:  # noqa: BLE001
                ncx = nl = larg = -1
            cod = " ".join(sorted({m for m in re.findall(r"｛\d+：|[①-⑳]|♪|【|】|＿|¶", u.pt or "")}))
            r = reg.get((p.stem, u.idx), {})
            linhas.append({"cena": p.stem, "idx": u.idx, "tipo": TIPO.get(u.type, u.type), "locutor_jp": u.speaker_jp or "",
                           "locutor_pt": nomes.get(u.speaker_jp or "", ""), "jp": u.jp, "en": " / ".join(u.en),
                           "pt": u.pt, "st": u.st, "caixas": ncx, "linhas": nl, "maior_largura_u": larg,
                           "codigos_pt": cod, "estado_0611": r.get("estado", "SEM REGISTRO"), "lote_0611": r.get("lote", ""),
                           "evidencia_objetiva": " | ".join(ev), "sinais": " | ".join(sin), "n_sinais": len(sin)})
            if u.pt and len(u.jp) > 3:
                por_jp[u.jp].append((p.stem, u.idx, u.pt))
    var = []
    for jp, us in por_jp.items():
        pts = {x[2] for x in us}
        if len(pts) > 1:
            for x in us:
                var.append([jp, x[0], x[1], x[2], len(us), len(pts)])
    T = A / "_trabalho"
    T.mkdir(exist_ok=True)
    with open(T / "inventario_d1.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    with open(T / "variantes_d1.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["jp", "cena", "idx", "pt", "n_unidades", "n_pt_distintos"])
        w.writerows(var)
    print("unidades:", len(linhas), "| cenas:", len({l['cena'] for l in linhas}))
    print("tipos:", collections.Counter(l["tipo"] for l in linhas))
    print("estado 06/11:", collections.Counter(l["estado_0611"] for l in linhas))
    print("ST:", collections.Counter(l["st"] for l in linhas))
    print("sem PT:", sum(1 for l in linhas if not l["pt"]), "| com caixa de continuação (>1 caixa):",
          sum(1 for l in linhas if l["caixas"] > 1), "| layout falhou:", sum(1 for l in linhas if l["caixas"] == -1))
    c = collections.Counter()
    for l in linhas:
        for s in l["sinais"].split(" | "):
            if s:
                c[re.sub(r"[:\d].*", "", s)[:45]] += 1
    print("unidades com sinal:", sum(1 for l in linhas if l["n_sinais"]))
    for k, v in c.most_common(30):
        print("  ", v, k)
    print("JP com variantes divergentes:", len({v[0] for v in var}))


if __name__ == "__main__":
    main()
