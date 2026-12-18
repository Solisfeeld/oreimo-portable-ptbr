#!/usr/bin/env python3
"""Comparação das simulações da A3 (só leitura) 22NOV_ao (03/12) × 22NOV_ap (04/12): ORN149 isolado e D2 completo --hud sobre a F14.
Confere: contagens do resumo.json; fora_por_estado idêntico; em substituicoes.tsv e entradas_resdat_first.tsv, toda linha que muda é do
ORN149 (linhas 482/550/551; entradas image_ornament/ORN149.gim, image_main/ORN149.gim, image_cutin/CUT_ORN149.gim e
script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim); nenhum outro Record muda. Grava (não sobrescreve)
PF/ferramenta_a3/execucoes/04dez_comparacao_simulacoes_22NOV_ao_x_ap.md e .json.
  build/venv/bin/python comparar_simulacoes_ORN149_22nov_ao_ap.py"""
import csv, json
from pathlib import Path
EX = Path("/home/mike/Documentos/Oreimo/traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/execucoes")
PARES = {"ORN149 isolado": (EX / "03dez_D2_ORN149_22NOV_ao_simulacao", EX / "04dez_D2_ORN149_22NOV_ap_simulacao"),
         "D2 completo --hud": (EX / "03dez_D2_completo_hud_22NOV_ao_simulacao", EX / "04dez_D2_completo_hud_22NOV_ap_simulacao")}
OUT = EX / "04dez_comparacao_simulacoes_22NOV_ao_x_ap"
LINHAS_ORN149 = {"482", "550", "551"}
ENTRADAS_ORN149 = {"image_ornament/ORN149.gim", "image_main/ORN149.gim", "image_cutin/CUT_ORN149.gim",
                   "script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim"}
CONTAGENS = ["linhas_do_disco", "entram", "fora_por_estado", "chaves_prontas", "entradas_resdat", "entradas_first", "entradas_ja_iguais", "resultado"]
assert not OUT.with_suffix(".md").exists() and not OUT.with_suffix(".json").exists()
le = lambda p: list(csv.DictReader(p.open(encoding="utf-8"), delimiter="\t")) if p.exists() else []
res = {}
for nome, (a, b) in PARES.items():
    ra, rb = json.loads((a / "resumo.json").read_text()), json.loads((b / "resumo.json").read_text())
    assert ra["manifesto"].endswith("22NOV_ao.tsv") and rb["manifesto"].endswith("22NOV_ap.tsv")
    r = dict(contagens_ao={k: ra.get(k) for k in CONTAGENS}, contagens_ap={k: rb.get(k) for k in CONTAGENS},
             divergencias_ao=ra.get("divergencias"), divergencias_ap=rb.get("divergencias"))
    r["contagens_iguais"] = r["contagens_ao"] == r["contagens_ap"]
    r["fora_por_estado_igual"] = le(a / "fora_por_estado.tsv") == le(b / "fora_por_estado.tsv")
    sa, sb = {x["linha"]: x for x in le(a / "substituicoes.tsv")}, {x["linha"]: x for x in le(b / "substituicoes.tsv")}
    r["substituicoes_mesmas_linhas"] = set(sa) == set(sb)
    mud = sorted((k for k in sa if k in sb and sa[k] != sb[k]), key=int)
    r["substituicoes_alteradas"] = mud
    r["substituicoes_alteradas_so_ORN149"] = set(mud) <= LINHAS_ORN149
    r["ORN149_validacao_ap"] = {k: {c: sb[k].get(c) for c in ("recurso", "md5_ok", "sha256_ok", "dim_pt", "dim_jp", "formato_gim_jp",
                                                               "ciclo_px_visiveis", "resultado")} for k in sorted(LINHAS_ORN149 & set(sb), key=int)}
    ea, eb = {x["entrada"]: x for x in le(a / "entradas_resdat_first.tsv")}, {x["entrada"]: x for x in le(b / "entradas_resdat_first.tsv")}
    r["entradas_mesmas"] = set(ea) == set(eb)
    emud = sorted(k for k in ea if k in eb and ea[k] != eb[k])
    r["entradas_alteradas"] = emud
    r["entradas_alteradas_so_ORN149"] = set(emud) <= ENTRADAS_ORN149
    r["sha256_depois_ap_ORN149"] = {k: eb[k]["sha256_depois"] for k in sorted(ENTRADAS_ORN149 & set(eb))}
    r["ok"] = all([r["contagens_iguais"], r["fora_por_estado_igual"], r["substituicoes_mesmas_linhas"], r["substituicoes_alteradas_so_ORN149"],
                   r["entradas_mesmas"], r["entradas_alteradas_so_ORN149"], not r["divergencias_ap"]])
    res[nome] = r
res["ok"] = all(v["ok"] for v in res.values() if isinstance(v, dict))
OUT.with_suffix(".json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
md = ["# Comparação das simulações da A3 — 22NOV_ao × 22NOV_ap (04/12, só leitura, F14)", ""]
for nome, r in res.items():
    if not isinstance(r, dict): continue
    md += [f"## {nome} — {'OK' if r['ok'] else 'DIVERGE'}", "",
           f"- contagens ao: {r['contagens_ao']}", f"- contagens ap: {r['contagens_ap']}", f"- contagens iguais: {r['contagens_iguais']}; "
           f"fora_por_estado igual: {r['fora_por_estado_igual']}; divergências ap: {r['divergencias_ap']}",
           f"- linhas de substituição alteradas: {r['substituicoes_alteradas']} (só ORN149: {r['substituicoes_alteradas_so_ORN149']})",
           f"- entradas RES.DAT/first alteradas: {r['entradas_alteradas']} (só ORN149: {r['entradas_alteradas_so_ORN149']})", ""]
md += [f"**Resultado geral: {'OK' if res['ok'] else 'DIVERGE'}.** Detalhe em `{OUT.name}.json`. Script: "
       "`IF/scripts/comparar_simulacoes_ORN149_22nov_ao_ap.py`.", ""]
OUT.with_suffix(".md").write_text("\n".join(md), encoding="utf-8")
for s in (".md", ".json"): OUT.with_suffix(s).chmod(0o444)
print(json.dumps(res, ensure_ascii=False, indent=1))
