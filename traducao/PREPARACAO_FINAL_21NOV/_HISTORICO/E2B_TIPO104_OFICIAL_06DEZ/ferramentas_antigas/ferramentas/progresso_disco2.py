#!/usr/bin/env python3
"""Progresso do Disco 2 (métricas separadas): cenas com PT, unidades e caracteres JP; estados ST.

    python3 ferramentas/progresso_disco2.py
"""
import collections
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

cenas = sorted((ROOT / "traducao" / "disco2" / "cenas").glob("*.txt"))
tot_u = tot_c = pt_u = pt_c = 0
completas, parciais, st = [], [], collections.Counter()
for f in cenas:
    _s, ents = tradfile.parse(f)
    tot_u += len(ents)
    tot_c += sum(len(e.jp) for e in ents)
    feitos = [e for e in ents if e.pt]
    pt_u += len(feitos)
    pt_c += sum(len(e.jp) for e in feitos)
    for e in feitos:
        st[e.st or "sem ST"] += 1
    if feitos and len(feitos) == len(ents):
        completas.append(f.stem)
    elif feitos:
        parciais.append(f.stem)
print(f"cenas: {len(cenas)}; com PT completo: {len(completas)}; parciais: {len(parciais)}")
print(f"unidades com PT: {pt_u}/{tot_u} ({100 * pt_u / tot_u:.1f}% das unidades)")
print(f"caracteres JP traduzidos: {pt_c}/{tot_c} ({100 * pt_c / tot_c:.1f}% dos caracteres)")
print(f"estado das unidades com PT: {dict(st)}")
pend = [f.stem for f in cenas if f.stem not in completas]
print(f"próxima cena pendente: {pend[0] if pend else '—'}")
