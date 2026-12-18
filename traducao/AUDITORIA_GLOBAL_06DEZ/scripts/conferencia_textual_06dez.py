#!/usr/bin/env python3
"""Conferência textual para o Mike (06/12/2026, pedido "CONTINUIDADE APÓS A IMPORTAÇÃO OFICIAL DA A6", item 1). Só leitura.

Gera AG/CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md com:
  1 as 18 falas 104 (JP × EN × PT, ramo, falas vizinhas da cena);   2 as 2 unidades da cena de depuração (função e acesso);
  3 os 13 títulos do Álbum do D2 sem PT (dados da F14);             4 as 13 mudanças de redação das Dicas (JP, PT anterior, PT proposto; o pedido dizia 14 por um erro meu de contagem);
  5 a quebra manual (D1 2523);                                       6 os 6 títulos longos de Dicas do D1 (medida);
  7 prova de que nas outras 143 páginas só mudou a quebra (mesmos caracteres, fora o "_").
e a folha SIM_titulos_longos_D1.png (SIMULAÇÃO) em AG06_dicas_sobre_icone/revisao_E4/simulacao/.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
SAI = AG / "CONFERENCIA_TEXTUAL_06DEZ"
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tradfile  # noqa: E402

PROP = AG / "P07_falas_tipo104/PROPOSTA_P07_falas_tipo104_REVISADA_06dez.tsv"
REV = AG / "AG06_dicas_sobre_icone/revisao_E4/REVISAO_DICAS_D1_D2.tsv"
ALB = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/ALBUM_71.tsv"
TIT_LONGOS = ["2536", "2542", "2578", "2593", "2670", "2728"]


def md(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    out = ["# Conferência textual — 06/12/2026 (para o Mike)", "",
           "Escrito para: Mike, para avaliar. Gerado por `../scripts/conferencia_textual_06dez.py` a partir dos arquivos oficiais e das "
           "propostas. Nada aqui foi aprovado por ele.", ""]

    # 1 — falas 104
    _, ents = tradfile.parse(ROOT / "traducao/disco2/cenas/_AKYO_0000A.txt")
    por = {e.idx: e for e in ents}
    prop = {int(r["bloco_jp"]): r for r in csv.DictReader(open(PROP, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE,
                                                          escapechar="\\")}
    out += ["## 1. As 18 falas dos blocos 104 (`_AKYO_0000A`, integradas com ST rev1)", "",
            "* **Onde aparecem:** logo depois da pergunta da Kiririn sobre o jogo anterior (blocos 217–223, tipo 100, já traduzidos). O jogo "
            "verifica o cartão de memória e segue um de três ramos.",
            "* **Ramos:**",
            "  * **A:** sem save do jogo anterior;",
            "  * **B:** save encontrado;",
            "  * **C:** jogo anterior completo.",
            "* **No jogo:** só o B foi visto em 06/12 (s18, ainda em JP).",
            "* **Locutores:** きりりん = Kiririn, くろにゃん = Kuronyan (`nomes.tsv`).", "",
            "| bloco | ramo | locutor | JP | EN (ISO EN) | PT integrado | observação da revisão |", "|---|---|---|---|---|---|---|"]
    for i in sorted(prop):
        e, r = por[i], prop[i]
        out.append(f"| {i} | {md(r['ramo'])} | {md(r['locutor_pt'])} | {md(e.jp)} | {md(e.en[0] if e.en else '')} | **{md(e.pt)}** | "
                   f"{md(r['justificativa_revisao'])} |")
    out += ["", "**Contexto imediato (falas tipo 100 em volta, já traduzidas):**", "",
            "| bloco | JP | PT |", "|---|---|---|"]
    for i in (217, 218, 221, 223, 309, 315):
        e = por[i]
        out.append(f"| {i} | {md(e.jp)} | {md(e.pt)} |")
    out += ["", "* **Pontos para o Mike decidir:**",
            "  * 263: 前作**も** → \"também jogou o anterior\";",
            "  * 302: 目指して頂戴 virou pedido (\"Não deixe de tentar completar este aqui também\");",
            "  * 295: 兄貴 → \"Aniki\" (GLOSSARIO l.39);",
            "  * 258, 266 e 304 reutilizam o PT do bloco 223 (\"Então tá, é isso aí.\").", ""]

    # 2 — depuração
    _, dep = tradfile.parse(ROOT / "traducao/disco2/cenas/_AASTARTPOINT.txt")
    out += ["## 2. As 2 unidades em JP da cena de depuração `_AASTARTPOINT` (D2)", "",
            "| bloco | tipo | JP | leitura | função |", "|---|---|---|---|---|"]
    leit = {8: ("\"L1=2 → teste de final; L1=3 → teste de Conversa a Dois; L1=4 → obter todos os ornamentos\"",
                "legenda do menu de depuração do desenvolvedor (valores da variável L1)"),
            19: ("\"VL_CEROMODE == FLG_ON; // para a avaliação da CERO\"",
                 "comentário de código: modo usado na avaliação de classificação etária (CERO)")}
    for e in dep:
        if e.type == 104 and not e.pt:
            l, f = leit.get(e.idx, ("", ""))
            out.append(f"| {e.idx} | 104 | {md(e.jp)} | {l} | {f} |")
    out += ["", "**Acesso:**",
            "* Nenhuma cena e nenhum EBOOT (D1 e D2) cita o nome da cena (busca do E2).",
            "* No D1, a cena equivalente `AASTARTPOINT` já é excluída pelo extrator (`DEBUG_SCENES`).",
            "* Classificação: **provavelmente inacessível no jogo normal**. Não há prova formal (exigiria rastrear o carregamento no "
            "depurador).",
            "* A outra unidade da cena já tem PT.",
            "* **Recomendação:** manter em JP como texto de desenvolvedor, ou incluir `_AASTARTPOINT` em `DEBUG_SCENES`. As duas opções "
            "pedem a decisão D-DEP.", ""]

    # 3 — Álbum
    alb = [r for r in csv.DictReader(open(ALB, encoding="utf-8"), delimiter="\t") if not r["pt_final"]]
    out += ["## 3. Os 13 títulos do Álbum do D2 que continuam em JP (`ALBUM_71.tsv` da F14)", "",
            "* **Motivo:** foram reservados na F14 pelo critério de conteúdo do projeto: CGs ou cenas com conteúdo sugestivo ou sexual que "
            "envolve personagens menores, destinados a **revisão humana especializada**.",
            "* **Sem proposta minha:** mantenho a reserva. Não proponho PT para eles, nem nesta etapa.",
            "* **Exceção:** o 27 tem uma proposta de 09/11, citada abaixo como histórico.",
            "* **No jogo:** cada título só aparece depois de a CG ser liberada; o save descartável não tinha CG liberada (INCONCLUSIVO na F14).",
            "", "| n | JP | EN (ISO EN) | CGs | cenas da CG | motivo da reserva (F14) | proposta histórica |",
            "|---|---|---|---|---|---|---|"]
    for r in alb:
        out.append(f"| {r['n']} | {md(r['jp'])} | {md(r['en_iso_en'])} | {md(r['cgs'])} | {md(r['cenas_da_cg(escopo)'])} | "
                   f"{md(r['fundamento'])} | {md(r['proposta_0911'] or '—')} |")
    out += [""]

    # 4/5/7 — Dicas
    rev = list(csv.DictReader(open(REV, encoding="utf-8"), delimiter="\t"))
    alt = [r for r in rev if r["mesmas_palavras"] != "sim"]
    out += ["## 4. As 13 mudanças de redação das Dicas O.R.E. (PROPOSTA, não aplicada) — correção: no relatório anterior escrevi 14 (5 + 9); são 5 reformulações + 8 ajustes. A 14ª intervenção é a quebra manual (§5), que não muda o texto", "",
            "Em todas, a proposta já está quebrada no perfil do ícone (`_` = quebra). Simulações: "
            "`../AG06_dicas_sobre_icone/revisao_E4/simulacao/SIM_texto_alterado_antes_depois_{1,2}.png`.", ""]
    for r in alt:
        out += [f"### D{r['disco']} {r['token']} — {md(r['estado'])}", "",
                f"* **JP:** {r['jp'].replace('_', '')}",
                f"* **PT anterior:** {r['pt_anterior'].replace('_', ' ')}",
                f"* **PT proposto:** {r['pt_revisado'].replace('_', ' ')}",
                f"* **Linhas propostas:** `{r['pt_revisado'].replace('_', ' / ')}`",
                f"* **Larguras:** {r['larguras_depois']} (limites 360 ×4, 580 ×3)",
                f"* **Motivo:** {r['motivo']}", ""]
    q = next(r for r in rev if r["disco"] == "1" and r["token"] == "2523")
    out += ["## 5. A quebra manual (D1 2523, texto igual)", "",
            f"* **JP:** `{q['jp'].replace('_', ' / ')}`",
            f"* **PT anterior:** `{q['pt_anterior'].replace('_', ' / ')}`",
            f"* **PT proposto:** `{q['pt_revisado'].replace('_', ' / ')}`",
            "* **Por quê:** a quebra automática deixava \"de\" no fim da linha 2 (\"artbook oficial\" de / Siscaly).",
            "* **Em troca:** a quebra manual parte \"autógrafos | dos dubladores\" dentro das aspas, como o JP parte "
            "『声優さんが…喋ってくれる / 特別ディスクプレゼント』. Não há opção sem nenhuma das duas coisas.", ""]
    iguais, dif = 0, []
    for r in rev:
        if r["mesmas_palavras"] == "sim":
            a = " ".join(r["pt_anterior"].replace("_", " ").split())
            b = " ".join(r["pt_revisado"].replace("_", " ").split())
            if a == b:
                iguais += 1
            else:
                dif.append((r["disco"], r["token"]))
    out += ["## 7. As outras páginas: só a quebra mudou", "",
            f"* **{iguais} páginas:** o texto proposto é **caractere por caractere igual** ao anterior, trocando só o `_` (quebra) por espaço "
            f"e normalizando os espaços. Diferenças: {dif or 'nenhuma'}.",
            "* **D1 2526:** não muda nada; já respeitava o perfil.",
            f"* **Total:** 157 = {iguais - 2} só com requebra automática + 1 quebra manual (D1 2523) + 1 sem alteração (D1 2526) + "
            f"{len(alt)} com redação alterada.", ""]

    # 6 — títulos longos D1
    import pgf
    _, G = pgf.ler((ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf").read_bytes(),
                   com_pixels=True)
    env = {r[0]: r for r in csv.reader(open(ROOT / "traducao/disco1/sistema/envpsp.tsv", encoding="utf-8", newline=""), delimiter="\t")}
    out += ["## 6. Os 6 títulos longos de Dicas do D1 (títulos de entradas da Lista O.R.E., não Records)", "",
            "* **Medida:** largura do título na escala calibrada (0,81), a partir de x 55. O ícone começa em x≈296, e a linha do título "
            "ocupa y≈45–58.",
            "* **Quando encosta:** só se o ícone daquela página começar acima de y≈58, o que varia de ícone para ícone.",
            "* **D1 entregue:** nada foi alterado.", "",
            "| token | JP | EN | PT atual | termina em x≈ | JP termina em x≈ |", "|---|---|---|---|---|---|"]
    for t in TIT_LONGOS:
        r = env[t]
        px = lambda s: round(55 + sum(G[ord(c)].avanco[0] for c in s if ord(c) in G) / 64 * 0.81)
        out.append(f"| {t} | {md(r[1])} | {md(r[2])} | {md(r[3])} | {px(r[3])} | {px(r[1])} |")
    out += ["", "* **2536:** o próprio JP já é longo (x≈ na tabela), e o EN está vazio.",
            "* **Folha:** `../AG06_dicas_sobre_icone/revisao_E4/simulacao/SIM_titulos_longos_D1.png` (SIMULAÇÃO, com a região do ícone "
            "tracejada).",
            "* **Recomendação:** conferir no jogo quando o D1 for reaberto. Se algum encostar, encurtar só esse título (ex.: 2536 \"Aonde "
            "Manami quer ir na viagem escolar\").", ""]
    (SAI / "CONFERENCIA_TEXTUAL.md").write_text("\n".join(out), encoding="utf-8")

    # folha dos títulos longos (SIMULAÇÃO)
    import e4_simulacao_dicas as S
    from PIL import Image
    cap_jp, cap_pt = Image.open(S.CAP_JP).convert("RGB"), Image.open(S.CAP_PT).convert("RGB")
    P = dict(escala=0.68, x0=55, y0=92.0, passo=24.0, escala_tit=0.81, y_tit=56.0, cap_pt=cap_pt)
    desc = {}
    for r in rev:
        if r["disco"] == "1":
            desc[r["token"]] = r["pt_revisado"].split("_")
    imgs = []
    for t in TIT_LONGOS:
        dtok = next((k for k in (str(int(t) + 2), str(int(t) + 3), str(int(t) + 1)) if k in desc), None)
        imgs.append(S.pagina(S.tile(cap_jp, 0, 0), cap_jp, (1, t), env[t][3], desc.get(dtok, []), P,
                             rotulo=f"D1 título {t} (+ descrição {dtok}) — SIMULAÇÃO"))
    S.grade(imgs, 2, "D1 — títulos longos de Dicas (SIMULAÇÃO; tracejado = região do ícone; fundo da captura D2)").save(
        S.SAI / "SIM_titulos_longos_D1.png")
    print("ok", SAI / "CONFERENCIA_TEXTUAL.md")


if __name__ == "__main__":
    main()
