#!/usr/bin/env python3
"""Fase 14 (somente leitura): Álbum do Disco 2 — título JP → CGs (índices de AlbumList.txt = posição em image_event) →
cenas onde a CG aparece (cópia script/<CENA>/000/CGxxx.gim) → escopo de conteúdo dessas cenas (Fase 13, base_2610:
COMPLETA/OBJETIVA/DOCUMENTADA; cenas fora das 2.610 = já oficiais) e título de cena (bloco 700, JP/PT da raiz da Fase 14).
Saída: _trabalho/album_mapa.json
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
from oreimo_core import gpda  # noqa: E402
import tradfile  # noqa: E402

F14 = Path(__file__).resolve().parents[1]
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"


def walk(blob, c=""):
    for x in gpda.parse_gpda(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]
        n = f"{c}/{x.name.strip()}" if c else x.name.strip()
        if d[:4] == b"GPDA":
            yield from walk(d, n)
        else:
            yield n


def main():
    res = (ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes()
    off, sz = gpda.find_path(res, ["omake", "omake_cg", "data", "AlbumList.txt"])
    linhas = [l for l in res[off:off + sz].decode("cp932").splitlines() if l.startswith('"')]
    ev, cg_cenas = [], collections.defaultdict(set)
    for n in walk(res):
        p = n.split("/")
        if p[0] == "image_event":
            ev.append(p[-1].replace(".gz", "").replace(".gim", ""))
        elif p[0] == "script" and re.match(r"CG\d", p[-1]):
            cg_cenas[p[-1].replace(".gz", "").replace(".gim", "")].add(p[1])
    base = collections.defaultdict(collections.Counter)
    motivos = collections.defaultdict(collections.Counter)
    for l in (AP / "FASE13_REVISAO_EDITORIAL_AUTONOMA/_trabalho/base_2610.tsv").read_text(encoding="utf-8").split("\n")[1:]:
        if l:
            c = l.split("\t")
            base[c[0]][c[2]] += 1
            motivos[c[0]][c[6]] += 1
    titulos = {}
    for p in (ROOT / "build/fase14/raiz/traducao/disco2/cenas").glob("*.txt"):
        for u in tradfile.parse(p)[1]:
            if u.type == 700:
                titulos[p.stem] = (u.jp, u.pt)
    out = []
    for k, l in enumerate(linhas):
        fim = l.index('"', 1)
        jp = l[1:fim]
        idx = [int(x) for x in re.findall(r"\((\d+)\)", l[fim:])]
        cgs = [ev[i] for i in idx if i < len(ev)][:-2] if len(idx) > 2 else []
        # os dois últimos índices de cada linha são miniaturas (0,1), (2,3)…: ficam fora
        cgs = [ev[i] for i in idx[:-2]]
        cenas = sorted(set().union(*[cg_cenas.get(c, set()) for c in cgs])) if cgs else []
        out.append({"n": k, "jp": jp, "cgs": cgs, "cenas": [
            {"cena": c, "escopo_2610": dict(base.get(c, {})) or "fora das 2.610 (já oficial)",
             "motivos": dict(motivos.get(c, {})), "titulo": titulos.get(c)} for c in cenas]})
    (F14 / "_trabalho/album_mapa.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for o in out:
        print(o["n"], o["jp"], o["cgs"], [(c["cena"], c["escopo_2610"] if isinstance(c["escopo_2610"], str) else
                                           "/".join(f"{a}:{b}" for a, b in c["escopo_2610"].items())) for c in o["cenas"]])


if __name__ == "__main__":
    main()
