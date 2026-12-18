#!/usr/bin/env python3
"""Fase 13: compila REVISAO_INDIVIDUAL.tsv (unidades realmente examinadas, com evidência) e PENDENCIAS_NAO_VERIFICADAS.tsv
(o que não pôde ser examinado adequadamente, mais recursos sem PT e pendências técnicas), a partir de:
_trabalho/base_2610.tsv, _trabalho/verificacoes_2610.tsv, _trabalho/lotes/*, ALTERACOES_EDITORIAIS.tsv e as fontes de 09–10/11.
Nenhuma revisão aqui é humana: todas são do Claude (IA) e assim rotuladas."""
import csv
import collections
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F13 = Path(__file__).resolve().parents[1]
csv.field_size_limit(10 ** 8)


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


def main():
    base = tsv(F13 / "_trabalho/base_2610.tsv")
    ver = {(r["cena"], r["idx"]): r for r in tsv(F13 / "_trabalho/verificacoes_2610.tsv")}
    lote = {}
    for p in sorted((F13 / "_trabalho/lotes").glob("L*_composicao.tsv")):
        for r in tsv(p):
            lote[(r["cena"], r["idx"])] = r["lote"]
    ach = collections.defaultdict(list)
    for r in tsv(F13 / "_trabalho/lotes/achados.tsv"):
        ach[(r["cena"], r["idx"])].append(r)
    alt = {(r["cena"], r["idx_jp"]): r for r in tsv(F13 / "ALTERACOES_EDITORIAIS.tsv") if r["cena"] != "envpsp"}
    QUEM = "Claude (IA), Fase 13 — NÃO é revisão humana"
    rev, pend = [], []
    for b in base:
        k = (b["cena"], b["idx"])
        v = ver[k]
        if b["escopo"] == "COMPLETA" or k in {("_KIFK_0012A", "382"), ("_KIFK_0021A", "70"), ("_KIFK_0022A", "98")}:
            a = ach.get(k, [])
            res = a[-1]["resultado"] if a else "SEM_DIVERGENCIA"
            nota = " / ".join(x["nota"] for x in a) if a else "JP × PT lidos individualmente: sentido, omissões/acréscimos, sujeito, negação, tempo, relações e registro conferidos; sem divergência"
            if k in alt and res == "SEM_DIVERGENCIA":
                res, nota = "CORRECAO", f"alterada por decisão {alt[k]['origem_decisao']}: {alt[k]['justificativa']}"
            rev.append([b["cena"], b["idx"], b["origem"], lote.get(k, "decisão K (07/11)"), QUEM,
                        "JP × PT individual (com EN quando havia sinal objetivo)", res, nota,
                        alt[k]["texto_escolhido_completo"] if k in alt else "", v["evidencia_objetiva"], v["sinais_de_atencao"] or "—"])
        else:
            if b["escopo"] == "OBJETIVA":
                motivo = b["por_que"]
                falta = "revisão semântica JP × PT (limite de conteúdo do projeto: não feita pelo Claude)"
            else:
                motivo = "revisão individual documentada em 07/11 (IA); não reexaminada nesta fase além da decisão K correspondente"
                falta = "aprovação editorial humana"
            pend.append(["unidade", b["cena"], b["idx"], b["categoria_f11"], motivo,
                         "verificações objetivas: " + (v["evidencia_objetiva"][:300] or "—"),
                         "sinais objetivos em aberto: " + (v["sinais_de_atencao"] or "nenhum"), falta,
                         "revisão humana especializada" if b["escopo"] == "OBJETIVA" else "aprovação editorial"])
    extra = [
        ["par de variantes", "_CKUR_0018A@28×_CKUR_0018B@28; _CKUR_0018A@40×_CKUR_0018B@40; _CKUR_0018A@71×_CKUR_0018B@79; "
         "_EMAN_0027A@74×_EMAN_0027A@215; _KIFK_0022A@48×_KIFK_0022A@108", "", "conteúdo reservado",
         "mesmo JP com PT diferente (G4 + 1 par novo)", "detectados pela verificação automática de variantes", "—",
         "escolher uma redação por par", "revisão humana especializada"],
        ["técnica", "_GSEN_0013T 702@145 → 156", "", "—", "ramo da condicional @144 (variável 12) não alcançado (Fase 12 C15)",
         "oráculo estático OK (Fase 11)", "—", "gameplay com outro estado da variável 12", "teste no jogo"],
        ["técnica", "_GSEN_0009T 702@216 → 218", "", "—", "percorrido sem erro; ramo não distinguível pelo oráculo (Fase 12 C10)",
         "oráculo estático OK", "—", "só lendo a variável na memória", "teste no jogo"],
        ["técnica", "#35 _GSEN_0027E@15", "", "—", "nunca vista no jogo (variável 15)", "layout em memória OK (3 linhas, 480 u)", "—",
         "inspeção visual", "teste no jogo"],
        ["técnica", "#13 _DSAO_0031A@70; #39 _KIFK_0007A@120", "", "—", "nunca vistas no jogo (Record/variável)", "layout OK", "—",
         "inspeção visual", "teste no jogo"],
        ["técnica", "_FAYA_0006G@73; _GSEN_0003A@72 (escala)", "", "conteúdo reservado", "métrica OK (x ≤ 425; folga 1 px no @72)",
         "Fase 12 RESULTADOS_ESCALA", "—", "olhar a captura", "conferência visual"],
        ["técnica", "20 falas com caixa nova + _GSEN_0009T@184", "", "conteúdo reservado", "geometria conferida (Fase 12)",
         "490/490 espaços, locutor, continuação", "—", "leitura do texto nas capturas da Fase 12", "conferência visual"],
        ["técnica", "áudio, vídeo e sincronia", "", "—", "testes headless são sem som (regra do projeto)", "—", "—",
         "conferência manual no PPSSPP", "teste manual"],
        ["texto", "_GSEN_0022A@28 (#31, restaurada)", "", "conteúdo reservado",
         "referência 'pro maninho' ao irmão fora do padrão M2 ('meu irmão'); mantida para não perder a validação no jogo",
         "—", "—", "trocar junto com um novo teste da fala", "rodada de padronizações"],
        ["texto", "risada ふふ → 'hihi' (13 unidades) × 'Fufu' (GLOSSARIO §1b)", "", "—", "padrão global; tratar com G1/G2",
         "lista em REVISAO_INDIVIDUAL (notas L06/L09/L13)", "—", "padronização global", "rodada de padronizações"],
        ["recurso sem PT", "91 balões de réplica", "", "—", "AUDITORIA_LINGUISTICA_09NOV/2b_BALOES_REPLICA_91.tsv (59 com proposta)",
         "—", "—", "adaptar tukkomi.py ao Disco 2; traduzir; teste visual", "próxima rodada de recursos"],
        ["recurso sem PT", "70 títulos do Álbum", "", "—", "AUDITORIA_LINGUISTICA_09NOV/2d_ALBUM_71.tsv (24 com proposta)", "—", "—",
         "traduzir; 2 passam de 44 caracteres", "próxima rodada de recursos"],
        ["recurso sem PT", "títulos e resumos do envpsp", "", "—",
         "AUDITORIA_LINGUISTICA_09NOV/2c_TITULOS_ENVPSP_232.tsv e 2e_METADADOS_ENVPSP_SEM_PT.tsv; 6109 já preenchido na candidata",
         "—", "—", "sincronizar_envpsp.py depois da importação + metadados", "próxima rodada de recursos"],
        ["recurso sem PT", "22 imagens com texto + selo da janela de Record (D12)", "", "—", "imagens_qa; textura do selo não identificada",
         "—", "—", "localizar e editar (padrão de qualidade de imagens do CLAUDE.md)", "próxima rodada de recursos"],
    ]
    cabR = ["cena", "idx", "origem_traducao", "lote", "revisor", "tipo_de_exame", "resultado", "evidencia_e_nota",
            "texto_escolhido_se_alterado", "evidencia_objetiva_automatica", "sinais_objetivos_conferidos"]
    cabP = ["tipo", "chave", "idx", "categoria", "motivo", "o_que_foi_verificado", "sinais", "o_que_falta", "como_fechar"]
    with open(F13 / "REVISAO_INDIVIDUAL.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cabR)
        w.writerows(rev)
    with open(F13 / "PENDENCIAS_NAO_VERIFICADAS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cabP)
        w.writerows(pend + extra)
    print("revisadas:", len(rev), collections.Counter(r[6] for r in rev))
    print("pendentes (unidades):", len(pend), collections.Counter(p[3][:40] for p in pend).most_common(6), "+ itens:", len(extra))


if __name__ == "__main__":
    main()
