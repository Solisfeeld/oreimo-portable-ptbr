#!/usr/bin/env python3
"""AG06 — Dicas da Lista O.R.E.: texto PT por cima do ícone 128 (auditoria, 06/12/2026). Só leitura; não altera nenhum arquivo vigente.

Regra do original (medida no JP D2 em software 1×, sessão s19; ver LEIA-ME da pasta AG06):
  linhas 1–4 da página ficam ao lado do ícone (até y≈165) e terminam antes de x≈295 → ≤ LIM_CURTA unidades;
  linhas 5–7 ficam abaixo do ícone e podem ir até x≈440 → ≤ LIM_LONGA unidades; no máximo 7 linhas por página.
Unidades = `construir.width` (mesma régua do build; 1 unidade ≈ 0,656 px na tela das Dicas, calibrado na captura PT do No. 50).

Saída: TSV com, por página (linha do envpsp): disco, token, linhas e larguras JP/EN/PT, quantas linhas PT 1–4 invadem o ícone,
e uma SIMULAÇÃO de requebra gulosa (só para medir a viabilidade; NÃO é proposta de texto: quebras finais exigem revisão humana).
Uso: auditar_dicas_icone.py SAIDA.tsv
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir as c  # noqa: E402

LIM_CURTA = 360     # (295 − 57) / 0,656 ≈ 363, com 3 de folga
LIM_LONGA = 580     # (440 − 57) / 0,656 ≈ 584
N_CURTAS, N_MAX = 4, 7
FAIXAS = {1: (2520, 2732), 2: (2588, 2787)}     # tokens da lista O.R.E. em cada envpsp (antes de "O.R.E.リスト")


def larg(s):
    return c.width(s, False)


def requebra(texto):
    """Quebra gulosa com limites por linha (4 curtas, depois longas). Devolve a lista de linhas."""
    palavras = texto.replace("_", " ").split()
    linhas, cur = [], []
    for w in palavras:
        lim = LIM_CURTA if len(linhas) < N_CURTAS else LIM_LONGA
        if cur and larg(" ".join(cur + [w])) > lim:
            linhas.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        linhas.append(" ".join(cur))
    return linhas


def main():
    saida = Path(sys.argv[1])
    cab = ["disco", "token", "linhas_jp", "jp_max_1a4", "jp_max_5a7", "jp_1a4_acima_lim", "linhas_en", "en_1a4_acima_lim",
           "linhas_pt", "pt_max_1a4", "pt_1a4_acima_lim", "simul_linhas", "simul_cabe_7", "pt_atual", "simul_texto_NAO_REVISADO"]
    res = []
    for disco, (t0, t1) in FAIXAS.items():
        rows = list(csv.reader(open(ROOT / f"traducao/disco{disco}/sistema/envpsp.tsv", encoding="utf-8"), delimiter="\t"))
        h = rows[0]
        ij, ie, ip = h.index("jp"), h.index("en"), h.index("pt")
        for r in rows[1:]:
            if not r[0].isdigit() or not (t0 <= int(r[0]) < t1) or r[ij].count("_") < 2:
                continue
            jl, el, pl = r[ij].split("_"), r[ie].split("_"), r[ip].split("_")
            wj, we, wp = [larg(x) for x in jl], [larg(x) for x in el], [larg(x) for x in pl]
            sim = requebra(r[ip]) if r[ip].strip() else []
            res.append([disco, r[0], len(jl), max(wj[:4]), max(wj[4:] or [0]), sum(x > LIM_CURTA for x in wj[:4]), len(el),
                        sum(x > LIM_CURTA for x in we[:4]), len(pl), max(wp[:4]), sum(x > LIM_CURTA for x in wp[:4]),
                        len(sim), "sim" if len(sim) <= N_MAX else "NAO", r[ip], "_".join(sim)])
    with open(saida, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(res)
    for d in (1, 2):
        R = [x for x in res if x[0] == d]
        print(f"D{d}: {len(R)} páginas | JP com linha 1–4 > {LIM_CURTA}: {sum(x[5] > 0 for x in R)} | "
              f"EN: {sum(x[7] > 0 for x in R)} | PT: {sum(x[10] > 0 for x in R)} (linhas invasoras {sum(x[10] for x in R)}) | "
              f"requebra simulada cabe em 7 linhas: {sum(x[12] == 'sim' for x in R)}/{sum(1 for x in R if x[13].strip())}")


if __name__ == "__main__":
    main()
