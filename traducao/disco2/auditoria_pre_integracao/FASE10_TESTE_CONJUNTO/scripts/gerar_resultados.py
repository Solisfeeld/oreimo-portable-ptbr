#!/usr/bin/env python3
"""Fase 10: gera RESULTADOS_RECORDS.tsv e RESULTADOS_7_FALAS.tsv a partir das execuções do PPSSPP (relatorio.json) e do
mapa JP → RT do construtor experimental (somente leitura). Cada linha cita a trilha do oráculo observada no jogo."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import verificar_pre_build as PB  # noqa: E402

F10 = PB.F10
E = ROOT / "testes/inspecao_v4_f10/execucoes"
RJ = PB.OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
NOMES = PB.construir.load_names(disco="2")
_inv = {}


def jp_de(cena, rt):
    """índice JP do bloco RT (None = caixa de continuação inserida)."""
    if cena not in _inv:
        ent = PB.tradfile.parse(PB.SANDBOX / "traducao/disco2/cenas" / f"{cena}.txt")[1]
        _, mp, _, _ = PB.construir_cena(PB.T9.EX, RJ.obj(cena), ent, NOMES)
        _inv[cena] = {v: k for k, v in mp.items()}
    return _inv[cena].get(rt)


def trilha(ex, cena=None):
    r = json.loads((E / ex / "relatorio.json").read_text())
    return [x["bloco"] for x in r["trilha"] if cena is None or x.get("cena", cena) == cena]


def trecho(t, a, b):
    """subtrilha do primeiro a até o primeiro b depois dele (inclusive)."""
    i = t.index(a)
    j = t.index(b, i)
    return t[i:j + 1]


def fmt(t):
    return " ".join(map(str, t))


def records():
    A1, A2 = "_GSEN_0024A_A1_record54_direita", "_GSEN_0024A_A2_record_esquerda"
    C1, C2 = "_GSEN_0024A_C1_cadeia_0024A_0025A_0027E", "_GSEN_0024A_C2_cadeia_RT_0024A_0025A_0027E"
    B25, B25C, B25I = "_GSEN_0000A_B25_cadeia_0000A_0003A", "_GSEN_0003A_B25c_sem_record", "_GSEN_0003A_B25_record47"
    B29, B29C = "_GSEN_0013T_B29_replica115", "_GSEN_0013T_B29c_sem_replica"
    B32 = "_GSEN_0023A_B32_padrao_sem_R52"
    c1_0024 = trilha(C1)[:200]
    linhas = [
        # id, cena, bloco RT, tipo, opção/Record, destino RT, contagem, execução, ação, trilha, esperado (pela JP), resultado, obs
        ("R1", "_GSEN_0024A", 185, "1301", "op2 Record 54 (DEFENDER)", 251, 3, A1, "→ + □ na 2ª janela",
         fmt(trecho(trilha(A1), 186, 288)), "JP (Fase 8, jp_G2_record_direita): 185 186 187 → 250…257 265 266 → 286; mapeado para RT: "
         "186 187 188 → 251…259 267 268 → 288 (RT tem a continuação 255 a mais)", "OK",
         "defeito da V4 (ramo pulado: destino 250) corrigido; trilha = JP mapeada (comparacao_trilhas_0024A.json) e = Fase 8 exp"),
        ("R2", "_GSEN_0024A", 185, "1301", "op1 Record 53 (LUTAR)", 190, 3, A2, "← + □ na 2ª janela",
         fmt(trecho(trilha(A2), 186, 288)), "JP: destino 189 → RT 190; ramo 190…249 e volta ao 288", "OK",
         "1ª opção continua funcionando; trilha = Fase 8 exp (esquerda)"),
        ("R3", "_GSEN_0024A", 90, "1301", "op2 Record 54", 147, 5, A1, "→ + □ na 1ª janela",
         fmt(trecho(trilha(A1), 91, 147)), "JP: destino 147, janela de 5 falas (91–95)", "OK", "também em C1 e C2"),
        ("R4", "_GSEN_0024A", 90, "1301", "op1 Record 53", 97, 5, A2, "← + □ na 1ª janela",
         fmt(trecho(trilha(A2), 91, 97)), "JP: destino 97", "OK", ""),
        ("R5", "_GSEN_0024A", 301, "1301", "Record 55 (1 opção)", 306, 3, C2, "← + □",
         fmt(trecho(trilha(C2, "_GSEN_0024A"), 302, 367)) + " → 703@376 → _GSEN_0025A",
         "JP @299: destino 304 → RT 306; com o Record, 703 para _GSEN_0025A", "OK",
         "troca de cena reconhecida pelo roteiro (RAM com falas da _GSEN_0025A)"),
        ("R6", "_GSEN_0024A", 301, "1301", "sem Record (caminho padrão)", "—", 3, C1, "nenhuma escolha",
         fmt(trecho(c1_0024, 302, 390)) + " → 703@400 → _GSEN_0027E",
         "JP: 702 → 375 (RT 377) e 703 para _GSEN_0027E", "OK",
         "C1 usou por engano índices JP no plano (184/299), por isso não deu os Records 54/55 nas janelas 2 e 3: vale como teste do caminho padrão"),
        ("R7", "_GSEN_0025A", 57, "1301", "op2 Record 54", 96, 3, C2, "→ + □",
         fmt(trecho(trilha(C2, "_GSEN_0025A"), 58, 96)), "JP: destino 96, janela 58–60", "OK", "leva ao ramo da fala #33"),
        ("R8", "_GSEN_0025A", 188, "1301", "Record 55 não dado", "—", 4, C2, "nenhuma escolha",
         fmt(trecho(trilha(C2, "_GSEN_0025A"), 189, 244)) + " → 703 → _GSEN_0027E", "JP: caminho padrão 702 → 239 (RT 240)", "OK", ""),
        ("R9", "_GSEN_0003A", 62, "1301", "Record 47 (Veterano do Assédio)", 66, 2, B25, "← + □ (Record obtido no 1300 de _GSEN_0000A@86)",
         fmt(trecho(trilha(B25, "_GSEN_0003A"), 63, 73)), "JP: destino 66, janela 63–64", "OK", "leva ao ramo da fala #25"),
        ("R10", "_GSEN_0003A", 62, "1301", "sem Record (ISO de inspeção, jogo novo)", "—", 2, B25C, "nenhuma janela na tela",
         fmt(trecho(trilha(B25C), 63, 93)), "JP: 702@65 → 93", "OK",
         f"em jogo novo a janela não aparece (o Record 47 ainda não foi obtido); idem em {B25I}"),
        ("R11", "_GSEN_0023A", 68, "1301", "Record 52 não dado", "—", 7, B32, "nenhuma escolha (janela na tela)",
         fmt(trecho(trilha(B32), 74, 81)), "JP: janela 74…; caminho padrão", "OK", "caminho da fala #32"),
        ("R12", "_GSEN_0013T", 115, "1400", "réplica □ (Conversa a Dois)", 118, "—", B29, "□ na fala 117",
         fmt(trecho(trilha(B29), 117, 142)), "JP: réplica → 118; 702@130 → 141 (RT 702@131 → 142)", "OK",
         "+18 remapeado 131→132 e 702 141→142 pela continuação 125; leva ao ramo da fala #29"),
        ("R13", "_GSEN_0013T", 115, "1400", "sem réplica", 132, "—", B29C, "nenhuma",
         fmt(trecho(trilha(B29C), 117, 142)), "JP: destino +18 131 → RT 132 (bloco 0), primeira fala 134", "OK", ""),
        ("R14", "_GSEN_0027E", 11, "1 (condicional var15 vs 4)", "estado de jogo novo/rota testada", "—", "—", C2, "nenhuma",
         fmt(trecho(trilha(C2, "_GSEN_0027E"), 10, 16)), "JP: mesmo condicional; 702@12 → 15 / 702@14 → 16", "OK (ramo @13)",
         "o ramo @15 (fala #35) não foi alcançado: depende de var15, sem gravador identificado nos scripts"),
    ]
    cab = ["id", "cena", "bloco_RT", "bloco_JP", "tipo", "opcao", "destino_RT", "destino_JP", "contagem_RT", "execucao", "acao",
           "trilha_do_oraculo_no_jogo", "esperado_pela_JP", "resultado", "observacoes"]
    with open(F10 / "RESULTADOS_RECORDS.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        for (i, cena, b, tipo, op, dest, cont, ex, acao, tr, esp, res, obs) in linhas:
            w.writerow([i, cena, b, jp_de(cena, b), tipo, op, dest, jp_de(cena, dest) if isinstance(dest, int) else "—", cont,
                        ex, acao, tr, esp, res, obs])
    print("RESULTADOS_RECORDS.tsv:", len(linhas))


def falas():
    C2 = "_GSEN_0024A_C2_cadeia_RT_0024A_0025A_0027E"
    pt = {}
    for cena, idx in [("_GSEN_0003A", 69), ("_GSEN_0013T", 124), ("_GSEN_0022A", 28), ("_GSEN_0023A", 77),
                      ("_GSEN_0025A", 156), ("_GSEN_0027E", 13), ("_GSEN_0027E", 15)]:
        for e in PB.tradfile.parse(PB.SANDBOX / "traducao/disco2/cenas" / f"{cena}.txt")[1]:
            if e.idx == idx:
                pt[(cena, idx)] = e.pt
    L = [
        (25, "_GSEN_0003A", 69, "69+70", "2 (3+3 linhas)", 453, "_GSEN_0000A_B25_cadeia_0000A_0003A",
         "cadeia real _GSEN_0000A → 0001T → 0002A → 0003A; Record 47 (obtido em 0000A@86) dado na janela 62",
         "SIM", "SIM: caixa 1 termina em “né?!」”, caixa 2 começa em “「Por que não ensina…” e termina em “…passivo!!」”",
         "Sena nas duas caixas; anterior @68 Kyousuke (JP, sem PT, preexistente); seguinte @71 narração (JP, sem PT, preexistente)",
         "≤ 480; 3 linhas por caixa; “Às”, “não” corretos; sem marcadores", "SIM: @71, @72, @73",
         "CONFERIDA_NO_JOGO", "NAO (não testada antes: dependia do Record 47)", "capturas/B25_0003A_69/",
         "quebra da caixa 2 após “truques” (evita “para o” no fim da linha), regra de quebra do construtor"),
        (29, "_GSEN_0013T", 124, "124+125", "2 (3+3 linhas)", 459, "_GSEN_0013T_B29_replica115",
         "ISO de inspeção (pasta inteira da cena); réplica □ no 1400@115", "SIM",
         "SIM: caixa 1 termina em “ou um menino que,」”, caixa 2 começa em “「por ser bonito,…” e termina em “…de mulher...」”",
         "Sena nas duas caixas; anterior @123 Sena “Claro! É um ponto que não pode faltar!”; seguinte @127 Sena (JP, sem PT, preexistente)",
         "≤ 480; 3 linhas por caixa; “hétero”, “forçado” corretos; sem marcadores", "SIM: @127, @128, @130 e retorno 702 → 142",
         "CONFERIDA_NO_JOGO", "SIM (aprovação anterior invalidada; refeita)", "capturas/B29_0013T_124/",
         "caixa 1 termina no meio da frase, numa vírgula (divisão automática do construtor)"),
        (31, "_GSEN_0022A", 28, "28+29", "2 (1+3 linhas)", 473, "_GSEN_0022A_B31_padrao",
         "ISO de inspeção; caminho padrão (a cena não tem janelas nem desvios)", "SIM",
         "SIM: caixa 1 “Não, espera, … acabar chorando!”; caixa 2 “Mas aí eu contaria … também é tentadora!”",
         "monólogo da Sena (narração, sem nome, como as vizinhas); anterior @27 e seguinte @30 em PT", "≤ 480; “opção”, “é” corretos",
         "SIM: @30, @31, @32", "CONFERIDA_NO_JOGO", "SIM (aprovação anterior invalidada; refeita)", "capturas/B31_0022A_28/",
         "caixa 1 com uma linha só: a divisão cai no fim da frase “…acabar chorando!”"),
        (32, "_GSEN_0023A", 77, "77", "1 (3 linhas)", 433, "_GSEN_0023A_B32_padrao_sem_R52",
         "ISO de inspeção; caminho padrão (Record 52 não dado na janela 68)", "SIM",
         "SIM: “Nossa... se você ficar … alvoroçadas, sabia...?”", "Sena; anterior @75 Kyousuke “Ah, é mesmo.”; seguinte @79 Kyousuke “A-até aqui tem!?”",
         "≤ 480; “você”, “alvoroçadas” corretos", "SIM: @79, @81", "CONFERIDA_NO_JOGO", "SIM (aprovação anterior invalidada; refeita)",
         "capturas/B32_0023A_77/", "ícone ESCOLHA na tela: a janela do Record 52 (7 falas) ainda está aberta; esperado"),
        (33, "_GSEN_0025A", 156, "156", "1 (3 linhas)", 480, C2,
         "cadeia real _GSEN_0024A → 0025A (Record 55 em 0024A@301) e Record 54 na janela 0025A@57", "SIM",
         "SIM: “Essa é a minha fala! … peitos da Sena-chan!”", "Akagi; anterior @155 Kyousuke em PT; seguinte @157 Akagi em JP (sem PT, preexistente: passa da largura da caixa)",
         "= 480 (no limite, dentro da caixa); “é”, “peitos” corretos", "SIM: @157, @158, @159 e 702 → 186",
         "CONFERIDA_NO_JOGO", "NAO (não testada antes: dependia do Record 54/defeito do construtor)", "capturas/B33_0025A_156/", ""),
        (34, "_GSEN_0027E", 13, "13", "1 (3 linhas)", 480, C2,
         "rota real (C1 sem Records 54/55 e C2 com eles): o condicional var15@11 vai a @13 nas duas", "SIM",
         "SIM: “No fim das contas, … esse último ponto da contagem.”", "narração; anterior @10 e seguinte @16 em PT",
         "= 480; “último” correto", "SIM: 702@14 → @16 “E o meu presente é......”", "CONFERIDA_NO_JOGO",
         "SIM (aprovação anterior invalidada; refeita na rota real)", "capturas/B34_0027E_13/", "C1 passou por @13 mas sem captura; a captura é da C2"),
        (35, "_GSEN_0027E", 15, "15", "1 (3 linhas, previsto)", 480, "—",
         "não alcançada: o condicional @11 (var15 comparada com 4) levou a @13 em todas as rotas testadas", "NÃO VISTA", "—", "—",
         "só verificação em memória (pré-build): 3 linhas, maior 480", "—", "NAO_CONFERIDA",
         "NAO (não testada antes)", "evidencias/var15_0027E.txt",
         "depende de var15 (contagem de eventos anteriores); nenhum bloco gravador identificado nos scripts das cenas; exige gameplay "
         "real da rota Sena com outro estado. Texto quase igual ao da #34 (mesmas duas primeiras linhas)"),
    ]
    cab = ["n", "cena", "idx_JP", "blocos_RT", "caixas", "maior_linha_u", "execucao", "como_foi_alcancada", "texto_completo_visto",
           "continuidade_entre_caixas", "locutor_e_vizinhas", "largura_linhas_acentos_marcadores", "cena_continua_depois",
           "estado", "inspecao_anterior_invalidada", "evidencia", "observacoes", "pt_restaurado"]
    with open(F10 / "RESULTADOS_7_FALAS.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        for r in L:
            w.writerow(list(r) + [pt[(r[1], r[2])]])
    print("RESULTADOS_7_FALAS.tsv:", len(L))


if __name__ == "__main__":
    records()
    falas()
