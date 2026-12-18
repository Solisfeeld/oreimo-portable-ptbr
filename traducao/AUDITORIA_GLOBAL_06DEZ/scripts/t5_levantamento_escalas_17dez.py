#!/usr/bin/env python3
"""T-5, novo critério (17/12/2026; PROMPT_MIKE_17DEZ_T5_NOVO_CRITERIO_ESCALA_100.md). Só leitura; nada é alterado.

1. Levantamento das escalas ｛N：…｝ nos diálogos JP, EN e PT dos dois discos:
   - JP e EN: OBJ originais extraídos (build/extraido/discoN_{jp,en}/RES.DAT), todos os blocos de texto;
   - PT: arquivos de cena oficiais (traducao/discoN/cenas), unidade a unidade.
2. Simulação da padronização em 100 % do PT, com a quebra do construtor vigente (construir.layout, fonte atual):
   - nº de caixas e de linhas antes × depois;
   - largura máxima de linha (limite 480);
   - quebras manuais ＿ que, a 100 %, deixam de ser necessárias (a palavra seguinte caberia na linha);
   - espaços duplos; reduções (< 100) que, a 100 %, alargam o texto.
Saídas em AG/T5_ESCALA_100_17DEZ/:
- OBJ_JP_EN_blocos.tsv: todo bloco com escala nos OBJ JP/EN;
- UNIDADES_PT.tsv: toda unidade com escala no JP ou no PT, com JP/EN/PT, a simulação e as marcas;
- RESUMO.json.
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402
import oreimo_script as osc  # noqa: E402
import tradfile  # noqa: E402

OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T5_ESCALA_100_17DEZ"
ESC = re.compile(r"｛(\d+)：([^｝]*)｝")
CMD = re.compile(r"｛([^：｝]*)：")
LB, BB, MAXW = "＿", "¶", construir.MAX_WIDTH


def escalas(t):
    return [int(m.group(1)) for m in ESC.finditer(t or "")]


def padronizar(t):
    return ESC.sub(lambda m: m.group(2), t)


def quebras_desnecessarias(t, fala):
    """＿ manuais que, sem a escala, já não são necessárias: a 1ª palavra depois do ＿ caberia no fim da linha anterior"""
    out = []
    partes = t.replace(BB, LB).split(LB)
    for i in range(len(partes) - 1):
        antes = construir.layout(partes[i], fala)
        if not antes or not antes[-1]:
            continue
        ult = antes[-1][-1]
        prox = partes[i + 1].strip().split(" ")[0] if partes[i + 1].strip() else ""
        if prox and construir.width(ult + " " + prox, fala) <= MAXW:
            out.append(f"＿ após «{ult[-25:]}» (cabe «{prox}»)")
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    resumo = {"criterio": "escala ｛N：…｝ ≠ 100 (o ｛100：｝ explícito também é listado)", "discos": {}}
    # --- 1. OBJ JP/EN: todos os blocos (diálogo e outros) com escala
    with open(OUT / "OBJ_JP_EN_blocos.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
        w.writerow(["disco", "lingua", "cena", "bloco", "tipo", "escalas", "texto"])
        for d in "12":
            for lg in ("jp", "en"):
                rd = osc.ResDat.load(ROOT / f"build/extraido/disco{d}_{lg}/RES.DAT")
                cont, cmds, tipos, blocos = Counter(), Counter(), Counter(), 0
                for n in rd.scene_names():
                    try:
                        o = osc.parse_obj(rd.obj(n))
                    except Exception:
                        continue
                    for i, b in enumerate(o.blocks):
                        if b.text and "｛" in b.text:
                            for m in CMD.finditer(b.text):
                                cmds[m.group(1)] += 1
                            es = escalas(b.text)
                            if es:
                                blocos += 1; tipos[b.type] += 1; cont.update(es)
                                w.writerow([d, lg, n, i, b.type, ",".join(map(str, es)), b.text])
                resumo["discos"].setdefault(d, {})[f"OBJ_{lg}"] = {"blocos_com_escala": blocos, "por_tipo": dict(tipos),
                                                                   "ocorrencias_por_escala": dict(sorted(cont.items())),
                                                                   "comandos_｛X：｝": dict(cmds)}
    # --- 2. unidades PT (arquivos de cena oficiais)
    marcas_tot = Counter()
    with open(OUT / "UNIDADES_PT.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
        w.writerow(["disco", "cena", "idx", "tipo", "locutor", "escalas_JP", "escalas_EN", "escalas_PT", "caixas_PT_vigente",
                    "linhas_PT_vigente", "caixas_PT_100", "linhas_PT_100", "larg_max_100", "marcas", "JP", "EN", "PT_vigente", "PT_100"])
        for d in "12":
            uni, com_jp, com_pt, pt_cont, so_jp, so_pt = 0, 0, 0, Counter(), [], []
            for p in sorted((ROOT / f"traducao/disco{d}/cenas").glob("*.txt")):
                for e in tradfile.parse(p)[1]:
                    if e.type not in (100, 104) or not e.pt:
                        continue
                    uni += 1
                    ej, ee, ep = escalas(e.jp), [x for t in e.en for x in escalas(t)], escalas(e.pt)
                    if not (ej or ep):
                        continue
                    com_jp += bool(ej); com_pt += bool(ep); pt_cont.update(ep)
                    if ej and not ep:
                        so_jp.append(f"{p.stem}@{e.idx}")
                    if ep and not ej:
                        so_pt.append(f"{p.stem}@{e.idx}")
                    fala = bool(e.speaker_jp)
                    std = padronizar(e.pt)
                    a, b = construir.layout(e.pt, fala), construir.layout(std, fala)
                    lw = max((construir.width(ln, fala) for cx in b for ln in cx), default=0)
                    marcas = []
                    if len(b) > len(a):
                        marcas.append("CAIXA_NOVA")
                    if len(b) < len(a):
                        marcas.append("menos_caixas")
                    if lw > MAXW:
                        marcas.append("LARGURA>480")
                    if "  " in std:
                        marcas.append("espaco_duplo")
                    if any(x < 100 for x in ep):
                        marcas.append("reducao<100")
                    q = quebras_desnecessarias(std, fala) if LB in std else []
                    if q:
                        marcas.append("＿_manual_dispensavel: " + "; ".join(q))
                    if any(sum(1 for _ in cx) == 3 and any(x > 100 for x in escalas(cx[2])) for cx in a):
                        marcas.append("AG22_3a_linha_ampliada_no_vigente")
                    for m in marcas:
                        marcas_tot[m.split(":")[0]] += 1
                    w.writerow([d, p.stem, e.idx, e.type, e.speaker_jp or "", ",".join(map(str, ej)), ",".join(map(str, ee)),
                                ",".join(map(str, ep)), len(a), sum(len(c) for c in a), len(b), sum(len(c) for c in b), lw,
                                " | ".join(marcas), e.jp, " ‖ ".join(e.en), e.pt, std])
            resumo["discos"][d]["PT"] = {"unidades_dialogo": uni, "unidades_com_escala_no_JP": com_jp, "unidades_com_escala_no_PT": com_pt,
                                         "ocorrencias_PT_por_escala": dict(sorted(pt_cont.items())),
                                         "com_escala_so_no_JP": so_jp, "com_escala_so_no_PT": so_pt}
    resumo["marcas_da_simulacao_100"] = dict(marcas_tot)
    (OUT / "RESUMO.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({d: {k: (v if not isinstance(v, list) else len(v)) for k, v in x["PT"].items()} for d, x in resumo["discos"].items()},
                     ensure_ascii=False, indent=1))
    print({d: {k: {kk: vv for kk, vv in v.items() if kk != "ocorrencias_por_escala"} for k, v in x.items() if k.startswith("OBJ")}
           for d, x in resumo["discos"].items()})
    print("marcas:", dict(marcas_tot))


if __name__ == "__main__":
    main()
