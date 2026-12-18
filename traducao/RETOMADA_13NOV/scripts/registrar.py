#!/usr/bin/env python3
"""Retomada 13/11: registra a leitura de um lote da fila ROMANCE restante (Claude, IA — não humano).

  registrar.py N achados.py [TAM=200]
achados.py: ACHADOS = {"CENA@IDX": (resultado, pt_proposto, fundamento)}; resultado CORRECAO | NOTA | SUGESTIVO (unidade que,
lida, mostrou conteúdo sexual/sugestivo com menor: sai da leitura semântica e fica só com verificação objetiva).
As demais unidades do lote ficam SEM DIVERGENCIA. Regravar um lote substitui as linhas dele.
"""
import csv, runpy, sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]
T = A / "_trabalho"


def main():
    n = int(sys.argv[1]); tam = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    ach = runpy.run_path(sys.argv[2])["ACHADOS"]
    fila = list(csv.DictReader(open(T / "fila_romance_restante.tsv", encoding="utf-8"), delimiter="\t"))
    lote = fila[(n - 1) * tam:n * tam]
    ch = {f"{f['cena']}@{f['idx']}" for f in lote}
    assert not set(ach) - ch, set(ach) - ch
    for k, (r, pt, fu) in ach.items():
        assert r in ("CORRECAO", "NOTA", "SUGESTIVO"), k
        assert r != "CORRECAO" or pt, k
    reg = T / "registro_romance_restante.tsv"
    antigas = [r for r in csv.DictReader(open(reg, encoding="utf-8"), delimiter="\t") if r["lote"] != str(n)] if reg.exists() else []
    novas = []
    for f in lote:
        k = f"{f['cena']}@{f['idx']}"
        r, pt, fu = ach.get(k, ("SEM DIVERGENCIA", "", "lido JP × PT com contexto (sentido, sujeito, negação/pergunta, registro, termos)"))
        novas.append({"lote": str(n), "cena": f["cena"], "idx": f["idx"], "resultado": r, "pt_proposto": pt, "fundamento": fu,
                      "revisor": "Claude (IA) — não humano", "data": "2026-11-13"})
    with open(reg, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(novas[0]), delimiter="\t", lineterminator="\n"); w.writeheader()
        w.writerows(sorted(antigas + novas, key=lambda r: (int(r["lote"]), r["cena"], int(r["idx"]))))
    (T / "lotes" / f"achados_{n:02d}.py").write_text(Path(sys.argv[2]).read_text(encoding="utf-8"), encoding="utf-8")
    from collections import Counter
    print(f"lote {n}: {len(novas)};", Counter(r["resultado"] for r in novas))


if __name__ == "__main__":
    main()
