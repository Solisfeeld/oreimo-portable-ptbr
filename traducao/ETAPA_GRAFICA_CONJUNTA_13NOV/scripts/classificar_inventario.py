#!/usr/bin/env python3
"""Etapa gráfica (13/11): INVENTARIO_DISCO1.tsv / INVENTARIO_DISCO2.tsv — classificação de cada grupo de textura com texto.

Categorias (pedido do Mike): 1 traduzida e aparentemente correta · 2 traduzida com problema visual · 3 ainda em japonês ·
4 sem necessidade de tradução (decisão registrada) · 5 análise não concluída.
"Aparentemente correta" NÃO é aprovação: a coluna aprovacao_mike só repete o que está registrado em imagens_qa/STATUS.
Fontes da situação: traducao/discoN/sistema/imagens_qa.tsv, FASE14…/IMAGENS_TEXTO.tsv, BALOES_91.tsv, PERMANECE_EM_JAPONES.tsv.
"""
import csv
import re
from pathlib import Path

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
csv.field_size_limit(10 ** 8)
rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))


def d1(r):
    n = r["recurso"]
    if re.match(r"TK[A-Z]\d+[A-Z]\.gim", n):
        return 1, "balão de réplica", "APROVADO DEFINITIVAMENTE pelo Mike (30/10), 242 balões", "imagens_qa D1 (TK*)"
    if n.startswith("CUT_ORN"):
        return 1, "cut-in de obtenção de O.R.E. ('Pegou!')", "decisão final do Mike (25/10)", "imagens_qa D1 (CUT_ORN01–64)"
    if n.startswith("CUT_PCUT"):
        return 1, "cut-in (Conversa a Dois / Fuga)", "aprovado (PCUT03: ajuste de 31/10 aguarda conferência do Mike)", "imagens_qa D1"
    if re.match(r"s2_t00\d", n):
        return 5, "carimbo (s2_t001–007)", "aprovado fora do jogo; uso no jogo não localizado", "imagens_qa D1"
    if n.startswith("bd_"):
        return 5, "minijogo (quebra-blocos)", "validado tecnicamente; minijogo sem acesso no jogo (31/10); sem aprovação", "imagens_qa D1"
    if n.startswith("CG200A"):
        return 1, "aviso de ficção", "APROVADO no PPSSPP (teste34)", "imagens_qa D1"
    tab = {"sg_title_select": ("menu do título", "APROVADO no PPSSPP (teste19); verde/desativado só fora do jogo"),
           "sg_start": ("tela 'push start'", "APROVADO no PPSSPP (teste21)"),
           "sg_auto_skip": ("aba da caixa de diálogo", "APROVADO no PPSSPP (teste31)"),
           "sg_new": ("etiqueta NOVO", "APROVADO no PPSSPP (teste31)"), "sg_go": ("cursor 'Ir'", "APROVADO no PPSSPP (teste29)"),
           "sg_page": ("balão 'página'", "APROVADO no PPSSPP (teste31)"), "sg_hint": ("dicas BOA!!/RUIM!", "aprovado fora do jogo"),
           "sg_systex": ("avisos Autossalvar/Pular/Auto", "aprovação definitiva do Mike (31/10); não reproduzido no jogo"),
           "os_icon": ("ícones ESCOLHA/USAR?/USOU!!", "visto no jogo (13/11, R53: ESCOLHA, USAR?, USOU!!)"),
           "ORN99": ("ícone CUIDADO! (Fuga de emergência)", "APROVADO no PPSSPP (versão anterior); final visto no jogo (v36)"),
           "al_new": ("selo NOVO do Álbum", "APROVADO no PPSSPP (teste24/25) + ajuste 31/10"),
           "et_icon": ("rótulos dos Extras", "APROVADO no PPSSPP (teste27) + ajuste 31/10"),
           "et_bg": ("cabeçalho dos Extras", "visto no jogo; defeito objetivo corrigido (31/10)"),
           "fl_info": ("painel Informações (Fluxograma)", "visto no jogo (v69_extras / fluxo27)")}
    for k, (tipo, est) in tab.items():
        if n.startswith(k):
            return 1, tipo, est, "imagens_qa D1"
    return 5, "?", "não classificado", ""


def d2(r):
    n, en, pt = r["recurso"], r["en_altera"], r["pt_altera"]
    pend = {"CKUR_0016TA", "CKUR_0016TB", "CKUR_0016TC", "CKUR_0020TB", "CKUR_0020TC", "FAYA_0005TC", "GSEN_0001TC", "GSEN_0005TA", "KIFK_0030TA"}
    base = n.split(".")[0]
    if re.match(r"[A-Z]{4}_\d{4}T[A-C]\.gim", n):
        if base in pend:
            return 3, "balão de réplica", "JP: fala de referência de conteúdo reservado (F14)", "BALOES_91.tsv"
        return 1, "balão de réplica", "PT na candidata F14; revisão visual do Mike pendente (13 vistos no jogo na F14)", "BALOES_91.tsv"
    if n.startswith("CUT_ORN") and pt == "sim":
        return 1, "cut-in 'Pegou!' / Sim/Não", "PT na candidata; Mike não concordou com os resultados em 04/11 (revisão suspensa)", "imagens_qa D2"
    if n.startswith("ORN1") and pt == "sim":
        return 1, "ícone Sim/Não (ORN100/101)", "PT na candidata; Mike não concordou com os resultados em 04/11", "imagens_qa D2"
    if n.startswith("ORN") and pt == "não":
        return 4, "ícone/nome de Record em imagem", "mantido em JP por analogia à decisão do Disco 1 (25/10: ícones de Record com a arte JP); o EN traduziu 12 — CONFIRMAR com o Mike", "F14 IMAGENS_TEXTO (D12)"
    cg = {"CG201C": (1, "onomatopeia ギャー → 'AAAI~'", "nova na F14; vista no jogo; revisão do Mike pendente"),
          "CG226B": (3, "大好き à mão sobre CG", "JP (F14: escrita à mão sobre foto; pendente)"),
          "CG300A": (1, "aviso de ficção do Disco 2", "PT desde a F11; revisão visual suspensa (04/11)"),
          "CG301A": (5, "cartão de troca de ponto de vista", "não é usado por nenhum bloco (F14); fica JP"),
          "CG306A": (5, "cartão de troca de ponto de vista", "não é usado por nenhum bloco (F14); fica JP"),
          "CG312A": (3, "título da rota do Daisuke (pincel)", "JP (F14: reconstrução de arte a pincel)")}
    if base in cg:
        c, t, e = cg[base]
        return c, t, e, "F14 IMAGENS_TEXTO"
    if re.match(r"CG30\d|CG31[01]", base):
        return 1, "cartão de troca de ponto de vista", "novo na F14; CG303A/307A/310A vistos no jogo; revisão do Mike pendente", "F14 IMAGENS_TEXTO"
    if re.match(r"os0\d", base):
        return 3, "cartão de personagem (nome em kanji)", "JP (F14: nomes sobre a ilustração)", "F14 IMAGENS_TEXTO"
    if base in ("bd_smenu", "bd_gbg", "bd_sbg"):
        return 3, "minijogo: " + base, "JP (F14)", "F14 IMAGENS_TEXTO"
    if base in ("et_icon", "et_icon2"):
        return 3, "rótulos dos Extras", "JP (F14: 'QUEBRA-BLOCOS' não cabe no tamanho do Disco 1)", "F14 IMAGENS_TEXTO"
    if pt == "sim":
        tipo = {"bd_": "minijogo", "sg_": "interface", "os_icon": "ícones ESCOLHA/USAR?/USOU!!", "al_new": "selo NOVO do Álbum",
                "et_bg": "cabeçalho dos Extras", "fl_info": "painel Informações", "s2_t": "carimbo", "CUT_PCUT": "cut-in"}
        t = next((v for k, v in tab_items(tipo) if n.startswith(k)), "interface")
        return 1, t, "PT na candidata (reaproveitado do Disco 1 ou novo); revisão visual do Mike suspensa desde 04/11", "imagens_qa D2"
    return 5, "?", "não classificado", ""


def tab_items(d):
    return d.items()


CAT = {1: "1 traduzida, aparentemente correta", 2: "2 traduzida com problema visual", 3: "3 ainda em japonês",
       4: "4 sem necessidade (decisão)", 5: "5 análise não concluída"}


def main():
    from collections import Counter
    for disco, f in (("1", d1), ("2", d2)):
        rows = rd(E / f"_trabalho/inventario_bruto_d{disco}.tsv")
        out = []
        for r in rows:
            c, tipo, est, ev = f(r)
            out.append({"disco": disco, "recurso": r["recurso"], "tipo": tipo, "caminho_exemplo": r["caminho_exemplo"], "copias": r["copias"],
                        "formato": r["formato"], "dimensoes": f"{r['larg']}x{r['alt']}", "en_altera": r["en_altera"], "pt_altera": r["pt_altera"],
                        "categoria": CAT[c], "situacao_registrada": est, "fonte_da_situacao": ev,
                        "png_jp": r["png_jp"], "png_pt": r["png_pt"], "png_en": r["png_en"], "revisao_nesta_etapa": "pendente"})
        with open(E / f"INVENTARIO_DISCO{disco}.tsv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
        print("Disco", disco, len(out), Counter(o["categoria"] for o in out))


if __name__ == "__main__":
    main()
