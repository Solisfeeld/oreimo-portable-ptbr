#!/usr/bin/env python3
"""Preenche PT vazio de uma cena com a tradução de unidades idênticas já traduzidas.

Critério: mesmo texto JP e mesmo locutor (speaker_jp). Prefere unidades da mesma rota
(prefixo de 4 letras); se houver mais de uma tradução diferente, usa a mais frequente e
avisa. Só mexe em unidades sem PT; marca ST: rev1 e NT: "reaproveitado de <cena>@<n>".
Rotas paralelas (cenas A/G/T que repetem trechos) ficam consistentes.

Uso: python3 ferramentas/reaproveitar.py CENA [CENA...] [--min-chars 4]
"""
import argparse
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

CENAS = ROOT / "traducao" / "disco1" / "cenas"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cenas", nargs="+")
    ap.add_argument("--min-chars", type=int, default=4,
                    help="ignora falas JP mais curtas que isso (interjeições se traduzem no contexto)")
    a = ap.parse_args()
    idx = defaultdict(list)          # (jp, speaker) -> [(cena, n, pt)]
    for f in sorted(CENAS.glob("*.txt")):
        _s, ents = tradfile.parse(f)
        for e in ents:
            if e.pt:
                idx[(e.jp, e.speaker_jp)].append((f.stem, e.idx, e.pt))
    for sc in a.cenas:
        p = CENAS / f"{sc}.txt"
        s, ents = tradfile.parse(p)
        n = 0
        for e in ents:
            if e.pt or len(e.jp) < a.min_chars:
                continue
            cands = [c for c in idx.get((e.jp, e.speaker_jp), []) if c[0] != sc]
            if not cands:
                continue
            same = [c for c in cands if c[0][:4] == sc[:4]] or cands
            cnt = Counter(c[2] for c in same)
            pt, _k = cnt.most_common(1)[0]
            src = next(c for c in same if c[2] == pt)
            e.pt, e.st = pt, "rev1"
            nota = f"reaproveitado de {src[0]}@{src[1]}"
            if len(cnt) > 1:
                nota += f" (havia {len(cnt)} versões)"
                print(f"  aviso {sc}@{e.idx}: {len(cnt)} versões diferentes")
            e.nt = (e.nt + " " if e.nt else "") + nota
            n += 1
        p.write_text(tradfile.render(s, ents), encoding="utf-8")
        falt = sum(1 for e in ents if not e.pt)
        print(f"{sc}: {n} unidades reaproveitadas; faltam {falt}")


if __name__ == "__main__":
    main()
