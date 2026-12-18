#!/usr/bin/env python3
"""Auditoria JP × EN × PT-BR (17/11) — PASSO 4: estado REAL no último build PT de cada disco (não no inventário).
D1: build/d1retomada/raiz/build/saida/RES.DAT (candidata de 13/11); D2: build/fase14/raiz/build/saida/RES.DAT (F14, 10/11).
Para cada textura em que o EN difere do JP (estado_d*.tsv), compara o conteúdo no build PT com o JP, em TODOS os caminhos:
  PT_ALTERADA (≠ JP em todos os caminhos) · JP_NO_BUILD (= JP em todos) · MISTO (alguns caminhos sim, outros não)
  build/venv/bin/python estado_build_pt.py   → dados/estado_d{1,2}.tsv (coluna nova build_pt) e dados/png/d{n}/pt/
"""
import csv, gzip, hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(ROOT / "ferramentas"))
from levantar_texturas import walk  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
BUILD = {"1": ROOT / "build/d1retomada/raiz/build/saida/RES.DAT", "2": ROOT / "build/fase14/raiz/build/saida/RES.DAT"}


def main():
    for d in ("1", "2"):
        ents = []
        walk(BUILD[d].read_bytes(), "", ents)
        pt = {}
        pngdir = OUT / f"dados/png/d{d}/pt"; pngdir.mkdir(parents=True, exist_ok=True)
        cache = {}
        for p, nm, raw, _ in ents:
            hb = hashlib.md5(raw).hexdigest()
            if hb not in cache:
                with gim2png(raw, SimpleNamespace(verbose=False)) as im:
                    a = np.array(im.convert("RGBA"))
                vis = np.where(a[..., 3:] == 0, 0, a)
                hp = hashlib.md5(vis.tobytes() + str(a.shape).encode()).hexdigest()
                if not (pngdir / f"{hp}.png").exists():
                    Image.fromarray(a, "RGBA").save(pngdir / f"{hp}.png")
                cache[hb] = hp
            pt[p] = cache[hb]
        jp = {e["caminho"]: e["px"] for e in json.load(open(OUT / f"dados/texturas_d{d}.json"))["jp"]}
        rows = list(csv.DictReader(open(OUT / f"dados/estado_d{d}.tsv", encoding="utf-8"), delimiter="\t"))
        por_nome = {}
        for c in jp:
            por_nome.setdefault(c.split("/")[0] + "/" + c.split("/")[-1], []).append(c)
            por_nome.setdefault(c.split("/")[-1], []).append(c)
        for r in rows:
            cams = [c for c in por_nome.get(r["chave"], []) if c.split("/")[0] == r["chave"].split("/")[0]] or por_nome.get(r["nome"], [])
            iguais = [c for c in cams if pt.get(c) == jp[c]]
            r["build_pt"] = ("JP_NO_BUILD" if len(iguais) == len(cams) else ("PT_ALTERADA" if not iguais else f"MISTO {len(iguais)}/{len(cams)} = JP"))
            ex = next((c for c in cams if pt.get(c) != jp[c]), cams[0] if cams else None)
            r["png_build_pt"] = f"dados/png/d{d}/pt/{pt[ex]}.png" if ex and ex in pt else ""
        campos = list(rows[0])
        with open(OUT / f"dados/estado_d{d}.tsv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t"); w.writeheader(); w.writerows(rows)
        from collections import Counter
        print(f"D{d}: build PT →", Counter(r["build_pt"].split(" ")[0] for r in rows))
        for r in rows:
            if r["classe_proposta"] != "RESOLVIDO" or r["build_pt"] != "PT_ALTERADA":
                print(f"   {r['chave']:<32} {r['classe_proposta']:<10} build: {r['build_pt']:<16} manifesto: {'sim' if r['pt_fonte'] == 'manifesto' else 'não'}")


if __name__ == "__main__":
    main()
