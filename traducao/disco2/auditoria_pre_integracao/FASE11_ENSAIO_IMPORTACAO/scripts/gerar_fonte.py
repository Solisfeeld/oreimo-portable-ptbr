#!/usr/bin/env python3
"""Fase 11, etapas 2 e 6: gera a fonte de importação segura e a cobertura editorial (somente leitura das fontes).

IMPORTACAO_SEGURA_2567.tsv
  * só as chaves do consolidado sem PT nas cenas da base corrigida (raiz isolada da Fase 10 = construtor experimental +
    7 restauradas + resto da V4); as 43 ficam de fora por construção;
  * texto = COPIA_RESTAURADA_2610.tsv, byte a byte (SHA-256 de cada PT registrado); JP conferido contra a cena e o OBJ JP
    (conferir_base.py);
  * nada das 302 propostas e nenhuma decisão editorial pendente (o texto é o da cópia, sem edição);
  * estado = AGUARDANDO REVISÃO (o estado de quem ainda não foi aprovado): o importador oficial ignora estas linhas.
    O ensaio (ensaio_importacao.py) usa as mesmas conferências do importador sem mudar o estado;
  * procedência real (origem da tradução e evidência de revisão); aprovação humana: NÃO REGISTRADA.
COBERTURA_EDITORIAL.tsv: classificação de cada uma das 2.567 pela evidência registrada (ver o cabeçalho do relatório).
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
SB = ROOT / "build/fase11/raiz"
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402
from oreimo_core.fontmap import ADVANCE  # noqa: E402

AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F11 = Path(__file__).resolve().parents[1]
COPIA = AP / "RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv"
BASE = SB / "traducao/disco2/cenas"
TIPOS = {100: "fala", 104: "fala", 700: "titulo", 302: "aviso"}
EXCECOES_RETIC = {("_FAYA_0009T", 127), ("_KIFK_0012A", 382)}   # reticências iniciais legítimas (RELATORIO_INTEGRIDADE §2)


def ler(p):
    return list(csv.DictReader(Path(p).read_text(encoding="utf-8").lstrip("﻿").splitlines(), delimiter="\t",
                               quoting=csv.QUOTE_NONE))


def gravar(p, campos, linhas):
    with open(p, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE,
                           quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(linhas)


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def sem_cod(s):
    return re.sub(r"｛\d+：|｝", "", s)


def pre_verificacao(k, jp, pt):
    """As mesmas regras do importador (_conferir) e do verificar.py, mais a regra anti-truncamento."""
    p = []
    if not pt.strip():
        p.append("PT vazio")
    if len(pt) > 1 and pt[0] == pt[-1] == '"' and '""' in pt:
        p.append("aspas de CSV")
    if "「" in pt or "」" in pt:
        p.append("「」 no PT")
    falt = [c for c in re.findall(r"｛\d+：", jp) if pt.count(c) < jp.count(c)] + [c for c in "①♪" if c in jp and c not in pt]
    if falt or pt.count("｛") != pt.count("｝"):
        p.append(f"códigos ausentes/desbalanceados {falt}")
    if set(re.findall(r"｛(\d+)：", jp)) != set(re.findall(r"｛(\d+)：", pt)):
        p.append("escala ｛N：｝ diferente do JP")
    if len(re.findall(r"【([^】]*)】", jp)) != len(re.findall(r"【([^】]*)】", pt)):
        p.append("【】 em número diferente do JP")
    falta_glifo = sorted({c for c in sem_cod(pt) if c not in ADVANCE and c not in "＿¶"})
    if falta_glifo:
        p.append(f"glifos fora da fonte {falta_glifo}")
    if "“" in pt or "”" in pt:
        p.append("aspas tipográficas")
    if "《" in pt:
        p.append("rubi no PT")
    jp0, pt0 = sem_cod(jp).lstrip("　 「"), sem_cod(pt).lstrip()
    if (pt0.startswith("...") or pt0.startswith("…")) and not jp0.startswith(("…", "‥")) and k not in EXCECOES_RETIC:
        p.append("PT começa com reticências e o JP não (assinatura de truncamento)")
    return p


def main():
    cop = ler(COPIA)
    B = {p.stem: {e.idx: e for e in tradfile.parse(p)[1]} for p in sorted(BASE.glob("*.txt"))}
    cob_aud = {(r["cena"], int(r["idx"])): r for r in ler(AP / "COBERTURA_AUDITORIA.tsv")}
    sem = {(r["cena"], int(r["idx"])): r for r in ler(AP / "REVISAO_SEMANTICA.tsv") if r["conjunto"] == "2610"}
    rf = {(r["cena"], int(r["idx"])): r for r in ler(AP / "REVISAO_FINAL_1122.tsv")}
    c303 = {(r["cena"], int(r["idx"])): r for r in ler(AP / "RECUPERACAO_INTEGRIDADE_09NOV/COBERTURA_REVISAO_JP_PT.tsv")
            if r["conjunto"].startswith("303")}
    prep ={(r["cena"], int(r["idx"])): r for r in ler(AP / "importacao_preparada/IMPORTACAO_D2_2610_AGUARDANDO.tsv")}
    pend = {(r["cena"], int(r["idx"])): r for r in ler(ROOT / "traducao/disco2/humana/pendentes.tsv")}
    dec07 = {(r["cena"], int(r["idx"])): r for r in ler(AP / "DECISOES_PENDENTES_07NOV.tsv")}

    fonte, cobert, problemas = [], [], []
    for r in cop:
        k = (r["cena"], int(r["idx"]))
        e = B[k[0]][k[1]]
        if e.pt:
            continue                                   # as 43: já têm PT na base corrigida
        pt, jp = r["pt-br"], r["jp"]
        pv = pre_verificacao(k, jp, pt)
        if pv:
            problemas.append((k, pv))
        ca = cob_aud[k]
        origem = {"Claude2": "Claude2 (devolução de outra instância do Claude; IA)",
                  "Codex": "Codex (devolução do Codex; IA)",
                  "externa232": "externa (pasta AS 232 FALAS: notebook do Kaggle e planilha REVISADA; autoria e método "
                                "não documentados como humanos)"}[ca["origem"]]
        grupo = prep[k]["situacao_integracao"]          # classificação de 07/11 (2.293 / 260 / 14)
        s, f, n = sem.get(k), rf.get(k), c303.get(k)
        ev = []
        if s:
            ev.append(f"REVISAO_SEMANTICA={s['resultado']}" + (f" (nota: {s['nota'][:80]})" if s["nota"] else "")
                      + (" (correção sugerida)" if s["correcao_sugerida"] else ""))
        if f:
            ev.append(f"REVISAO_FINAL_1122={f['resultado']}" + (" (justificativa registrada)" if f["erro_confirmado"] not in
                                                                  ("", "NÃO", "NÃO AVALIADO") else ""))
        if n:
            ev.append(f"303: nível {n['nivel']}, evidência {n['evidencia_individual']}")
        documentada = bool((s and (s["nota"] or s["resultado"] in ("OK-NOTA", "DUVIDA", "DIVERGENCIA")))
                           or (f and f["erro_confirmado"] not in ("", "NÃO", "NÃO AVALIADO"))
                           or (n and n["evidencia_individual"] in ("ESPECIFICA", "REMISSIVA_VERIFICADA", "DESCRITIVA")))
        veredito_nu = bool((s and s["resultado"] == "OK" and not s["nota"]) or (f and f["resultado"] == "FIEL"))
        generica = bool(n and n["evidencia_individual"] == "GENERICA")
        reservada = grupo == "SEM_REVISAO_LINGUISTICA" or bool(n)
        aprov_humana = False                             # nenhuma fonte registra aprovação humana (verificado abaixo)
        if aprov_humana:
            cat = "COM APROVAÇÃO HUMANA REGISTRADA"
        elif reservada:
            cat = "RESERVADA PARA REVISÃO HUMANA ESPECIALIZADA"
        elif documentada:
            cat = "COM REVISÃO LINGUÍSTICA DOCUMENTADA"
        elif veredito_nu or generica:
            cat = "SEM EVIDÊNCIA INDIVIDUAL SUFICIENTE"
        else:
            cat = "SÓ VERIFICAÇÃO TÉCNICA OU AUTOMÁTICA"
        pendencias = []
        if k in dec07:
            d = dec07[k]
            if d["pt_atual_auditado"] != pt:
                problemas.append((k, ["texto da cópia ≠ pt_atual_auditado de DECISOES_PENDENTES_07NOV"]))
            pendencias.append(f"decisão de 07/11 pendente (DECISOES_PENDENTES_07NOV: {d['estado_auditoria']}; "
                              f"recomendação: {d['recomendacao'][:60]}); texto importado = pt_atual_auditado"
                              + ("; outra versão registrada" if d["pt_outra_versao"] else ""))
        elif grupo == "CORRECAO_AGUARDANDO_DECISAO":
            problemas.append((k, ["grupo de correção sem linha em DECISOES_PENDENTES_07NOV"]))
        if ca["validacao_estrutural"] != "OK":
            pendencias.append(f"registro técnico de 07/11 já resolvido no texto atual (pré-verificação OK): "
                              f"{ca['validacao_estrutural'][:60]}")
        motivo = "; ".join(o for o in pend.get(k, {}).get("observacoes", "").split("; ") if o.startswith("depende de"))
        fonte.append(dict(cena=k[0], idx=k[1], tipo=TIPOS.get(e.type, str(e.type)), locutor_jp=e.speaker_jp or "", jp=jp,
                          pt=pt, estado="AGUARDANDO REVISÃO",
                          observacoes=f"procedência: {ca['origem']}; aprovação humana: NÃO REGISTRADA",
                          origem_traducao=origem, classificacao_editorial=cat, grupo_07nov=grupo,
                          pendencias="; ".join(pendencias), aprovacao_humana="NÃO REGISTRADA", sha256_pt=sha(pt),
                          fonte=f"COPIA_RESTAURADA_2610.tsv ({k[0]} @{k[1]})"))
        cobert.append(dict(cena=k[0], idx=k[1], origem_traducao=ca["origem"], grupo_07nov=grupo,
                           estado_linguistico_07nov=ca["estado_linguistico"], evidencias="; ".join(ev) or "nenhuma",
                           revisao_linguistica_documentada="SIM" if documentada else "NÃO",
                           so_veredito_sem_justificativa="SIM" if (veredito_nu and not documentada) else "NÃO",
                           evidencia_generica="SIM" if generica else "NÃO",
                           verificacao_tecnica="SIM (importador + verificar + Fase 11)" if not pv else "COM PROBLEMA",
                           reservada_revisao_humana="SIM" if reservada else "NÃO", aprovacao_humana_registrada="NÃO",
                           categoria=cat, motivo_reserva_registrado=motivo, pendencias="; ".join(pendencias)))

    campos_f = ["cena", "idx", "tipo", "locutor_jp", "jp", "pt", "estado", "observacoes", "origem_traducao",
                "classificacao_editorial", "grupo_07nov", "pendencias", "aprovacao_humana", "sha256_pt", "fonte"]
    gravar(F11 / "IMPORTACAO_SEGURA_2567.tsv", campos_f, fonte)
    gravar(F11 / "COBERTURA_EDITORIAL.tsv", list(cobert[0].keys()), cobert)

    # aprovação humana: confirma que nenhuma fonte a registra
    aprov = {"COBERTURA_AUDITORIA.aprovacao_para_integracao": Counter(cob_aud[(r["cena"], int(r["idx"]))]["aprovacao_para_integracao"]
                                                                      for r in cobert),
             "COBERTURA_REVISAO_JP_PT.aprovacao_humana (303)": Counter(v["aprovacao_humana"] for v in c303.values()),
             "pendentes.tsv estado": Counter(pend[(r["cena"], int(r["idx"]))]["estado"] for r in cobert),
             "APROVACOES.tsv existe": (AP / "APROVACOES.tsv").exists()}
    grupos = Counter(r["grupo_07nov"] for r in cobert)
    cruz = Counter((r["grupo_07nov"], r["categoria"]) for r in cobert)
    res = {"linhas": len(fonte), "chaves_distintas": len({(r["cena"], r["idx"]) for r in fonte}),
           "sha256_arquivo": hashlib.sha256((F11 / "IMPORTACAO_SEGURA_2567.tsv").read_bytes()).hexdigest(),
           "pre_verificacao_problemas": [[list(k), v] for k, v in problemas],
           "origem": Counter(r["origem_traducao"] for r in cobert), "categorias": Counter(r["categoria"] for r in cobert),
           "grupos_07nov": grupos, "grupo_x_categoria": {f"{a} × {b}": n for (a, b), n in sorted(cruz.items())},
           "aprovacao_humana_nas_fontes": {k: (dict(v) if isinstance(v, Counter) else v) for k, v in aprov.items()},
           "estado": Counter(r["estado"] for r in fonte)}
    (F11 / "evidencias/fonte_e_cobertura.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=dict),
                                                            encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1, default=dict))


if __name__ == "__main__":
    main()
