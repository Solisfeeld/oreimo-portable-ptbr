#!/usr/bin/env python3
"""Auditoria final do Disco 1: reclassifica as 4.095 unidades FORA DO ESCOPO de 06/11 (somente leitura do projeto).

Critério (RELATORIO_GERAL §4, refinado na Fase 13): romance/namoro/ciúme/declaração podem ser lidos e revisados;
conteúdo sexual ou sugestivo envolvendo personagens menores de idade NÃO recebe revisão semântica (só checagens técnicas).
Classificação conservadora, por unidade:
  SUGESTIVO  -> motivo de 06/11 com termo sexual/corporal  OU  JP da própria unidade com termo sexual/corporal
  ROMANCE    -> demais (romance, namoro, ciúme, casamento, triagem mecânica de 付き合/結婚/告白/恋人/キス, marcador no JP)
Saídas em triagem_fora/: classificacao_fora.tsv (todas as 4.095) e fila_romance.tsv (fila de leitura).
Fila de leitura ROMANCE: triagem mecânica com "NÃO contém"/"conferir" + todo sinal objetivo do inventário (inclusive negação)
+ amostra estratificada de 5 % por rota (mín. 10), semente 20261110.
"""
import collections, csv, random, re
from pathlib import Path

A = Path(__file__).resolve().parents[1]
P = A.parents[2]
csv.field_size_limit(10 ** 8)
SUG_MOTIVO = re.compile(r"sexual|sexualiz|calcinha|banho|chuveiro|voyeur|love hotel|libido|coxas|maiô|sem roupa|íntimas|\+18|ヤる|"
                        r"duplo sentido|medidas|provocante|indecente|fetiche|suor|crianças|corpo|corporal|toque físico|contato físico|"
                        r"colo |colo oferecido|intimidade|erótic|assédio|host|neve virgem|rosto colado", re.I)
SUG_JP = re.compile(r"裸|パンツ|下着|胸|おっぱい|エロ|エッチ|えっち|風呂|シャワー|ブラ|乳|尻|太もも|太腿|股|脱|セクハラ|変態|水着|ラブホ|"
                    r"処女|童貞|夜這い|いやらしい|やらしい|ヤる|ヤら|押し倒|色仕掛|誘惑|発情|性的|１８禁|18禁|エ口")


def main():
    oc = [x for x in csv.DictReader(open(A.parent / "auditoria_fidelidade/ocorrencias.tsv", encoding="utf-8"), delimiter="\t")
          if x["ESTADO"].startswith("FORA")]
    inv = {(u["cena"], u["idx"]): u for u in csv.DictReader(open(A / "_trabalho/inventario_d1.tsv", encoding="utf-8"), delimiter="\t")}
    out, fila = [], []
    for x in oc:
        u = inv[(x["CENA"], x["IDX"])]
        m1, m2 = SUG_MOTIVO.search(x["MOTIVO"]), SUG_JP.search(u["jp"])
        classe = "SUGESTIVO" if (m1 or m2) else "ROMANCE"
        base = ("motivo 06/11: " + m1.group(0) if m1 else "") + ("; " if m1 and m2 else "") + ("JP: " + m2.group(0) if m2 else "")
        out.append({"cena": x["CENA"], "idx": x["IDX"], "classe": classe, "base_classificacao": base or "romance sem termo sexual/corporal",
                    "motivo_0611": x["MOTIVO"] or x["CLASSIFICACAO"], "sinais_inventario": u["sinais"]})
    rnd = random.Random(20261110)
    rom = [o for o in out if o["classe"] == "ROMANCE"]
    vistos = set()

    def add(o, motivo):
        k = (o["cena"], o["idx"])
        if k not in vistos:
            vistos.add(k); fila.append({"cena": o["cena"], "idx": o["idx"], "motivo": motivo})
    for o in rom:
        if "NÃO contém" in o["motivo_0611"] or "conferir" in o["motivo_0611"]:
            add(o, "triagem 06/11: " + o["motivo_0611"][-60:])
    for o in rom:
        s = [t.strip() for t in o["sinais_inventario"].split(" | ") if t.strip()]
        if s:
            add(o, "sinal objetivo: " + "; ".join(s)[:100])
    por = collections.defaultdict(list)
    for o in rom:
        if (o["cena"], o["idx"]) not in vistos:
            por[o["cena"][:4]].append(o)
    for r, lst in sorted(por.items()):
        for o in rnd.sample(lst, min(len(lst), max(10, round(len(lst) * 0.05)))):
            add(o, f"amostra 5 % ROMANCE rota {r}")
    ordem = {k: i for i, k in enumerate(inv)}
    fila.sort(key=lambda f: ordem[(f["cena"], f["idx"])])
    D = A / "triagem_fora"
    for nome, rows in (("classificacao_fora.tsv", out), ("fila_romance.tsv", fila)):
        with open(D / nome, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print("classes:", collections.Counter(o["classe"] for o in out))
    print("fila romance:", len(fila), collections.Counter(f["motivo"].split(":")[0][:22] for f in fila))


if __name__ == "__main__":
    main()
