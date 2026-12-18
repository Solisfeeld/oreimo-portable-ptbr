#!/usr/bin/env python3
"""Fase 14 (somente leitura): contexto de cada janela de réplica (falas antes do bloco 1400 e depois do destino COM réplica),
JP + PT da raiz isolada da Fase 14. Uso: contexto_baloes.py IMAGEM [IMAGEM...]"""
import json, sys
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import oreimo_script as osc, tradfile
F14 = Path(__file__).resolve().parents[1]
m = json.loads((F14 / "_trabalho/mapa_baloes.json").read_text(encoding="utf-8"))
rd = osc.ResDat((ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes())
vistos = set()
for j in m["janelas"]:
    if j["imagem"] not in sys.argv[1:] or j["imagem"] in vistos:
        continue
    vistos.add(j["imagem"])
    ob = osc.parse_obj(rd.obj(j["cena"]))
    pt = {u.idx: u.pt for u in tradfile.parse(ROOT / f"build/fase14/raiz/traducao/disco2/cenas/{j['cena']}.txt")[1]}
    print(f"== {j['imagem']} ({j['cena']} 1400@{j['bloco']} com->{j['com']} sem->{j['sem']})")
    idxs = [i for i in range(max(0, j["bloco"] - 40), j["bloco"]) if ob.blocks[i].type == 100][-6:]
    idxs += [i for i in range(j["com"], j["sem"]) if ob.blocks[i].type == 100][:5]
    for i in idxs:
        print(f"  {'>' if i >= j['com'] else ' '}@{i} {ob.blocks[i].text} || {pt.get(i)}")
