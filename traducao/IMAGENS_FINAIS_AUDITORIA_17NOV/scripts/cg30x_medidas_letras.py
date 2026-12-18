#!/usr/bin/env python3
"""Medidas numéricas das letras PT-BR de um arquivo CG30x × letras da composição original JP (20/11). Só leitura.
Por letra (máscara branca w, linha de base = 0): topo e base do CORPO com tinta > 0,5 e > 0,85 (sinais — acento, til, cedilha — ficam
fora: são medidos à parte, separados do corpo por linha vazia), largura do núcleo (> 0,5), espessura da haste/traço (soma de w na linha
do meio do corpo, por traço), "peso" = tinta total (soma de w) do corpo. Saída: candidatas/_testes_CG30x/<CG>_medidas_letras.tsv
  build/venv/bin/python cg30x_medidas_letras.py CG305A
"""
import csv, json, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402

BASE = 15


def medir(w):
    linhas = np.where((w > 0.5).any(1))[0]; blocos = np.split(linhas, np.where(np.diff(linhas) > 1)[0] + 1)
    corpo = max(blocos, key=len); sinais = [b for b in blocos if b is not corpo]
    wc = np.zeros_like(w); wc[corpo[0]:corpo[-1] + 1] = w[corpo[0]:corpo[-1] + 1]
    l85 = np.where((wc > 0.85).any(1))[0]
    if not len(l85):
        l85 = np.where((wc >= 0.8 * wc.max()).any(1))[0]
    cols = np.where((wc > 0.5).any(0))[0]
    meio = (corpo[0] + corpo[-1]) // 2; tr = []; n = 0.0
    for v in list(wc[meio]) + [0]:
        if v > 0.12:
            n += v
        elif n:
            tr.append(round(n, 2)); n = 0.0
    return dict(topo05=int(corpo[0] - BASE), base05=int(corpo[-1] - BASE), topo085=int(l85[0] - BASE), base085=int(l85[-1] - BASE),
                largura=int(cols.max() - cols.min() + 1), tracos=tr, tinta=round(float(wc.sum()), 1),
                sinais=[[int(b[0] - BASE), int(b[-1] - BASE)] for b in sinais])


def main(N):
    info = json.load(open(C.TST / f"{N}_pt_manual.json")); g = np.load(C.TST / f"{N}_pt_manual_glifos.npz")
    M = np.load(C.TST / "mascaras.npz"); mi = json.load(open(C.TST / "mascaras.json"))
    ref = {}
    for k in ("CP", "AS", "AI"):
        w = M[k]; off = 15 - P.BASE_MASC[k]
        for c, a, z, nuc, iso in P.segmentar(w, mi[k]["texto"]):
            if c in ref or iso < 1:                     # só exemplares isolados (sem letra vizinha colada)
                continue
            wn = np.zeros((P.ALT + 2, nuc[1] - nuc[0] + 3))
            for rr in range(w.shape[0]):
                if 0 <= rr + off < P.ALT + 2:
                    wn[rr + off] = w[rr, nuc[0] - 1:nuc[1] + 2]
            ref[c] = medir(wn)
    ANALOGO = {"M": "C", "H": "C", "K": "C", "V": "A", "d": "o", "l": "h", "k": "h", "ç": "c", "ó": "o", "ã": "a", "ú": "u"}
    linhas = []
    for faixa in ("superior", "inferior"):
        vistos = set()
        for c, x in info[faixa]["letras"]:
            if c in vistos:
                continue
            vistos.add(c); m = medir(g[f"c{ord(c)}"]); r = ref.get(c) or ref.get(ANALOGO.get(c, ""), {})
            linhas.append([faixa, c, x, f"{m['topo05']}…{m['base05']}", f"{m['topo085']}…{m['base085']}", m["largura"], m["tracos"], m["tinta"], m["sinais"] or "—",
                           ("= JP" if c in ref else f"JP '{ANALOGO.get(c, '?')}'"), f"{r.get('topo05')}…{r.get('base05')}", f"{r.get('topo085')}…{r.get('base085')}",
                           r.get("largura"), r.get("tracos"), r.get("tinta")])
    cab = ["faixa", "letra", "x", "corpo >0,5 (topo…base)", "corpo >0,85", "largura", "traços na linha do meio", "tinta do corpo", "sinal (linhas)",
           "referência", "ref corpo >0,5", "ref corpo >0,85", "ref largura", "ref traços", "ref tinta"]
    with open(C.TST / f"{N}_medidas_letras.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(cab); w.writerows(linhas)
    for L in linhas:
        print(" | ".join(str(v) for v in L))


if __name__ == "__main__":
    main(sys.argv[1])
