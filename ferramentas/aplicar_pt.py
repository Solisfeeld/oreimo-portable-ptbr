"""Aplica PT/NT a arquivos de cena a partir de um arquivo Python que define
T = {"CENA": {"pt": {idx: texto}, "nt": {idx: texto}}}.
Uso: python3 ferramentas/aplicar_pt.py dados.py"""
import runpy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tradfile  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
T = runpy.run_path(sys.argv[1])["T"]
for sc, d in T.items():
    disco = "2" if sc.startswith("_") else "1"   # as cenas do Disco 2 começam com "_"
    p = ROOT / "traducao" / f"disco{disco}" / "cenas" / f"{sc}.txt"
    s, ents = tradfile.parse(p)
    P = {int(k): v for k, v in d.get("pt", {}).items()}
    N = {int(k): v for k, v in d.get("nt", {}).items()}
    import re
    for e in ents:
        if e.idx in P:
            if not e.pt:
                e.st = "rev1"
            e.pt = P[e.idx]
            if disco == "2" and re.fullmatch(r"…+", e.jp) and re.fullmatch(r"\.+", e.pt):
                e.pt = "." * (3 * len(e.jp))   # fala só de reticências: 3 pontos por "…" (padrão medido no Disco 1)
        if e.idx in N:
            e.nt = N[e.idx]
    print(sc, "sem PT:", [e.idx for e in ents if not e.pt])
    p.write_text(tradfile.render(s, ents), encoding="utf-8")
