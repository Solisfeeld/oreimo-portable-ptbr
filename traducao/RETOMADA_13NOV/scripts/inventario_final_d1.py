#!/usr/bin/env python3
"""Retomada 13/11 — gera INVENTARIO_DISCO1.tsv e REVISAO_JP_PT_DISCO1.tsv (somente leitura do projeto).

Fontes: cenas oficiais (traducao/disco1/cenas), cenas da candidata (build/d1retomada/raiz), RES.DAT da entrega
(build/saida_base_jp = reprodução byte a byte da ISO entregue, conferida em 10/11) e da candidata, registro de 06/11
(auditoria_fidelidade/registro_auditoria.tsv), registros de 10/11 (auditoria_final_integridade) e desta retomada.
Texto na ISO: o bloco da unidade + as continuações, sem o nome do locutor; conferido contra o PT da fonte depois de
normalizar quebras (＿, ¶, espaços).
"""
import csv
import re
import sys
from pathlib import Path

P = Path("/home/mike/Documentos/Oreimo")
A = P / "traducao/RETOMADA_13NOV"
F = P / "traducao/disco1/auditoria_final_integridade"
RC = P / "build/d1retomada/raiz"
sys.path.insert(0, str(RC / "ferramentas"))
import oreimo_script as osc  # noqa: E402
import construir  # noqa: E402
import tradfile  # noqa: E402
csv.field_size_limit(10 ** 8)


def rd(f):
    return list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))


def norm(s):
    return re.sub(r"[\s＿¶]", "", s or "")


def textos_emitidos(rdat, cena, cx):
    """{idx_jp: (texto emitido juntando continuações, idx emitido)} a partir do nº de caixas de cada unidade"""
    o = osc.parse_obj(rdat.obj(cena))
    out, j = {}, 0
    jp_n = len(o.blocks) - sum(max(0, c - 1) for c in cx.values())
    for i in range(jp_n):
        b = o.blocks[j]
        n = cx.get(i, 1) if b.type == 100 else 1
        if b.text is not None:
            partes = []
            for k in range(n):
                t = o.blocks[j + k].text
                partes.append(osc.split_speaker(t)[1] if b.type == 100 else t)
            out[i] = (" ¶ ".join(partes), j)
        j += n
    return out


def caixas(cenas_dir):
    out = {}
    for p in cenas_dir.glob("*.txt"):
        out[p.stem] = {u.idx: len(construir.layout(u.pt, bool(u.speaker_jp))) for u in tradfile.parse(p)[1] if u.type == 100 and u.pt}
    return out


def main():
    inv = rd(F / "_trabalho/inventario_d1.tsv")
    r0611 = {(r["cena"], r["idx"]): r for r in rd(P / "traducao/disco1/auditoria_fidelidade/registro_auditoria.tsv")}
    r1011 = {(r["cena"], r["idx"]): r for r in rd(F / "_trabalho/lotes/registro.tsv")}
    r1011r = {(r["cena"], r["idx"]): r for r in rd(F / "triagem_fora/registro_romance.tsv")}
    cls = {(r["cena"], r["idx"]): r for r in rd(F / "triagem_fora/classificacao_fora.tsv")}
    r1311 = {(r["cena"], r["idx"]): r for r in rd(A / "_trabalho/registro_romance_restante.tsv")}
    cand = {}
    for p in (RC / "traducao/disco1/cenas").glob("*.txt"):
        for u in tradfile.parse(p)[1]:
            cand[(p.stem, str(u.idx))] = u.pt
    E = osc.ResDat.load(P / "build/saida_base_jp/RES.DAT")
    C = osc.ResDat.load(RC / "build/saida/RES.DAT")
    cx_of, cx_ca = caixas(P / "traducao/disco1/cenas"), caixas(RC / "traducao/disco1/cenas")
    em_e, em_c = {}, {}
    for cena in E.scene_names():
        if cena == "AASTARTPOINT":
            continue
        em_e[cena] = textos_emitidos(E, cena, cx_of.get(cena, {}))
        em_c[cena] = textos_emitidos(C, cena, cx_ca.get(cena, {}))
    linhas, rev = [], []
    for u in inv:
        k = (u["cena"], u["idx"])
        i = int(u["idx"])
        te, be = em_e[u["cena"]].get(i, ("", ""))
        tc, bc = em_c[u["cena"]].get(i, ("", ""))
        pc = cand.get(k, "")
        conf_e = "IGUAL À FONTE" if norm(te) == norm(u["pt"]) else "DIFERE"
        conf_c = "IGUAL À FONTE DA CANDIDATA" if norm(tc) == norm(pc) else "DIFERE"
        # estado de revisão consolidado
        a, b, c = r0611.get(k, {}), r1011.get(k) or r1011r.get(k), r1311.get(k)
        hist = [f"06/11 {a.get('estado', '?')} (lote {a.get('lote', '')})"]
        if b:
            hist.append(f"10/11 {b['resultado']} (lote {b['lote']}{' ROMANCE' if k in r1011r else ''})")
        if c:
            hist.append(f"13/11 {c['resultado']} (lote {c['lote']})")
        classe = cls.get(k, {}).get("classe", "")
        if c and c["resultado"] == "SUGESTIVO":
            final, como = "FORA DA REVISÃO SEMÂNTICA (sugestivo; só verificação objetiva)", "lida em 13/11 e reclassificada"
        elif c:
            final = {"CORRECAO": "CORRIGIDA NA CANDIDATA", "NOTA": "REVISADA (nota, sem mudança)"}.get(c["resultado"], "REVISADA (sem divergência)")
            como = "leitura JP×PT 13/11"
        elif b:
            final = {"CORRECAO": "CORRIGIDA NA CANDIDATA", "NOTA": "REVISADA (nota, sem mudança)"}.get(b["resultado"], "REVISADA (sem divergência)")
            como = "leitura JP×PT 10/11 (documentada)"
        elif a.get("estado", "").startswith("VERIFICADA"):
            final, como = "REVISADA (sem divergência)", "leitura JP×PT 06/11 (documentada)"
        elif classe == "SUGESTIVO":
            final, como = "FORA DA REVISÃO SEMÂNTICA (sugestivo; só verificação objetiva)", "triagem 10/11"
        else:
            final, como = "SEM REVISÃO SEMÂNTICA (" + (a.get("estado") or "?") + ")", ""
        linhas.append({"cena": u["cena"], "idx_jp": u["idx"], "bloco_entrega": be, "bloco_candidata": bc, "tipo": u["tipo"],
                       "locutor_jp": u["locutor_jp"], "locutor_pt": u["locutor_pt"], "jp": u["jp"], "pt_oficial": u["pt"],
                       "pt_candidata": pc if pc != u["pt"] else "(igual)", "texto_na_iso_entrega": te,
                       "entrega_x_fonte": conf_e, "candidata_x_fonte": conf_c, "caixas": u["caixas"],
                       "maior_largura_u": u["maior_largura_u"], "codigos": u["codigos_pt"], "st": u["st"],
                       "classe_conteudo": classe or "neutro", "revisao_final": final, "base_da_revisao": como,
                       "historico": " | ".join(hist), "sinais_objetivos": u["sinais"]})
        rev.append({"cena": u["cena"], "idx": u["idx"], "jp": u["jp"], "pt_oficial": u["pt"],
                    "pt_candidata": pc if pc != u["pt"] else "", "revisao_final": final, "base_da_revisao": como,
                    "resultado_0611": a.get("estado", ""), "lote_0611": a.get("lote", ""),
                    "resultado_1011": b["resultado"] if b else "", "fundamento_1011": b["fundamento"] if b and b["resultado"] != "SEM DIVERGENCIA" else "",
                    "resultado_1311": c["resultado"] if c else "", "fundamento_1311": c["fundamento"] if c and c["resultado"] != "SEM DIVERGENCIA" else "",
                    "revisor": "Claude (IA) — não humano; nenhuma aprovação humana registrada"})
    for nome, rows in (("INVENTARIO_DISCO1.tsv", linhas), ("REVISAO_JP_PT_DISCO1.tsv", rev)):
        with open(A / nome, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    from collections import Counter
    print("unidades:", len(linhas), "cenas:", len({l['cena'] for l in linhas}))
    print("entrega x fonte:", Counter(l["entrega_x_fonte"] for l in linhas))
    print("candidata x fonte:", Counter(l["candidata_x_fonte"] for l in linhas))
    print("revisão final:", Counter(l["revisao_final"] for l in linhas))
    print("difere:", [(l["cena"], l["idx_jp"]) for l in linhas if l["entrega_x_fonte"] == "DIFERE"][:10])


if __name__ == "__main__":
    main()
