#!/usr/bin/env python3
"""E5 (07/12/2026) — gera RESUMO_E5.md (tabelas por disco, classe e grupo) a partir de CLASSIFICACAO_E5.json e do manifesto 22NOV_ap.
Só leitura do JSON e do manifesto. Uso: e5_resumo_07dez.py PASTA_E5 MANIFESTO.tsv"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

pasta, man = Path(sys.argv[1]), Path(sys.argv[2])
R = json.loads((pasta / "CLASSIFICACAO_E5.json").read_text())
M = {}
for i, l in enumerate(csv.reader(open(man, encoding="utf-8"), delimiter="\t"), 1):
    if i == 1 or len(l) < 9:
        continue
    for chave in {l[3].strip(), l[1].strip()}:
        if chave:
            M.setdefault((l[0].strip(), chave), (i, l[8][:70].replace("|", "/")))


def aprov(r):
    k = r["caminho"]
    for chave in (k, k.split("/")[-1]):
        if (r["disco"], chave) in M:
            n, a = M[(r["disco"], chave)]
            return f"l.{n}: {a}"
    return "fora do manifesto (construir.py/imagens_texto.py ou EN)"


def grupo(k):
    if "ORN149" in k:
        return "ORN149 (A27m4, PROTEGIDO)"
    if k.startswith("image_cutin/CUT_ORN") or "/image_cutin/CUT_ORN" in k:
        return "cut-ins 'Pegou!'"
    if "CUT_PCUT" in k:
        return "cut-ins Conversa a Dois"
    if "tukkomi" in k:
        return "balões de réplica"
    if "image_ornament/ORN" in k or "image_main/ORN" in k:
        return "ícones de Record"
    return "interface"


linhas = ["# E5 — resumo gerado (e5_resumo_07dez.py)", "",
          "SIMULAÇÃO bilinear 2× (não é captura). esc/cla = px de tela com franja escura/clara (|ΔL| > 16), pior fundo entre 6. "
          "Rec. = candidata recomendada; \"—\" = nenhuma ação (característica original / sem impacto) ou protegido.", ""]
for disco in ("2", "1"):
    rs = [r for r in R if r["disco"] == disco]
    c = Counter(r["classe"].split("|")[0] for r in rs)
    linhas += [f"## Disco {disco} — {len(rs)} texturas únicas", "",
               "| classe | nº |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(c.items())] + [""]
    por = defaultdict(list)
    for r in rs:
        por[grupo(r["caminho"])].append(r)
    for g, lst in sorted(por.items()):
        linhas += [f"### D{disco} · {g} ({len(lst)})", "",
                   "| textura | cópias | classe | JP | PT | A | B | rec. | ação | aprovação vigente |", "|---|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(lst, key=lambda x: x["caminho"]):
            cl = r["classe"].replace("ARTEFATO_CONFIRMADO_", "").replace("CARACTERISTICA_", "").replace("|EXIGE_INVESTIGACAO_ADICIONAL", " + investigar")
            ca = r.get("candA", {}).get("m"); cb = r.get("candB", {}).get("m")
            acao = r["recomendada"] if not cl.startswith(("ORIGINAL", "SEM_IMPACTO")) else "—"
            if "ORN149" in r["caminho"]:
                acao = "— (protegido)"
            linhas.append(f"| {r['caminho']} | {r['copias']} | {cl} | {r['jp'][0]}/{r['jp'][1]} | {r['pt'][0]}/{r['pt'][1]} | "
                          f"{f'{ca[0]}/{ca[1]}' if ca else '—'} | {f'{cb[0]}/{cb[1]}' if cb else '—'} | {acao} | {r.get('acao_E5', '')} | {aprov(r) if disco == '2' else 'entrega D1'} |")
        linhas.append("")
(pasta / "RESUMO_E5.md").write_text("\n".join(linhas) + "\n")
print(pasta / "RESUMO_E5.md", len(R))
