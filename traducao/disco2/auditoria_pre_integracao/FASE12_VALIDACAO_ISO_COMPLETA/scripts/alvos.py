#!/usr/bin/env python3
"""Fase 12 (somente leitura): unidades-alvo do teste no PPSSPP e o(s) bloco(s) emitido(s) de cada caixa na ISO de ensaio F11.

Alvos: as 20 falas com caixa de continuação nova (ALTERACOES_ESTRUTURAIS.tsv da Fase 11), as 3 linhas com escala ｛N：｝
acima de 484 u (verificacao_ensaio.txt da Fase 11) e a unidade _GSEN_0009T @184 (aviso do teste_auditoria_d2).
O texto de cada caixa = layout do construtor da raiz da Fase 11 sobre o PT da cena da raiz; o bloco emitido é localizado no
OBJ da ISO procurando as caixas consecutivas com exatamente esse texto (nenhum índice é presumido).
Saída: evidencias/alvos.json (sem o texto: só chaves, índices, locutor, nº de linhas e larguras).
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
R11 = ROOT / "build/fase11/raiz"
sys.path.insert(0, str(R11 / "ferramentas"))
import construir  # noqa: E402
import oreimo_script as osc  # noqa: E402
import tradfile  # noqa: E402

F11 = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE11_ENSAIO_IMPORTACAO"
F12 = Path(__file__).resolve().parents[1]


def main(res_dat):
    rd = osc.ResDat.load(res_dat)
    alvos = []
    for r in csv.DictReader(open(F11 / "ALTERACOES_ESTRUTURAIS.tsv", encoding="utf-8"), delimiter="\t"):
        if r["tipo_linha"].startswith("caixa"):
            alvos.append((r["cena"], int(r["bloco_jp"]), "caixa_continuacao"))
    alvos += [("_FAYA_0006G", 73, "escala"), ("_GSEN_0003A", 52, "escala"), ("_GSEN_0003A", 72, "escala"),
              ("_GSEN_0009T", 184, "aviso_auditoria")]
    nomes = construir.load_names(disco="2")
    out = []
    objs = {}
    for cena, idx, tipo in alvos:
        _, us = tradfile.parse(R11 / f"traducao/disco2/cenas/{cena}.txt")
        u = next(x for x in us if x.idx == idx)
        if cena not in objs:
            objs[cena] = osc.parse_obj(rd.obj(cena))
        o = objs[cena]
        # fala × narração: decidido pelo próprio OBJ emitido (tenta as duas formas; vale a que se localiza)
        achados, fala, caixas, textos = [], None, None, None
        for fala_ in (True, False):
            cx_ = construir.layout(u.pt, fala_)
            tx_ = ["＿".join(c) for c in cx_]
            ach = []
            for i in range(len(o.blocks) - len(tx_) + 1):
                if all(o.blocks[i + j].type == 100 and osc.split_speaker(o.blocks[i + j].text)[1] == t and
                       (osc.split_speaker(o.blocks[i + j].text)[0] is not None) == fala_ for j, t in enumerate(tx_)):
                    ach.append(i)
            if ach:
                achados, fala, caixas, textos = ach, fala_, cx_, tx_
                break
        loc_emit = [osc.split_speaker(o.blocks[achados[0] + j].text)[0] for j in range(len(textos))] if achados else None
        out.append({"cena": cena, "idx_jp": idx, "tipo": tipo, "fala": fala, "locutor_emitido": loc_emit,
                    "caixas": len(textos), "linhas_por_caixa": [len(cx) for cx in caixas],
                    "larguras_u": [[construir.width(ln, fala) for ln in cx] for cx in caixas],
                    "blocos_emitidos": [achados[0] + j for j in range(len(textos))] if len(achados) == 1 else achados,
                    "localizacao_unica": len(achados) == 1})
    (F12 / "evidencias").mkdir(exist_ok=True)
    (F12 / "evidencias/alvos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for x in out:
        print(x["cena"], x["idx_jp"], x["tipo"], "emitido", x["blocos_emitidos"], "único", x["localizacao_unica"],
              "locutor", x["locutor_emitido"], "linhas", x["linhas_por_caixa"], "larguras", x["larguras_u"])


if __name__ == "__main__":
    main(sys.argv[1])
