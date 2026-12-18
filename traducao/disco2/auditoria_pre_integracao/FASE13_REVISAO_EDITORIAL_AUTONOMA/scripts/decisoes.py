#!/usr/bin/env python3
"""Fase 13: DECISOES_56_RESOLVIDAS.tsv — as 56 linhas de DECISOES_CONSOLIDADAS_10NOV/TABELA_DECISOES.tsv resolvidas.
Texto escolhido COMPLETO tirado da candidata (cenas/consolidado/envpsp da CANDIDATA_EDITORIAL) ou, quando mantido, da TABELA."""
import csv
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F13 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 8)
TAB = list(csv.DictReader(open(AP / "DECISOES_CONSOLIDADAS_10NOV/TABELA_DECISOES.tsv", encoding="utf-8"), delimiter="\t"))
ALT = list(csv.DictReader(open(F13 / "ALTERACOES_EDITORIAIS.tsv", encoding="utf-8"), delimiter="\t"))

MANTER_INT = "MANTER o integrado"
R = {}
for i in [f"E{n:02d}" for n in range(1, 19)]:
    R[i] = (MANTER_INT, "NÃO", "não (texto já na ISO validada)", "alta",
            "critério adotado (Fase 13): manter as 17 versões integradas recomendadas; recomendação documentada e base objetiva "
            "em DECISOES_EDITORIAIS_09NOV §1 (conteúdo reservado: análise só por critérios objetivos)", "não")
R["E04"] = ("ADOTAR a proposta (#6)", "SIM (cena)", "SIM: fala nova, nunca exibida", "alta",
            "ordem do JP (俺の目に antes de 布を) e sem a leitura ambígua 'estava por perto nos meus olhos'", "não")
R["E09"] = R["E09"][:2] + ("não; continua nunca vista no jogo (depende de Record): pendência P07",) + R["E09"][3:]
R["E17"] = R["E17"][:2] + ("não; continua nunca vista no jogo (depende de variável): pendência P07",) + R["E17"][3:]
R["E19"] = ("MANTER a V4 completa (já na raiz F11 pelo patch das 7)", "NÃO (na candidata); SIM no oficial pelo patch das 7",
            "inspeção visual PENDENTE (variável 15)", "alta",
            "diz o que o JP diz (カウントを進ませるには至っていない) e mantém o contraste com a @13 (最後の１)", "não")
R["L1"] = ("MANTER 'Viva os lolicons!' (#39 e #43)", "NÃO", "não", "alta",
           "uso de pessoa no masculino em todo o projeto (Disco 1: 9 falas; Disco 2: _DSAO_0020A@136 e 4 do consolidado); já testado",
           "não")
R["L2"] = ("HARMONIZAR o resumo: 'despertei como um lolicon' e 'Viva os lolicons!!'", "SIM (envpsp 2619)",
           "conferir o resumo na tela no próximo teste (texto de sistema; quebra '_' redistribuída, maior trecho = 547 u, igual ao original)",
           "alta", "俺がロリコンに目覚める = virar lolicon (pessoa); 'a lolicon' (feminino) sem base; mesma forma de _KIFK_0006T@60", "não")
R["L3"] = ("PREENCHER o título 6109 = 'Viva os lolicons!'", "SIM (envpsp 6109)", "conferir no fluxograma/lista", "alta",
           "título de _LTAM_0003A (= #43); estava vazio e aparecia em japonês", "não")
SEN = ("solução mista REFINADA: 'senpai'/'kouhai' como par de papéis na rota Sena (registro da personagem, narração e títulos do "
       "Disco 2: 13 usos de 'kouhai', nenhum de 'caloura'; títulos _GSEN_0001T/_0004A/_0020T 'A × B'); apelido sempre "
       "'Veterano do Assédio'")
R["S00"] = (SEN, "SIM (4 cenas + 1 consolidado: só o apelido e 'as kouhais')", "SIM nas 5 falas alteradas", "média-alta",
            "MOTIVO NOVO em relação a 09/11: o Disco 2 usa sistematicamente o par senpai/kouhai (13 'kouhai' — narração do Kyousuke e "
            "títulos da série 'A × B' da rota Sena); trocar só parte por 'veterano' quebraria o par e a série de títulos. "
            "A #25 é preservada (fala da Sena, papel 'senpai' adequado). Registrar no GLOSSARIO a exceção do Disco 2",
            "SIM: difere da opção C de 09/11 (que trocava a narração e o título) e da provisória A; motivo novo documentado")
for sid, keep in (("S01", True), ("S02", True), ("S03", True), ("S04", True), ("S05", True), ("S09", True)):
    R[sid] = ("MANTER 'senpai'/'kouhai'", "NÃO", "não", "média-alta",
              "par de papéis senpai/kouhai da rota Sena (ver S00)" + ("; #25 preservada (validada nas Fases 10 e 12)" if sid == "S01" else ""),
              "SIM (C trocava S02/S03/S05; A trocava todas)" if sid in ("S01", "S02", "S03", "S05", "S04", "S09") else "não")
for sid in ("S06", "S07", "S08", "S10"):
    R[sid] = ("PADRONIZAR o apelido 'Veterano do Assédio'", "SIM", "SIM", "alta",
              "apelido fixo (GLOSSARIO l.276; nome do Record no envpsp 2745/2748)", "não")
R["S11"] = ("'as kouhais' → 'os kouhais' (masculino genérico)", "SIM (mesma fala de S06)", "SIM (junto com S06)", "média-alta",
            "後輩たち não tem gênero no JP (regra do CLAUDE.md: não atribuir gênero sem base); o apelido se espalhou pelo clube "
            "(majoritariamente masculino), não só entre garotas", "não")
R["M1"] = ("'eu amo a minha mana①'", "SIM (cena)", "SIM", "alta",
           "お姉ちゃん = irmã mais velha; a Saori chama a Kaori de 'mana' nas mesmas cenas", "não")
R["M2"] = ("vocativo お兄ちゃん da Sena unificado em 'mano'; 'irmãozinho' corrigido; usos referenciais → 'meu irmão'",
           "SIM (8 falas em cena + 2 no consolidado)", "SIM, por amostragem nas cenas alteradas", "média",
           "o irmão (Akagi) é o MAIS VELHO: 'irmãozinho' (_GSEN_0012A@114) é erro de sentido; a mesma Sena alternava 'maninho' "
           "(_GSEN_0016A/0017T) e 'mano' (_GSEN_0025A) para a mesma palavra; 'mano' é o registro já reconhecido da Sena "
           "(RELATORIO_GERAL §4), a forma da GLOSSARIO §1b para tratamento informal de irmão e não traz a leitura 'mais novo' "
           "(coerente com M1). Referencial: padrão 'meu irmão' (61 usos). Exceção: a #31 restaurada ('pro maninho') fica, "
           "para não perder a validação no jogo (nota)", "sem recomendação documentada antes")
R["N1"] = ("FEMININO: 'a vendedora' / 'da vendedora' / 'ela' (@55, @69, @74); @73 'Opa, me desculpem.'", "SIM (1 cena + 3 consolidado)",
           "SIM (@55 em cena; o resto na amostragem do lote)", "média-alta",
           "2 métodos independentes de F0 (autocorrelação 284–372 Hz, cepstro 291–364 Hz) em falas CALMAS (いらっしゃい, "
           "仲がいいねぇ) — acima da Kirino (248–331 Hz), muito acima de fala calma masculina; EN (tradução humana independente) "
           "'she'. Limites: formantes inconclusivos nesta amostra; referências masculinas disponíveis são gritos curtos. O texto JP "
           "é neutro (fala de pessoa mais velha). O nome do locutor fica 'Atendente' (neutro)", "não (era 'A, se a voz soar feminina')")
KMAP = {"K01": "ACEITAR (a correção já está no texto)", "K02": "ACEITAR (já no texto)", "K03": "ACEITAR (já no texto; necessária: '=' não "
        "existe na fonte; '＝' visto no jogo na Fase 12)", "K04": "ACEITAR (já no texto)", "K05": "MANTER o texto atual",
        "K06": "ACEITAR (já no texto)", "K07": "ACEITAR (já no texto)", "K08": "ACEITAR (já no texto)", "K09": "ACEITAR (já no texto)",
        "K10": "ACEITAR com ajuste: pergunta, sem o '......' inicial, mantendo 'Então'", "K11": "MANTER o texto atual (as duas são fiéis)",
        "K12": "ACEITAR: tirar o 'Pai,' repetido", "K13": "ACEITAR: 'brincadeira'", "K14": "ACEITAR", "K15": "ACEITAR"}
for k, d in KMAP.items():
    muda = k in ("K10", "K12", "K13", "K14", "K15")
    R[k] = (d, "SIM" if muda else "NÃO", "SIM" if k in ("K13", "K14", "K15") else ("na amostragem do lote" if muda else "não"),
            "alta", "parecer de 07/11 (DECISOES_PENDENTES_07NOV) conferido contra o JP" +
            {"K10": ": でござるか = constatação; o Kyousuke responde 'É, deve ser isso mesmo'",
             "K12": ": @97 親父さあ já é 'Pai, sabe......'", "K11": ": もっと…好きになりたいと思った; escolher a outra seria só gosto",
             "K13": ": なんてね = 'brincadeira'", "K14": ": も recai sobre そういうところ",
             "K15": ": 嫌われたくない = não perder o afeto"}.get(k, ""), "não")
R["G1"] = ("ADIAR (operação separada, depois da importação)", "NÃO nesta rodada", "SIM quando for feita", "alta",
           "critério adotado: normalização global separada para não ampliar esta rodada", "não")
R["G2"] = R["G1"]
R["G3"] = ("MANTER 'DEFENDER'", "NÃO", "não", "alta", "critério adotado; série LUTAR / DEFENDER / GOLPE ESPECIAL", "não")
R["G4"] = ("NÃO DECIDIDO pelo Claude: conteúdo reservado", "—", "—", "—",
           "a escolha da redação dos pares exige revisão humana especializada (limite de conteúdo); registrado em PENDENCIAS_NAO_VERIFICADAS",
           "não")


def texto_final(t):
    """texto escolhido completo: o da candidata, se a chave foi alterada; senão o atual da TABELA"""
    ch = t["chave"]
    if t["id"] in ("S00", "M2", "N1", "G1", "G2", "G4"):
        orig = {"S00": ("S06", "S07", "S08", "S10", "S06+S11"), "M2": ("M2",), "N1": ("N1", "REV-L07")}.get(t["id"], ())
        sel = [a for a in ALT if a["origem_decisao"] in orig and (t["id"] != "N1" or a["cena"] == "_FAYA_0028A")]
        if not sel:
            return "(sem mudança de texto nesta rodada)" if t["id"] in ("G1", "G2") else "(nenhuma escolha: ver PENDENCIAS_NAO_VERIFICADAS)"
        vist, partes = set(), []
        for a in sel:
            k = (a["cena"], a["idx_jp"])
            if k in vist:
                partes = [x for x in partes if not x.startswith(f"{a['cena']}@{a['idx_jp']}:")]
            vist.add(k)
            partes.append(f"{a['cena']}@{a['idx_jp']}: {a['texto_escolhido_completo']}")
        return " ‖ ".join(partes)
    alts = [a for a in ALT if f"{a['cena']}@{a['idx_jp']}" == ch or (a["cena"] == "envpsp" and ch == f"envpsp {a['idx_jp']}")]
    return alts[-1]["texto_escolhido_completo"] if alts else t["redacao_atual_completa"]


def main():
    cab = ["id", "grupo", "assunto", "chave", "decisao", "texto_escolhido_completo", "muda_arquivo", "novo_teste", "confianca",
           "justificativa_e_evidencias", "difere_da_recomendacao_documentada", "fonte_original"]
    out = []
    for t in TAB:
        d = R[t["id"]]
        out.append([t["id"], t["grupo"], t["assunto"], t["chave"], d[0], texto_final(t), d[1], d[2], d[3], d[4], d[5], t["fonte"]])
    assert len(out) == 56
    with open(F13 / "DECISOES_56_RESOLVIDAS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cab)
        w.writerows(out)
    import collections
    print(collections.Counter(r[6].split(" ")[0] for r in out))


if __name__ == "__main__":
    main()
