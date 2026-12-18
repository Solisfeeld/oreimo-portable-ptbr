#!/usr/bin/env python3
"""Etapa gráfica (13/11): contexto de um balão de réplica nos arquivos de cena (só leitura).
  contexto_balao.py DISCO CENA BLOCO [antes] [depois]   -> falas JP/PT em volta do bloco (a janela 1400 fica em BLOCO)"""
import re
import sys
from pathlib import Path


def blocos(disco, cena):
    f = Path(f"/home/mike/Documentos/Oreimo/traducao/disco{disco}/cenas/{cena}.txt")
    out = []
    for b in re.split(r"\n(?=@\d+)", f.read_text(encoding="utf-8")):
        m = re.match(r"@(\d+)(.*)", b)
        if not m:
            continue
        d = {"n": int(m.group(1)), "cab": m.group(2).strip()}
        for l in b.split("\n"):
            for k in ("JP", "PT", "EN"):
                if l.startswith(k + ":"):
                    d[k] = l[len(k) + 1:].strip()
        out.append(d)
    return out


def contexto(disco, cena, bloco, antes=4, depois=3):
    bl = blocos(disco, cena)
    a = [b for b in bl if b["n"] < bloco][-antes:]
    d = [b for b in bl if b["n"] >= bloco][:depois]
    lin = []
    for b in a + [None] + d:
        if b is None:
            lin.append(f"   ---- janela de réplica @{bloco} ----"); continue
        loc = re.search(r"locutor=(\S+)", b["cab"])
        lin.append(f"   @{b['n']} {loc.group(1) if loc else 'narr'}: {b.get('JP', '')[:95]}  ||  {b.get('PT', '')[:95]}")
    return "\n".join(lin)


if __name__ == "__main__":
    print(contexto(sys.argv[1], sys.argv[2], int(sys.argv[3]), *(int(x) for x in sys.argv[4:6])))
