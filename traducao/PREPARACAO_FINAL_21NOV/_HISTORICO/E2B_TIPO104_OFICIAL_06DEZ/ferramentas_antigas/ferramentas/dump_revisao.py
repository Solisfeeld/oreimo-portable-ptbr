"""Imprime JP / PT / ES (e NT) das unidades com PT, para a revisão linguística.
Uso: python3 ferramentas/dump_revisao.py CENA [CENA...] > arquivo.txt"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tradfile  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
for sc in sys.argv[1:]:
    s, ents = tradfile.parse(ROOT / "traducao" / "disco1" / "cenas" / f"{sc}.txt")
    print("=====", sc, len(ents))
    for e in ents:
        if not e.pt:
            continue
        es = " / ".join(x.split("「", 1)[-1].rstrip("」") for x in (e.es or [])).replace("＿", " ")
        print(f"@{e.idx} [{e.speaker_jp or ''}] {e.jp}\n  PT: {e.pt}" + (f"\n  ES: {es}" if es else "")
              + (f"\n  NT: {e.nt}" if e.nt else ""))
