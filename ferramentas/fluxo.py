#!/usr/bin/env python3
"""Grafo de fluxo entre cenas a partir dos blocos 703 (ir para a cena N, onde N é
o índice em first.dat/text/scriptname.txt). Gera traducao/discoN/fluxo_cenas.tsv
e imprime a sequência linear a partir de AKYO_0000A (seguindo o 1º destino).

Uso: python3 ferramentas/fluxo.py [--disco 1]
"""
import argparse
import gzip
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import oreimo_script as osc  # noqa: E402
from oreimo_core import gpda  # noqa: E402


def script_names(first_dat: bytes):
    t = next(e for e in gpda.parse_gpda(first_dat) if e.name == "text")
    tb = first_dat[t.data_offset:t.data_offset + t.data_size]
    for e in gpda.parse_gpda(tb):
        if e.name == "scriptname.txt":
            d = tb[e.data_offset:e.data_offset + e.data_size]
            if d[:2] == b"\x1f\x8b":
                d = gzip.decompress(d)
            return [ln.strip().replace(".txt", "") for ln in d.decode("cp932").splitlines() if ln.strip()]
    raise KeyError("scriptname.txt")


def graph(rd, names):
    g = {}
    for sc in rd.scene_names():
        o = osc.parse_obj(rd.obj(sc))
        title = next((b.text for b in o.blocks if b.type == 700), "")
        outs = []
        for i, b in enumerate(o.blocks):
            if b.type == 703:
                n = struct.unpack_from("<I", b.raw, 6)[0]
                outs.append((i, names[n] if n < len(names) else f"?{n}"))
        g[sc] = (title, outs)
    return g


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--disco", default="1")
    a = ap.parse_args()
    ext = ROOT / "build" / "extraido" / f"disco{a.disco}_jp"
    rd = osc.ResDat.load(ext / "RES.DAT")
    names = script_names((ext / "first.dat").read_bytes())
    g = graph(rd, names)
    out = ROOT / "traducao" / f"disco{a.disco}" / "fluxo_cenas.tsv"
    with open(out, "w", encoding="utf-8") as f:
        f.write("cena\ttitulo_jp\tdestinos (bloco:cena)\n")
        for sc, (title, outs) in g.items():
            f.write(f"{sc}\t{title}\t" + " ".join(f"{i}:{d}" for i, d in outs) + "\n")
    multi = {sc: o for sc, (t, o) in g.items() if len({d for _i, d in o}) > 1}
    print(f"{len(g)} cenas; {len(multi)} com mais de um destino (ramificações) -> {out}")
    seq, cur, seen = [], "AKYO_0000A", set()
    while cur in g and cur not in seen and len(seq) < 400:
        seen.add(cur)
        seq.append(cur)
        outs = g[cur][1]
        if not outs:
            break
        cur = outs[-1][1]
    print("Sequência (último destino de cada cena):", " → ".join(seq[:40]), "...")


if __name__ == "__main__":
    main()
