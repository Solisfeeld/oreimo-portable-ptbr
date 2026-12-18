"""Marca como revisadas (ST: rev1 -> ok) as unidades com PT das cenas dadas.

Uso: python3 ferramentas/marcar_revisado.py CENA [CENA...]
Só use depois da revisão linguística da cena (CLAUDE.md, "Revisão linguística").
Unidades em `duvida` não são tocadas; unidades sem PT são ignoradas.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tradfile  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main(scenes):
    for sc in scenes:
        p = ROOT / "traducao" / "disco1" / "cenas" / f"{sc}.txt"
        s, ents = tradfile.parse(p)
        n = dv = 0
        for e in ents:
            if not e.pt:
                continue
            if e.st == "duvida":
                dv += 1
            elif e.st != "ok":
                e.st = "ok"
                n += 1
        p.write_text(tradfile.render(s, ents), encoding="utf-8")
        print(f"{sc}: {n} marcadas ok; {dv} em dúvida mantidas")


if __name__ == "__main__":
    main(sys.argv[1:])
