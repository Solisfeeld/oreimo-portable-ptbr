#!/usr/bin/env python3
"""Evidência legível das 4 divergências de Record do Disco 1: janela JP, caixas PT inseridas, valores emitidos × esperados.
  records_evidencia_d1.py <RES.DAT JP> <RES.DAT entrega>  > records/evidencia_4_records.txt"""
import csv, struct, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(R / "ferramentas"))
import oreimo_script as osc  # noqa: E402
A = Path(__file__).resolve().parents[1]
csv.field_size_limit(10 ** 8)
u32 = lambda b, o: struct.unpack_from("<I", b, o)[0]
CASOS = [("BKIR_0107A", 217), ("CKUR_0178A", 33), ("EMAN_0015A", 161), ("EMAN_0041A", 94)]
inv = {}
for u in csv.DictReader(open(A / "_trabalho/inventario_d1.tsv", encoding="utf-8"), delimiter="\t"):
    inv[(u["cena"], int(u["idx"]))] = u
J, P = osc.ResDat.load(sys.argv[1]), osc.ResDat.load(sys.argv[2])
for cena, i in CASOS:
    oj, op = osc.parse_obj(J.obj(cena)), osc.parse_obj(P.obj(cena))
    r, rp = oj.blocks[i].raw, op.blocks[i].raw
    n = u32(r, 6)
    print(f"=== {cena} — 1301 no bloco JP {i} (PT {i}), {n} opção(ões)")
    for k in range(n):
        print(f"  opção {k+1}: Record {u32(r,10+12*k)} | JP destino {u32(r,14+12*k)} contagem {u32(r,18+12*k)} | "
              f"entrega destino {u32(rp,14+12*k)} contagem {u32(rp,18+12*k)}")
    cmax = max(u32(r, 18 + 12 * k) for k in range(n))
    dests = sorted({u32(r, 14 + 12 * k) for k in range(n)})

    def linha(j):
        b = oj.blocks[j]
        if b.type in (100, 104):
            u = inv.get((cena, j), {})
            cx = int(u.get("caixas") or 1)
            print(f"   JP@{j:<4} fala [{cx} caixa{'s' if cx > 1 else ''}{' → +' + str(cx - 1) + ' bloco inserido' if cx > 1 else ''}] JP: {(b.text or '')[:40]}")
            print(f"            PT: {u.get('pt', '')[:120]}")
        elif b.type in (702, 1301) or (b.type == 1400 and len(b.raw) >= 22):
            info = {702: f"salto → {u32(b.raw, 6)}", 1400: f"janela {u32(b.raw, 14)}–{u32(b.raw, 18)}" if len(b.raw) >= 22 else "",
                    1301: "1301"}[b.type]
            print(f"   JP@{j:<4} tipo {b.type} ({info})")
    print(f"  janela: as {cmax} falas JP após o 1301 (+1 para mostrar o limite):")
    nf, j = 0, i + 1
    while j < len(oj.blocks) and nf <= cmax:
        if oj.blocks[j].type in (100, 104):
            nf += 1
        linha(j); j += 1
    ins = sum(max(0, int(inv.get((cena, x), {}).get("caixas") or 1) - 1) for x in range(i + 1, dests[0]))
    print(f"  blocos inseridos pela tradução entre o 1301 e o destino {dests[0]}: {ins}")
    for d in dests:
        print(f"  em volta do destino {d}:")
        for x in range(max(i + 1, d - 3), min(d + 2, len(oj.blocks))):
            linha(x)
    print()
