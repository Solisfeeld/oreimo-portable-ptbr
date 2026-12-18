#!/usr/bin/env python3
"""Regressão da auditoria pré-integração do Disco 2 (correção de 07/11/2026: estado linguístico só por registro
individual; sem filtro por palavras-chave; aprovação só explícita). Roda tudo em pasta temporária.

Uso: python3 testes/teste_auditoria_d2.py [--base testes/auditoria_d2/base_original]
  --base = saída do script ORIGINAL (para provar que as verificações técnicas continuam idênticas).
"""
import argparse
import collections
import contextlib
import hashlib
import io
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import auditoria_pre_integracao_d2 as A  # noqa: E402

FALHAS = []


def ok(cond, msg):
    print(("OK   " if cond else "FALHA") + " " + msg)
    if not cond:
        FALHAS.append(msg)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tsv(p):
    t = Path(p).read_text(encoding="utf-8").split("\n")
    cab = t[0].split("\t")
    return [dict(zip(cab, l.split("\t"))) for l in t[1:] if l]


def rodar(saida, *extra, cens=None):
    argv, cens0 = sys.argv, A.CENS
    sys.argv = ["auditoria", "--saida", str(saida), *extra]
    if cens:
        A.CENS = Path(cens)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            A.main()
    finally:
        sys.argv, A.CENS = argv, cens0
    return json.loads((Path(saida) / "ESTATISTICAS.json").read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=str(ROOT / "testes" / "auditoria_d2" / "base_original"))
    a = ap.parse_args()
    base = Path(a.base)
    vigiados = [A.FINAL, A.COPIA, A.TRAB, A.CORRT, A.CENS, A.AUD438, A.AUD438_G, A.SEM, A.REVF, A.CORR1122] + \
        sorted(A.CENAS.glob("*.txt")) + sorted(A.OUT.glob("*"))
    h0 = {str(p): sha(p) for p in vigiados if p.is_file()}

    # ---- estado_de: unidade (não depende de origem, histórico nem palavra)
    r = lambda c, arq="X": dict(classe=c, arquivo=arq, linha=1, resultado=c, triagem=c == "NAO_ANALISADA")  # noqa
    ok(A.estado_de([]) == "SEM_REGISTRO", "sem registro → SEM_REGISTRO (revisão não comprovada)")
    ok(A.estado_de([r("FIEL")]) == "REVISADA_FIEL", "FIEL → REVISADA_FIEL")
    ok(A.estado_de([r("CORRECAO")]) == "CORRECAO_PENDENTE", "ERRO CORRIGIDO → correção pendente de confirmação")
    ok(A.estado_de([r("NAO_ANALISADA")]) == "NAO_ANALISADA", "NÃO ANALISADA → NAO_ANALISADA")
    ok(A.estado_de([r("NAO_ANALISADA"), r("FIEL", "Y")]) == "CONFLITO", "analisada × não analisada → CONFLITO")
    ok(A.estado_de([r("FIEL"), r("DIVERGENCIA", "Y")]) == "CONFLITO", "FIEL × DIVERGENCIA → CONFLITO")
    ok(A.estado_de([r("INVALIDO")]) == "REGISTRO_INVALIDO", "resultado desconhecido → REGISTRO_INVALIDO")
    ok(not hasattr(A, "RESTRITO") and not hasattr(A, "GATILHO_RESTRITO") and not hasattr(A, "TRIAGEM"),
       "nenhuma regex de palavras-chave no módulo (RESTRITO/GATILHO_RESTRITO/TRIAGEM)")
    fonte = Path(A.__file__).read_text(encoding="utf-8")
    ok(not hasattr(A, "ORIG232") and "dict_bruto(ORIG" not in fonte and
       not any(n in fonte.replace("# humana/ORIGEM_TRADUCOES_232.tsv", "") for n in
               ('"ORIGEM_TRADUCOES_232.tsv"', '"devolucoes_claude48', '"LEIA_ME_RECUPERACAO')),
       "auditoria não lê arquivos excluídos (ORIGEM_TRADUCOES_232, devolucoes_claude48*, LEIA_ME_RECUPERACAO_224)")
    ok(A.relacao_excel_frescura("a", "a") == "idêntica" and A.relacao_excel_frescura("", "a") == "nenhuma" and
       A.relacao_excel_frescura("Oi＿tudo", "Kirino「Oi tudo」").startswith("mesmo texto") and
       A.relacao_excel_frescura("abc", "xyz").startswith("DIFERENTE (semelhança 0.00)"),
       "relacao_excel_frescura: idêntica / nenhuma / só forma / diferente")

    # ---- validações técnicas continuam disparando (unidade sintética)
    e0 = next(e for e in __import__("tradfile").parse(A.CENAS / "_BKIR_0026A.txt")[1] if e.type == 100)
    class E:  # noqa
        type, speaker_jp, jp = 100, e0.speaker_jp, "テスト①｛120：あ｝"
    nm = A.nomes()
    oc, _ = A.auditar_unidade(E, "「Teste = ok", False, nm, collections.defaultdict(set))
    cats = {(o[0], o[1]) for o in oc}
    ok(("falante/「」", "BLOQUEANTE") in cats, "técnica: 「」 no PT detectado")
    ok(("caracteres", "BLOQUEANTE") in cats, "técnica: glifo fora da fonte ('=') detectado")
    ok(("codigos", "BLOQUEANTE") in cats, "técnica: ① ausente detectado")
    ok(("escala", "BLOQUEANTE") not in cats, "técnica (T-5): PT sem a escala ｛N：｝ do JP é o padrão (não acusa)")
    oc, _ = A.auditar_unidade(E, "Teste ｛120：a｝", False, nm, collections.defaultdict(set))
    ok(any(o[0] == "escala" and o[1] == "BLOQUEANTE" and "T-5" in o[2] for o in oc), "técnica (T-5): escala ｛N：｝ no PT detectada")
    oc, info = A.auditar_unidade(E, "Teste ｛120：a① " + "palavra " * 60, False, nm, collections.defaultdict(set))
    ok(any(o[0] == "escala" and "malformado" in o[2] for o in oc), "técnica: comando de escala malformado detectado")
    ok(info["caixas"] >= 2, f"técnica: divisão em caixas calculada (texto longo → {info['caixas']} caixas)")
    oc, _ = A.auditar_unidade(E, "Teste“x”…①｛120：a｝", False, nm, collections.defaultdict(set))
    ok(any("aspas tipográficas" in o[2] for o in oc) and any("U+2026" in o[2] for o in oc),
       "técnica: aspas tipográficas e '…' detectados")

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        st = rodar(td / "f", "--lotes", str(td / "f" / "lotes"))
        cob = tsv(td / "f" / "COBERTURA_AUDITORIA.tsv")
        c438 = tsv(td / "f" / "CONFERENCIA_438.tsv")
        c232 = tsv(td / "f" / "CONFERENCIA_232.tsv")
        oco = tsv(td / "f" / "OCORRENCIAS.tsv")
        L = td / "f" / "lotes"
        # ---- universo
        ks = [(x["cena"], x["idx"]) for x in cob]
        ok(len(ks) == 2610 and len(set(ks)) == 2610, f"2.610 traduções e 2.610 chaves distintas ({len(ks)}/{len(set(ks))})")
        k4 = [(x["cena"], x["idx"]) for x in c438]
        ok(len(k4) == 438 and len(set(k4)) == 438 and not set(k4) & set(ks), "438 antigas separadas e sem interseção")
        ok(all(x["texto_auditado"].startswith("PT do arquivo de cena") for x in c438), "438 auditadas pelo PT da cena")
        ok(all(x["texto_auditado"].startswith(A.FINAL.name) for x in cob), "relatório diz qual texto foi auditado (FINAL)")
        ok(st["texto_auditado"]["unidades_que_diferem"] == 8, "FINAL × cópia REVISAO_FINAL: 8 diferenças identificadas")
        # ---- REVISAO_FINAL_1122 reconhecida
        rf = {(x["cena"], x["idx"]): x["resultado"] for x in tsv(A.REVF)}
        est = {(x["cena"], x["idx"]): x["estado_linguistico"] for x in cob}
        mapa = {"FIEL": "REVISADA_FIEL", "ERRO CORRIGIDO": "CORRECAO_PENDENTE", "NÃO ANALISADA": "NAO_ANALISADA"}
        ok(all(est[k] == mapa[v] for k, v in rf.items()), "cada linha da REVISAO_FINAL_1122 vira o estado correspondente")
        c = collections.Counter(rf.values())
        ok(c == {"FIEL": 811, "ERRO CORRIGIDO": 8, "NÃO ANALISADA": 303}, f"RF: 811 FIEL + 8 corrigidas + 303 não analisadas {dict(c)}")
        ok(sum(est[k] in ("REVISADA_FIEL", "CORRECAO_PENDENTE") for k in rf) == 819, "819 revisões JP×PT da RF preservadas")
        # REVISAO_SEMANTICA preservada (sem conflito com a RF)
        sem = [x for x in tsv(A.SEM) if x["conjunto"] == "2610"]
        m2 = {"OK": "REVISADA_FIEL", "OK-NOTA": "REVISADA_FIEL_NOTA", "DIVERGENCIA": "CORRECAO_PENDENTE",
              "DUVIDA": "DUVIDA_PENDENTE", "FORA-ESCOPO": "NAO_ANALISADA"}
        ok(all(est[(x["cena"], x["idx"])] == m2[x["resultado"]] for x in sem), "cada registro da REVISAO_SEMANTICA respeitado")
        ok(st["registros_de_revisao"]["sobreposicao_SEM_x_RF"]["estado_combinado"] == {"NAO_ANALISADA": 9},
           "9 chaves nas duas revisões: FORA-ESCOPO × NÃO ANALISADA, sem conflito")
        probs = st["registros_de_revisao"]["problemas"]
        for x in probs:
            print("     aviso:", x)
        ok(not [x for x in probs if "não reconhecido" in x or " × " in x] and
           not st["registros_de_revisao"][A.SEM.name]["fora_do_universo"] and
           not st["registros_de_revisao"][A.REVF.name]["fora_do_universo"], "registros sem chave órfã nem resultado inválido")
        ok(all(all(v for kk, v in d.items() if kk not in ("chave", "texto_na_auditoria"))
               for d in st["correcoes_revisao_1122"]) and len(st["correcoes_revisao_1122"]) == 8,
           "8 correções: FINAL = pt_original, cópia = correção proposta = CORRECOES_REVISAO_1122")
        # ---- 303 não analisadas identificadas; nenhuma aprovação; nada "revisado" sem registro
        hum = tsv(L / "revisao_pendente_revisor_humano.tsv")
        nao = {k for k, v in rf.items() if v == "NÃO ANALISADA"}
        fora438 = {(x["cena"], x["idx"]) for x in tsv(A.SEM) if x["conjunto"] == "438" and x["resultado"] == "FORA-ESCOPO"}
        ok({(x["cena"], x["idx"]) for x in hum if x["conjunto"] == "2610"} == nao and
           {(x["cena"], x["idx"]) for x in hum if x["conjunto"] == "438"} == fora438 and len(hum) == 303 + len(fora438),
           f"as 303 NÃO ANALISADA (2610) + {len(fora438)} FORA-ESCOPO (438) listadas explicitamente (revisor humano, sem texto)")
        ok(all(x["revisao_linguistica_concluida"] == "NÃO" for x in cob if (x["cena"], x["idx"]) in nao),
           "nenhuma das 303 conta como revisada")
        ok(all(x["aprovacao_para_integracao"].startswith("NÃO APROVADA") for x in cob) and
           all(x["aprovacao_final"].startswith("NÃO APROVADA") for x in c438) and
           len(tsv(L / "aprovadas.tsv")) == 0, "nenhuma aprovação criada (APROVACOES.tsv ausente)")
        ok(all(x["fontes_revisao"] != "nenhum registro" for x in cob if x["revisao_linguistica_concluida"] == "SIM") and
           all(x["fontes_revisao"] != "nenhum registro" for x in c438 if x["comparacao_semantica_realizada"] == "SIM"),
           "toda unidade 'revisada' tem registro individual citado (arquivo:linha)")
        # ---- 232
        cmp_ = collections.Counter(x["comparacao_alternativa_excel"].split(" ")[0] for x in c232)
        an232 = collections.Counter(x["revisao_semantica"].split(" ")[0] for x in c232)
        ok(len(c232) == 232 and an232 == {"SIM": 8, "NÃO": 224},
           f"232 externas: 8 com comparação JP×PT registrada, 224 sem ({dict(an232)})")
        if "observacoes" in A.tsv_bruto(A.REVF)[0]:
            ok(cmp_ == {"SIM": 8, "NÃO": 224}, f"232: comparação com o Excel conforme RF ({dict(cmp_)})")
        else:   # coluna perdida: só vale o que ainda está registrado (CORRECOES_REVISAO_1122.observacoes)
            esp = sum("alternativa XL" in x["observacoes"] for x in tsv(A.CORR1122) if x["origem"] == "externa232")
            ok(cmp_ == {"SIM": esp, "SEM": 232 - esp} and any("'observacoes' ausente" in x for x in probs),
               f"232: sem a coluna observacoes da RF, comparação Excel só onde há registro ({dict(cmp_)}; "
               f"{esp} em CORRECOES) e aviso de esquema emitido")
        # ---- 438: estrutural × semântica × aprovação
        # (07/11) as 98 que estavam sem registro foram revisadas JP×PT (REVISAO_SEMANTICA.tsv, lote 015): o esperado
        # sai do próprio registro, chave a chave, e não de um número fixo
        sem438 = [x for x in tsv(A.SEM) if x["conjunto"] == "438"]
        reg438 = {(x["cena"], x["idx"]) for x in sem438 if x["resultado"] != "FORA-ESCOPO"}
        n_sim = sum((x["cena"], x["idx"]) in reg438 for x in c438)
        ok(all((x["comparacao_semantica_realizada"] == "SIM") == ((x["cena"], x["idx"]) in reg438) for x in c438),
           f"438: comparação semântica registrada exatamente onde há registro individual analisado ({n_sim}/438)")
        lote015 = [x for x in sem438 if x["lote"] == "015"]
        ok(len(lote015) == 98 and len({(x["cena"], x["idx"]) for x in sem438}) == len(sem438) and
           all(x["resultado"] in ("OK", "OK-NOTA", "FORA-ESCOPO") for x in lote015) and
           {(x["cena"], x["idx"]) for x in c438 if x["estado_linguistico"] == "NAO_ANALISADA"} ==
           {(x["cena"], x["idx"]) for x in sem438 if x["resultado"] == "FORA-ESCOPO"},
           "438: lote 015 (07/11) = 98 registros novos sem chave repetida; FORA-ESCOPO → NAO_ANALISADA (revisor humano)")
        ok(all(x["estado_linguistico"] == ("NAO_ANALISADA" if (x["cena"], x["idx"]) in
                                            {(y["cena"], y["idx"]) for y in sem438 if y["resultado"] == "FORA-ESCOPO"}
                                            else "SEM_REGISTRO")
               for x in c438 if x["comparacao_semantica_realizada"] == "NÃO"),
           "438: sem análise = SEM_REGISTRO ou NAO_ANALISADA só por registro FORA-ESCOPO individual (nunca por regex)")
        # ---- lotes: só o que falta, nada excluído por histórico/origem/palavra
        loteados = []
        for f in sorted(L.glob("lote_*.txt")):
            for ln in f.read_text(encoding="utf-8").split("\n"):
                if ln and not ln.startswith(("J: ", "P: ")):
                    p = ln.split("|")
                    loteados.append((p[0], p[1], p[2]))
        pend = {("2610", x["cena"], x["idx"]) for x in cob if x["estado_linguistico"] in A.REVISAO_PENDENTE} | \
               {("438", x["cena"], x["idx"]) for x in c438 if x["estado_linguistico"] in A.REVISAO_PENDENTE}
        hum_k = {(x["conjunto"], x["cena"], x["idx"]) for x in hum}
        ok(set(loteados) | hum_k == pend and not set(loteados) & hum_k and len(loteados) == len(set(loteados)),
           f"lotes + lista do revisor humano = exatamente as {len(pend)} sem revisão JP×PT concluída")
        concl = {("2610", x["cena"], x["idx"]) for x in cob if x["revisao_linguistica_concluida"] == "SIM"} | \
                {("438", x["cena"], x["idx"]) for x in c438 if x["estado_linguistico"].startswith("REVISADA_FIEL")}
        ok(not set(loteados) & concl and not hum_k & concl, "nenhuma unidade já revisada entra em lote de revisão")
        ok(len(tsv(L / "aguardando_aprovacao.tsv")) == len(concl), "revisadas listadas à parte, aguardando aprovação")
        ok({x["estado"] for x in tsv(L / "correcoes_a_confirmar.tsv")} <=
           {"CORRECAO_PENDENTE", "DUVIDA_PENDENTE", "REVISADA_FIEL_NOTA"}, "correções a confirmar em arquivo próprio")
        # textos dos lotes = textos dos arquivos (nada alterado)
        fin = {(r[0], r[1]): r for r in A.tsv_bruto(A.FINAL)[1]}
        e_all = {}
        for f in sorted(A.CENAS.glob("*.txt")):
            for e in __import__("tradfile").parse(f)[1]:
                e_all[(f.stem, str(e.idx))] = e
        bad = 0
        for f in sorted(L.glob("lote_*.txt")):
            ls = f.read_text(encoding="utf-8").split("\n")
            for i in range(0, len(ls) - 1, 3):
                cj, ce, ix = ls[i].split("|")[:3]
                e = e_all[(ce, ix)]
                ptx = e.pt if cj == "438" else A.des_csv(fin[(ce, ix)][5])
                bad += ls[i + 1] != "J: " + e.jp or ls[i + 2] != "P: " + ptx
        ok(bad == 0, "JP e PT dos lotes idênticos aos arquivos de origem")
        # ---- independência do histórico: zerar os motivos de pendentes.tsv não muda NENHUM estado
        cab, rows = A.tsv_bruto(A.CENS)
        io_ = cab.index("observacoes")
        mut = td / "pendentes_sem_motivos.tsv"
        mut.write_text("\n".join(["\t".join(cab)] + ["\t".join(r[:io_] + [""] + r[io_ + 1:]) for r in rows]) + "\n",
                       encoding="utf-8")
        rodar(td / "m", cens=mut)
        cob_m = tsv(td / "m" / "COBERTURA_AUDITORIA.tsv")
        campos = ("estado_linguistico", "verificacao_linguistica", "revisao_linguistica_concluida", "validacao_estrutural",
                  "apresentacao", "aprovacao_para_integracao", "revisao_humana_necessaria")
        ok(all(all(x[c] == y[c] for c in campos) for x, y in zip(cob, cob_m)),
           "sem os motivos históricos: estado, técnica e aprovação idênticos (histórico não decide nada)")
        ok(all(x["registro_historico"] != "—" for x in cob), "motivo histórico preservado no relatório (2.610)")
        # ---- técnicas idênticas ao script original
        if base.exists():
            tec = lambda rows: collections.Counter(  # noqa: E731
                (o["conjunto"], o["cena"], o["idx"], o["categoria"], o["gravidade"], o["descricao"])
                for o in rows if o["categoria"] not in A.LINGUISTICAS)
            ob = tsv(base / "OCORRENCIAS.tsv")
            ok(tec(ob) == tec(oco), f"ocorrências técnicas idênticas ao script original ({sum(tec(oco).values())})")
            cb = {(x["cena"], x["idx"]): x for x in tsv(base / "COBERTURA_AUDITORIA.tsv")}
            ok(all(cb[(x["cena"], x["idx"])][c] == x[c] for x in cob for c in
                   ("validacao_estrutural", "apresentacao", "forma_no_consolidado", "origem")),
               "COBERTURA: validação estrutural/apresentação/forma idênticas ao original")
            b4 = {(x["cena"], x["idx"]): x for x in tsv(base / "CONFERENCIA_438.tsv")}
            ok(all(b4[(x["cena"], x["idx"])][c] == x[c] for x in c438 for c in ("estrutural", "apresentacao")),
               "438: estrutural/apresentação idênticas ao original")
            b2 = {(x["cena"], x["idx"]): x for x in tsv(base / "CONFERENCIA_232.tsv")}
            ok(all(b2[(x["cena"], x["idx"])][c] == x[c] for x in c232 for c in ("codigos", "quebras", "caixas")),
               "232: códigos/quebras/caixas idênticos ao original")
            # ORIGEM_TRADUCOES_232.tsv excluído (07/11): os 2 campos que vinham dele saem das fontes preservadas
            ok(set(b2) == {(x["cena"], x["idx"]) for x in c232} and
               all(b2[(x["cena"], x["idx"])][c] == x[c] for x in c232 for c in ("versao_excel", "relacao_excel_frescura")),
               "232: versao_excel/relacao_excel_frescura derivadas = as da época do ORIGEM_TRADUCOES_232 (232 chaves)")
        else:
            print(f"(sem linha de base em {base}: comparação com o original pulada)")
        # ---- modo cópia de trabalho
        st2 = rodar(td / "c", "--consolidado", "revisao_final")
        cob2 = {(x["cena"], x["idx"]): x for x in tsv(td / "c" / "COBERTURA_AUDITORIA.tsv")}
        ok(st2["leitura_consolidado"].get("correção da revisão 1122") == 8 and
           all(x["texto_auditado"].startswith(A.COPIA.name) for x in cob2.values()),
           "modo revisao_final: audita a cópia e reconhece as 8 correções como origem do texto")
        ok(cob2[("_GSEN_0009T", "184")]["validacao_estrutural"] == "OK" and
           est[("_GSEN_0009T", "184")] == "CORRECAO_PENDENTE", "_GSEN_0009T@184: '=' some na cópia; correção ainda a confirmar")
        # ---- modo cópia TRABALHO_07NOV (REVISAO_FINAL + CORRECOES_TRABALHO_07NOV.tsv)
        if A.TRAB.exists():
            st3 = rodar(td / "t", "--consolidado", "trabalho")
            cob3 = tsv(td / "t" / "COBERTURA_AUDITORIA.tsv")
            oco3 = [o for o in tsv(td / "t" / "OCORRENCIAS.tsv") if o["conjunto"] == "2610"
                    and o["categoria"] not in A.LINGUISTICAS]
            regt = {(x["cena"], x["idx"]): x for x in tsv(A.CORRT)}
            copia = {(r[0], r[1]): r for r in A.tsv_bruto(A.COPIA)[1]}
            trab = {(r[0], r[1]): r for r in A.tsv_bruto(A.TRAB)[1]}
            ok(set(trab) == set(copia) and len(trab) == 2610 and
               all(trab[k] == copia[k] for k in copia if k not in regt) and
               all(trab[k][:5] + trab[k][6:] == copia[k][:5] + copia[k][6:] and copia[k][5] == regt[k]["pt_anterior"]
                   and trab[k][5] == regt[k]["pt_novo"] for k in regt),
               f"TRABALHO = REVISAO_FINAL fora das {len(regt)} chaves registradas; nelas só pt-br muda (anterior→novo)")
            ok(all(x["texto_auditado"].startswith(A.TRAB.name) for x in cob3) and
               sum(st3["leitura_consolidado"].values()) == 2610 and "DIVERGE da fonte" not in st3["leitura_consolidado"]
               and "escape CSV" not in st3["leitura_consolidado"],
               f"modo trabalho: 2.610 lidas, nenhuma diverge da fonte nem tem escape CSV {st3['leitura_consolidado']}")
            ok(not [o for o in oco3 if o["gravidade"] in ("BLOQUEANTE", "ALTA")],
               "modo trabalho: nenhum problema técnico BLOQUEANTE/ALTA nas 2.610")
            ok(st3["revisao_linguistica_2610"] == st["revisao_linguistica_2610"] and
               st3["aprovacoes"]["aprovadas_2610"] == 0,
               "modo trabalho: estados linguísticos idênticos aos do FINAL; nenhuma aprovação (correções seguem pendentes)")
        # ---- não sobrescreve sem preservar; lotes não sobrescrevem
        rodar(td / "f")
        ok(len(list((td / "f" / "_anteriores").glob("*/*.tsv"))) == 4, "2ª execução preserva os relatórios anteriores")
        try:
            rodar(td / "x", "--lotes", str(L))
            ok(False, "pasta de lotes não vazia deveria ser recusada")
        except SystemExit:
            ok(True, "pasta de lotes não vazia é recusada")
    h1 = {str(p): sha(p) for p in vigiados if p.is_file()}
    ok(h0 == h1, f"{len(h0)} arquivos de entrada/cenas/relatórios oficiais intactos (SHA-256)")
    print(f"\n{len(FALHAS)} falha(s)")
    sys.exit(1 if FALHAS else 0)


if __name__ == "__main__":
    main()
