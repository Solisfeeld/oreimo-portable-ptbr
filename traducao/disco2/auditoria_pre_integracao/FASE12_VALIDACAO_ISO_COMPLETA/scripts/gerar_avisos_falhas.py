#!/usr/bin/env python3
"""Fase 12: AVISOS_E_FALHAS.tsv — os 19 avisos REFORMULAR? do importador (+ a 20ª caixa nova, sem aviso) e as 4 falhas do
teste_auditoria_d2, com diagnóstico (editorial × técnico) e a ligação com a conferência no PPSSPP (RESULTADOS_20_CAIXAS.tsv).
Sem texto de fala."""
import csv
import json
import sys
from pathlib import Path

F12 = Path(__file__).resolve().parents[1]
R11 = Path("/home/mike/Documentos/Oreimo/build/fase11/raiz")
F11 = Path("/home/mike/Documentos/Oreimo/traducao/disco2/auditoria_pre_integracao/FASE11_ENSAIO_IMPORTACAO")
sys.path.insert(0, str(R11 / "ferramentas"))
import construir  # noqa: E402
import quebra  # noqa: E402
import tradfile  # noqa: E402


def main():
    avisos = {(r["cena"], int(r["idx"])) for r in csv.DictReader(open(F11 / "evidencias/ensaio_B_avisos_de_caixa.tsv",
                                                                       encoding="utf-8"), delimiter="\t")}
    alvos = json.loads((F12 / "evidencias/alvos.json").read_text(encoding="utf-8"))
    cx = {(r["cena"], int(r["idx_jp"])): r for r in csv.DictReader(open(F12 / "RESULTADOS_20_CAIXAS.tsv", encoding="utf-8"),
                                                                    delimiter="\t")}
    diag = json.loads((F12 / "evidencias/auditoria_d2/diagnostico.json").read_text(encoding="utf-8"))
    cab = ["id", "origem", "cena", "idx_jp", "aviso_ou_falha", "medida", "diagnostico", "natureza", "problema_tecnico_de_exibicao",
           "conferencia_no_PPSSPP", "acao_necessaria"]
    rows = []
    n = 0
    for a in alvos:
        if a["tipo"] != "caixa_continuacao":
            continue
        k = (a["cena"], a["idx_jp"])
        _, us = tradfile.parse(R11 / f"traducao/disco2/cenas/{a['cena']}.txt")
        u = next(x for x in us if x.idx == a["idx_jp"])
        manual = "¶" in u.pt
        g = construir._LAYOUT.n_lines(u.pt.split(), a["fala"]) if not manual else 0
        r = cx.get(k, {})
        n += 1
        if k in avisos:
            aviso, med = "REFORMULAR?(excede por 1 linha)", f"quebra gulosa = {g} linhas (limite 3 por caixa) → {a['caixas']} caixas, linhas {'/'.join(map(str, a['linhas_por_caixa']))}"
            dg = ("a fala ocupa uma linha além de uma caixa; o construtor a divide em 2 caixas sem cortar nada. O aviso só aponta "
                  "a possibilidade de uma reformulação fiel ao JP que caiba numa caixa")
        else:
            aviso = "sem aviso (divisão manual ¶ no PT)" if manual else "sem aviso"
            med = f"PT com ¶ manual → {a['caixas']} caixas, linhas {'/'.join(map(str, a['linhas_por_caixa']))}"
            dg = ("a 2ª caixa vem de um ¶ escrito na tradução (divisão escolhida por quem traduziu); o importador não calcula "
                  "REFORMULAR? quando há ¶ (humana_disco2._conferir: g = 0). Mesma situação técnica das outras 19")
        rows.append([f"A{n:02d}", "importador (ensaio B da Fase 11) / auditar_caixas", a["cena"], a["idx_jp"], aviso, med, dg,
                     "EDITORIAL (oportunidade de reformulação)" if k in avisos else "EDITORIAL (escolha da tradução)",
                     "NÃO, se a conferência no jogo confirmar" if not r else
                     ("NÃO" if r.get("resultado", "").startswith("CONFERIDA") else "VER conferência"),
                     f"{r.get('resultado', 'NÃO CONFERIDA')} ({r.get('caixas_vistas', '0/2')} caixas; {r.get('execucao', '—')})",
                     "nenhuma técnica; decisão editorial opcional (revisão humana)"])
    oc = diag["ocorrencias_tecnicas"]
    causas = "; ".join(f"{k}: {v}" for k, v in oc["diferencas_por_causa"].items())
    rows += [
        ["T1", "teste_auditoria_d2 (cópia da raiz F11)", "—", "—", "FALHA ocorrências técnicas idênticas ao script original (2817)",
         f"base 07/11: {oc['base_07nov']}; agora: {oc['agora']}; diferenças: {causas}",
         "preexistente (Fase 10: as 43 da V4). Toda diferença é a ocorrência 'a unidade já tem PT no arquivo de cena (não deveria: "
         "ainda não integrada)': a linha de base é de 07/11, anterior à integração; agora são as 43 + as 2.567 importadas",
         "LINHA DE BASE DESATUALIZADA (não é defeito)", "NÃO", "—", "atualização autorizada da linha de base depois da importação oficial"],
        ["T2", "teste_auditoria_d2", "—", "—", "FALHA COBERTURA: validação estrutural/apresentação/forma idênticas ao original",
         "; ".join(f"{k}: {v}" for k, v in diag["cobertura"].items()),
         "preexistente; mesma causa: só muda validacao_estrutural, e só por 'PT na cena'", "LINHA DE BASE DESATUALIZADA", "NÃO", "—",
         "idem T1"],
        ["T3", "teste_auditoria_d2", "—", "—", "FALHA modo trabalho: nenhum problema técnico BLOQUEANTE/ALTA nas 2.610",
         "; ".join(f"{k}: {v}" for k, v in diag["modo_trabalho_bloqueante_alta"].items()),
         "preexistente; as BLOQUEANTE são todas 'PT na cena' (2.610 = 43 + 2.567); nenhuma outra",
         "LINHA DE BASE DESATUALIZADA", "NÃO", "—", "idem T1"],
        ["T4", "teste_auditoria_d2", "_GSEN_0009T", 184, "FALHA _GSEN_0009T@184: '=' some na cópia; correção ainda a confirmar",
         f"modo revisao_final: validacao_estrutural = '{diag['_GSEN_0009T@184']['modo_revisao_final_validacao_estrutural']}…'; "
         f"estado = {diag['_GSEN_0009T@184']['estado_linguistico']}; ocorrências = "
         + "; ".join(f"{c}/{g}" for c, g, _ in diag["_GSEN_0009T@184"]["ocorrencias_modo_revisao_final"]),
         "nova só porque a unidade agora tem PT na cena (é uma das 2.567). As duas metades do teste: (1) o '=' some — sim: no modo "
         "revisao_final não há mais a ocorrência 'glifos fora da fonte'; resta só 'PT na cena'; (2) a correção continua a confirmar — "
         "sim: CORRECAO_PENDENTE. O texto da cena usa '＝' (U+FF1D, existe na fonte, avanço 18 u), como o JP",
         "DIVERGÊNCIA EDITORIAL PENDENTE (decisão de 07/11) + linha de base desatualizada; não estrutural", "NÃO",
         cx.get(("_GSEN_0009T", 184), {}).get("resultado", "ver RESULTADOS_20_CAIXAS (bloco 187)"),
         "seu OK para a correção de 07/11; depois, atualização autorizada da linha de base"],
    ]
    with open(F12 / "AVISOS_E_FALHAS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(rows)
    print(len(rows), "linhas")


if __name__ == "__main__":
    main()
