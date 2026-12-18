#!/usr/bin/env python3
"""AG11/A6 — compara, unidade por unidade, as cenas vigentes do D2 com as árvores da F13 e da F14
e com o INVENTARIO_A6_2567.tsv. Só leitura. Não imprime o texto PT das unidades reservadas (só hashes).

Saídas (em traducao/AUDITORIA_GLOBAL_06DEZ/AG11_A6_reprodutibilidade/):
  COMPARACAO_UNIDADES_VIGENTE_F13_F14.tsv  — uma linha por unidade que difere em qualquer campo
  RESUMO_COMPARACAO.txt
"""
import collections
import csv
import hashlib
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ / "ferramentas"))
import tradfile  # noqa: E402

SAIDA = RAIZ / "traducao/AUDITORIA_GLOBAL_06DEZ/AG11_A6_reprodutibilidade"
ARVORES = {
    "vig": RAIZ / "traducao/disco2/cenas",
    "f13": RAIZ / "build/fase13/raiz/traducao/disco2/cenas",
    "f14": RAIZ / "build/fase14/raiz/traducao/disco2/cenas",
}
INV = RAIZ / "traducao/PREPARACAO_FINAL_21NOV/INVENTARIO_A6_2567.tsv"


def h(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def carregar(d):
    out = {}
    for p in sorted(d.glob("*.txt")):
        cena, ents = tradfile.parse(p)
        out[p.stem] = {e.idx: e for e in ents}
    return out


def main():
    dados = {k: carregar(v) for k, v in ARVORES.items()}
    inv = {}
    with open(INV, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            inv[(r["cena"], int(r["idx"]))] = r
    cont = collections.Counter()
    linhas = []
    cenas = sorted(set(dados["vig"]) | set(dados["f13"]) | set(dados["f14"]))
    for c in cenas:
        for k in ("vig", "f13", "f14"):
            if c not in dados[k]:
                cont[f"cena_ausente_{k}"] += 1
        idxs = sorted(set().union(*(dados[k].get(c, {}).keys() for k in dados)))
        for i in idxs:
            ev, e13, e14 = (dados[k].get(c, {}).get(i) for k in ("vig", "f13", "f14"))
            cont["unidades"] += 1
            if not (ev and e13 and e14):
                cont["unidade_ausente_em_alguma_arvore"] += 1
                linhas.append([c, i, "AUSENTE", "", "", "", "", "", "", "", ""])
                continue
            dif = []
            if (ev.jp, ev.type, ev.msg_id, ev.speaker_jp) != (e14.jp, e14.type, e14.msg_id, e14.speaker_jp):
                dif.append("cabecalho/JP")
            if ev.en != e14.en:
                dif.append("EN")
            if ev.pt != e14.pt:
                dif.append("PT")
            if ev.nt != e14.nt:
                dif.append("NT")
            if ev.st != e14.st:
                dif.append("ST")
            noinv = (c, i) in inv
            if noinv:
                cont["no_inventario"] += 1
            if not dif and not noinv:
                continue
            if ev.pt == "" and e14.pt != "":
                cat = "VAZIO_VIG__PT_F14"
            elif ev.pt != "" and e14.pt == "":
                cat = "PT_VIG__VAZIO_F14"
            elif ev.pt != e14.pt:
                cat = "PT_DIFERENTE"
            elif dif:
                cat = "PT_IGUAL_OUTRO_CAMPO_DIFERE"
            else:
                cat = "IGUAL"
            cont[f"cat_{cat}"] += 1
            if noinv:
                cont[f"inv_cat_{cat}"] += 1
                ok_hash = h(e14.pt) == inv[(c, i)]["sha256_pt"]
                cont[f"inv_hash_f14_{'OK' if ok_hash else 'DIFERENTE'}"] += 1
                ok13 = h(e13.pt) == inv[(c, i)]["sha256_pt"]
                cont[f"inv_hash_f13_{'OK' if ok13 else 'DIFERENTE'}"] += 1
            else:
                cont[f"fora_inv_cat_{cat}"] += 1
            linhas.append([c, i, cat, "sim" if noinv else "não", ",".join(dif), ev.kind,
                           "vazio" if not ev.pt else h(ev.pt)[:16],
                           "vazio" if not e13.pt else h(e13.pt)[:16],
                           "vazio" if not e14.pt else h(e14.pt)[:16],
                           ev.st, e14.st])
    SAIDA.mkdir(parents=True, exist_ok=True)
    with open(SAIDA / "COMPARACAO_UNIDADES_VIGENTE_F13_F14.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["cena", "idx", "categoria", "no_inventario_A6", "campos_diferentes_vig_x_f14", "tipo",
                    "sha_pt_vig16", "sha_pt_f13_16", "sha_pt_f14_16", "st_vig", "st_f14"])
        w.writerows(linhas)
    cenas_inv = {c for c, _ in inv}
    txt = [f"cenas: vig {len(dados['vig'])}, f13 {len(dados['f13'])}, f14 {len(dados['f14'])}",
           f"inventario A6: {len(inv)} unidades em {len(cenas_inv)} cenas"]
    txt += [f"{k}: {v}" for k, v in sorted(cont.items())]
    (SAIDA / "RESUMO_COMPARACAO.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
    print("\n".join(txt))


if __name__ == "__main__":
    main()
