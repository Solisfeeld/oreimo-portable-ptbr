#!/usr/bin/env python3
"""Fase 13 (somente leitura fora desta pasta): base de trabalho das 2.610 unidades.

Texto PT de referência = cenas da raiz isolada da Fase 11 (2.567 importadas + 43 V4 + 7 restauradas), que é a ISO validada
nas Fases 11–12; conferido igual à COPIA_RESTAURADA_2610 chave a chave.

Escopo de revisão (critério do projeto, RELATORIO_GERAL §4: sem revisão semântica de conteúdo sexual/sugestivo envolvendo
menores):
  COMPLETA  = veredito "OK" da REVISAO_SEMANTICA (já no escopo de leitura) + "FIEL" da REVISAO_FINAL_1122 cujo motivo de
              origem é só romance ("romance envolvendo…", "conteúdo romântico"), sem termo sexual/sugestivo;
  OBJETIVA  = demais (motivo sexual, sugestivo, sexualização, nudez, droga, erótico, fanservice…) e as 303 de conteúdo
              reservado (260 + 43): só verificações objetivas/técnicas.
Saída: _trabalho/base_2610.tsv
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F13 = Path(__file__).resolve().parents[1]
R11 = ROOT / "build/fase11/raiz/traducao/disco2/cenas"
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 8)
SEXUAL = re.compile(r"sexual|sugestiv|sexualiza|nudez|droga|erótic|fanservice|insinua|loja adulta|loli|fantasia|BL|íntim")


def main():
    cop = {}
    # leitura CRUA (split por tabulação): o texto tem aspas literais que o módulo csv desfaria
    with open(AP / "RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv", encoding="utf-8") as f:
        linhas = f.read().split("\n")
    cab = linhas[0].split("\t")
    for ln in linhas[1:]:
        if ln:
            r = ln.split("\t")
            assert len(r) == len(cab), r[:2]
            cop[(r[0], r[1])] = dict(zip(cab, r))
    cob = {(r["cena"], r["idx"]): r for r in csv.DictReader(open(AP / "FASE11_ENSAIO_IMPORTACAO/COBERTURA_EDITORIAL.tsv",
                                                                  encoding="utf-8"), delimiter="\t")}
    inv = {(r["cena"], r["idx"]): r for r in csv.DictReader(open(AP / "AUDITORIA_LINGUISTICA_09NOV/1_INVENTARIO_303_E_6.tsv",
                                                                  encoding="utf-8"), delimiter="\t")}
    mot = {}
    with open(AP / "FASE11_ENSAIO_IMPORTACAO/PROPOSTA_MIGRACAO/reservadas_com_motivo_PROPOSTA.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            mot[(r["cena"], r["idx"])] = r.get("motivo", "")
    cenas = {}
    out = []
    for k, c in cop.items():
        if k[0] not in cenas:
            cenas[k[0]] = {u.idx: u for u in tradfile.parse(R11 / f"{k[0]}.txt")[1]}
        u = cenas[k[0]][int(k[1])]
        assert u.pt == c["pt-br"], f"{k}: cena F11 ≠ cópia restaurada"
        assert u.jp == c["jp"], k
        m = (cob.get(k, {}).get("motivo_reserva_registrado") or mot.get(k, "")).replace("depende de tradução humana: ", "")
        cat = cob[k]["categoria"] if k in cob else "INTEGRADA V4 (43)"
        ev = cob[k]["evidencias"] if k in cob else ""
        if k in inv or "RESERVADA" in cat:
            esc, porque = "OBJETIVA", "conteúdo reservado (303)"
        elif "REVISAO_SEMANTICA=OK" in ev and "SEM EVID" in cat:
            esc, porque = "COMPLETA", "no escopo de leitura do projeto (veredito OK da REVISAO_SEMANTICA)"
        elif "REVISAO_FINAL_1122=FIEL" in ev and "SEM EVID" in cat:
            if m and not SEXUAL.search(m) and re.search(r"romance|romântic", m):
                esc, porque = "COMPLETA", "motivo de origem só romance (no escopo de leitura do projeto)"
            else:
                esc, porque = "OBJETIVA", f"motivo de origem fora do escopo de leitura: {m[:80] or '(vazio)'}"
        else:
            esc, porque = "DOCUMENTADA", "revisão individual já documentada (17)"
        out.append({"cena": k[0], "idx": k[1], "escopo": esc, "por_que": porque, "categoria_f11": cat,
                    "origem": cob.get(k, {}).get("origem_traducao", "V4"), "motivo": m, "tipo": u.kind,
                    "locutor_jp": u.speaker_jp or "", "falante": c["falante"], "ouvinte": c["ouvinte"], "jp": u.jp,
                    "en": c["en"], "pt": u.pt})
    out.sort(key=lambda r: (r["cena"], int(r["idx"])))
    with open(F13 / "_trabalho/base_2610.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    import collections
    print(collections.Counter(r["escopo"] for r in out), len(out))


if __name__ == "__main__":
    main()
