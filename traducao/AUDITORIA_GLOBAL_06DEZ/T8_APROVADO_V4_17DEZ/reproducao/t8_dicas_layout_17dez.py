#!/usr/bin/env python3
"""T-8 (17/12/2026) — diagramação das 165 páginas das Dicas (D1 87, D2 78) no padrão aprovado pelo Mike.

Pedido: AG/PROMPT_MIKE_17DEZ_T8_EXECUCAO_IMEDIATA_SEM_HORARIO.md (+ ..._CORRECAO_COMPLETA_DICAS_D1_D2.md).

Padrão (medido no jogo, DIAGNOSTICO_DEPURADOR_16DEZ.md):
* título 0,82, y 42; se não couber antes do ícone (x 296), 2 linhas com 28 px (só os 5 do D1, quebras APROVADAS em 16/12);
* descrição 0,7, x 56, 24 px por linha; 1ª linha em y 80 (título de 1 linha) ou 108 (2 linhas) = 1 linha em branco depois do título;
* linhas cuja tinta (y+1…y+13) cruza o quadro do ícone (y 40–168, x ≥ 296, inclusive a parte transparente) ficam ≤ 360 unidades
  (x ≤ 292, perfil medido no JP pela AG06); as de baixo ≤ 580; a última linha tem de acabar antes do rodapé (y 244):
  título de 1 linha → 4 + 3 linhas; título de 2 linhas → 3 + 3 linhas;
* texto vigente preservado palavra por palavra (inclusive o parágrafo "__"); página que já respeita o perfil fica como está;
* as 9 páginas dos 5 títulos longos usam as quebras APROVADAS (proposta_titulo_2linhas_16dez/medidas_proposta_2linhas.json);
* as demais: a mesma quebra do E4 (programação dinâmica com as regras do quebra.py), por parágrafo.
Só leitura dos vigentes. Saída: AG/T8_CORRECAO_COMPLETA_17DEZ/DIAGRAMACAO_DICAS_D1_D2.tsv + envpsp_D{1,2}_T8.tsv (cópias do envpsp
com só o campo pt das páginas trocado; títulos do D1 com "\\n" = U+000A depois do espaço da quebra aprovada).
"""
import csv
import io
import re
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
import e4_revisao_dicas as E4  # noqa: E402  (W = construir.width; quebrar = DP do E4 com E4.LIMS)

AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
LEV = AG / "T8_DICAS_TITULOS_LONGOS_15DEZ/revisao_diagnostico_16dez/LEVANTAMENTO_TITULOS_DICAS_D1_D2.tsv"
APROV = AG / "T8_DICAS_TITULOS_LONGOS_15DEZ/proposta_titulo_2linhas_16dez/medidas_proposta_2linhas.json"
SAI = AG / "T8_CORRECAO_COMPLETA_17DEZ"
TITULOS_2L = {  # D1 — quebras aprovadas em 16/12 (folha da proposta em 2 linhas)
    "2534": ["Cachoeira casamenteira", "do Kiyomizu-dera"],
    "2542": ["Quanto mais chance", "de vencer, melhor"],
    "2578": ["Papel absorvente", "da tradicional loja de washi"],
    "2670": ["Nem Buda aguenta", "mais de três vezes"],
    "2728": ["Não tem como minha irmã ser", "tão fofa assim"],
}
REDACAO_E4 = {(1, "2533"), (2, "2610"), (2, "2611"), (2, "2614"), (2, "2700")}   # não cabem em 7 linhas com o texto vigente
# (8 linhas = a 8ª no rodapé): usa a reformulação compacta do E4 (justificada pelo JP em AG06/revisao_E4), AGUARDANDO a decisão do Mike
E4_TSV = AG / "AG06_dicas_sobre_icone/revisao_E4/REVISAO_DICAS_D1_D2.tsv"
# 17/12 (pedido AG/PROMPT_MIKE_17DEZ_T8_CINCO_PAGINAS_REDACAO.md): redação revisada contra JP/EN/PT vigente/E4, com as linhas escolhidas
# à mão (larguras conferidas por cabe()); substitui a compactação do E4 nas 4 páginas em que ela perdia nuance. A 2700 fica com o E4
# (só reordena a 1ª frase do vigente; nada perdido). Análise: T8_CORRECAO_COMPLETA_17DEZ/cinco_paginas_17dez/LEIA-ME.md. Aguarda o Mike.
REDACAO_17DEZ = {
    (1, "2533"): ["Um dos encerramentos dos três anos", "do colegial: estudo de campo", "de quatro dias e três noites percorrendo",
                  "Kyoto. Que eu tinha esquecido", "completamente, vocês sabem, né? O grande evento da viagem,",
                  "além do contato com a região e da história local, é falar de quem",
                  "a gente gosta com os amigos após o toque de recolher."],
    (2, "2610"): ["Convidar a Manami, amiga de infância", "e namorada há pouco tempo. Este ano", "somos os dois vestibulandos... bom, eu",
                  "até que estou na faixa de aprovação,", "e a Manami também parece tranquila. Último verão do colegial,",
                  "que é único—não é má ideia criar já uma lembrança de verão.",
                  "Mas convidar assim, todo formal, dá uma certa vergonha..."],
    (2, "2611"): ["Enfim universitários, graças à gentileza", "do avô da Manami fomos viajar", "para Kyoto. Eu, bem aflito com a nossa",
                  "relação que não avançava, topei", "sem pensar duas vezes... —quem diria que o vovô tinha tudo",
                  "na palma da mão. Bom, graças a ele reafirmamos o que sentimos",
                  "um pelo outro... então ao menos um obrigado eu vou dar."],
    (2, "2614"): ["Convidar a minha namorada, Lovely My", "Angel Ayase-tan. ......Ei, você aí,", "sem essa de \"nojento\". No outono,",
                  "em pleno vestibular, devemos nos ver", "menos, então o plano é encher este verão de lembranças.",
                  "Bem a calhar, ela avisou por e-mail que o trabalho já vai acabar:",
                  "vou buscá-la e, de quebra, convidar como quem não quer nada."],
}
LIM_1L = [360] * 4 + [580] * 3
LIM_2L = [360] * 3 + [580] * 3


def cabe(linhas, lims):
    return len(linhas) <= len(lims) and all(E4.W(x) <= lims[k] for k, x in enumerate(linhas) if x)


def quebrar(texto, lims):
    """Parágrafos separados por linhas em branco ("__", "____"…). Como no JP (2720, 2730), o último parágrafo (a nota "※") vai para a
    ÚLTIMA linha disponível e as linhas em branco preenchem o meio (pelo menos 1). Sem parágrafo: DP do E4 nas linhas do perfil."""
    pars = [p for p in re.split(r"_{2,}", texto)]
    if len(pars) == 1:
        E4.LIMS = lims
        r = E4.quebrar(texto)
        return r if r and cabe(r, lims) else None
    assert len(pars) == 2, texto
    a, b = pars
    for m in range(1, 3):                       # linhas da nota no fim
        E4.LIMS = lims[len(lims) - m:]
        rb = E4.quebrar(b)
        if rb is None or len(rb) != m:
            continue
        E4.LIMS = lims[:len(lims) - m - 1]
        ra = E4.quebrar(a)
        if ra is None:
            continue
        out = ra + [""] * (len(lims) - m - len(ra)) + rb
        return out if cabe(out, lims) else None
    return None


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    aprov = {r["descricao_token"]: r["descricao"] for r in json.load(open(APROV, encoding="utf-8"))}
    lev = list(csv.DictReader(open(LEV, encoding="utf-8"), delimiter="\t"))
    e4 = {(int(r["disco"]), r["token"]): r["pt_revisado"] for r in csv.DictReader(open(E4_TSV, encoding="utf-8"), delimiter="\t")}
    tab, novos = [], {1: {}, 2: {}}
    for d in (1, 2):
        env = {r["token"]: r for r in csv.DictReader(open(ROOT / f"traducao/disco{d}/sistema/envpsp.tsv", encoding="utf-8"),
                                                     delimiter="\t")}
        for e in (x for x in lev if x["disco"] == str(d)):
            tit = e["token"]
            dois = d == 1 and tit in TITULOS_2L
            if dois:
                assert " ".join(TITULOS_2L[tit]) == env[tit]["pt"], tit
                novos[d][tit] = TITULOS_2L[tit][0] + " \\n" + TITULOS_2L[tit][1]
            lims = LIM_2L if dois else LIM_1L
            for pg, tok in enumerate(e["paginas_tokens"].split(","), 1):
                ant = env[tok]["pt"]
                linhas_ant = ant.split("_")
                if d == 1 and tok in aprov:          # as 9 páginas aprovadas são do D1 (os tokens se repetem no D2)
                    nova, fonte = aprov[tok], "aprovada 16/12 (proposta em 2 linhas)"
                elif (d, tok) in REDACAO_17DEZ:
                    nova, fonte = REDACAO_17DEZ[(d, tok)], "REDAÇÃO REVISADA 17/12 (texto alterado; aguarda conferência do Mike)"
                elif (d, tok) in REDACAO_E4:
                    nova, fonte = e4[(d, tok)].split("_"), "REDAÇÃO E4 mantida 17/12 (só reordena a 1ª frase; aguarda conferência do Mike)"
                elif cabe(linhas_ant, lims):
                    nova, fonte = linhas_ant, "já correta: mantida"
                else:
                    nova, fonte = quebrar(ant, lims), "requebra (DP do E4, texto igual)"
                if nova is None:
                    estado = "NAO_CABE"
                    nova = []
                else:
                    if (d, tok) not in REDACAO_E4:
                        assert " ".join(nova).split() == ant.replace("_", " ").split(), tok   # mesmas palavras, mesma ordem
                        assert ("__" in ant) == ("" in nova), tok
                    estado = "OK" if cabe(nova, lims) else "FORA_DO_PERFIL"
                novo = "_".join(nova)
                if nova and novo != ant:
                    novos[d][tok] = novo
                tab.append([d, e["no"], tit, tok, pg, e["n_paginas"], 2 if dois else 1, 108 if dois else 80, ant, novo,
                            "sim" if novo != ant else "não", " ".join(str(E4.W(x)) for x in nova), len(nova), fonte, estado])
    cab = ["disco", "no", "token_titulo", "token_pagina", "pagina", "n_paginas", "linhas_titulo", "y_descricao", "pt_vigente",
           "pt_t8", "alterada", "larguras_u", "n_linhas", "origem", "estado"]
    with open(SAI / "DIAGRAMACAO_DICAS_D1_D2.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(tab)
    # cópias do envpsp com só o campo pt trocado (mesmo método do E4: edição por linha, round-trip conferido)
    for d in (1, 2):
        bruto = (ROOT / f"traducao/disco{d}/sistema/envpsp.tsv").read_bytes().decode("utf-8")
        linhas = bruto.split("\n")
        ip = linhas[0].split("\t").index("pt")
        n = 0
        for k, ln in enumerate(linhas):
            if not ln or "\t" not in ln:
                continue
            campos = next(csv.reader([ln], delimiter="\t"))
            if campos[0] in novos[d]:
                buf = io.StringIO()
                csv.writer(buf, delimiter="\t", lineterminator="").writerow(campos)
                assert buf.getvalue() == ln, campos[0]
                campos[ip] = novos[d][campos[0]]
                buf = io.StringIO()
                csv.writer(buf, delimiter="\t", lineterminator="").writerow(campos)
                linhas[k] = buf.getvalue()
                n += 1
        assert n == len(novos[d])
        (SAI / f"envpsp_D{d}_T8.tsv").write_bytes("\n".join(linhas).encode("utf-8"))
    import collections
    print("páginas:", collections.Counter(r[0] for r in tab), "| estado:", collections.Counter((r[0], r[14]) for r in tab))
    print("alteradas:", collections.Counter((r[0], r[10]) for r in tab), "| origem:", collections.Counter((r[0], r[13]) for r in tab))
    print("strings trocadas no envpsp:", {d: len(v) for d, v in novos.items()})
    for r in tab:
        if r[14] != "OK":
            print("PROBLEMA", r[0], r[3], r[14], r[8][:80])


if __name__ == "__main__":
    main()
