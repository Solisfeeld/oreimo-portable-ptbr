#!/usr/bin/env python3
"""Consolidação das decisões editoriais pendentes do Disco 2 (10/11/2026). SOMENTE LEITURA fora desta pasta.

Junta, sem reavaliar, o que já foi analisado em DECISOES_EDITORIAIS_09NOV (E01–E27, PLANO §1 com as decisões provisórias
de 09/11), DECISOES_PENDENTES_07NOV (14 + 4 do conjunto 438), AUDITORIA_LINGUISTICA_09NOV (D01–D12) e
RECUPERACAO_INTEGRIDADE_09NOV (DIVERGENCIAS_43). Textos tirados POR CHAVE de fontes completas (cópia restaurada, cenas,
colunas *_texto_completo, envpsp); nenhum texto de coluna resumida. Bloqueia texto com cara de resumo ("..." inicial sem
…… no JP).

Saídas: TABELA_DECISOES.tsv, CLASSIFICACAO_2567.tsv, PENDENCIAS_TECNICAS.tsv, _resumo.json
"""
import collections
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
OUT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 8)


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t"))


COP = {(r[0], r[1]): r for r in csv.reader(open(AP / "RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv",
                                                  encoding="utf-8"), delimiter="\t")}
DIV = {r["n"]: r for r in tsv(AP / "RECUPERACAO_INTEGRIDADE_09NOV/DIVERGENCIAS_43.tsv")}
APROV = {r["id"]: r for r in tsv(AP / "DECISOES_EDITORIAIS_09NOV/DECISOES_PARA_APROVACAO.tsv")}
D0711 = tsv(AP / "DECISOES_PENDENTES_07NOV.tsv")
COB = {(r["cena"], r["idx"]): r for r in tsv(AP / "FASE11_ENSAIO_IMPORTACAO/COBERTURA_EDITORIAL.tsv")}
INV = {(r["cena"], r["idx"]): r for r in tsv(AP / "AUDITORIA_LINGUISTICA_09NOV/1_INVENTARIO_303_E_6.tsv")}
ENV = {r[0]: r for r in csv.reader(open(ROOT / "traducao/disco2/sistema/envpsp.tsv", encoding="utf-8"), delimiter="\t")}
_cenas = {}


def unidade(cena, idx):
    if cena not in _cenas:
        _cenas[cena] = {u.idx: u for u in tradfile.parse(ROOT / f"traducao/disco2/cenas/{cena}.txt")[1]}
    return _cenas[cena][int(idx)]


def texto_atual(cena, idx):
    """(texto completo, onde). Cena oficial se tiver PT e não for uma das 7 truncadas; senão a cópia restaurada."""
    u = unidade(cena, idx)
    k = (cena, str(idx))
    if k in COP and COP[k][5] and (not u.pt or u.pt != COP[k][5]):
        return COP[k][5], ("consolidado (cópia restaurada; a cena oficial ainda tem o trecho truncado)" if u.pt
                           else "consolidado (a importar)")
    return u.pt, "cena oficial"


# reticências iniciais legítimas, conferidas (PLANO_INTEGRACAO_SEGURA §6): texto completo, não resumo
EXCECOES_RETICENCIA = {"Então o coração da Kuroneko-shi", "Eu queria ver a Kuroneko"}


def resumo_suspeito(jp, pt):
    if not pt or not pt.lstrip("「").startswith("...") or jp.lstrip("「").startswith("……"):
        return False
    return not any(e in pt for e in EXCECOES_RETICENCIA)


def reservado(cena, idx):
    k = (cena, str(idx))
    if k in COB:
        c = COB[k]
        if c["reservada_revisao_humana"].upper().startswith("SIM") or "RESERVADA" in c["categoria"]:
            return "SIM (reservada para revisão humana especializada)"
        return f"não reservada ({c['categoria'].lower()})"
    if k in INV:
        return "SIM (das 303/6 de conteúdo reservado)"
    return "sem reserva registrada (fora das 2.610)"


LINHAS = []
CAB = ["id", "grupo", "assunto", "chave", "onde_esta", "jp", "redacao_atual_completa", "alternativa", "recomendacao_documentada",
       "fonte", "decisao_provisoria_registrada_09nov", "consequencia_se_alterar", "novo_teste", "conteudo_reservado",
       "decisao_depende_de", "DECISAO_MIKE"]


def add(**k):
    for campo in ("redacao_atual_completa",):
        if resumo_suspeito(k.get("jp", "") or "", k.get(campo, "") or ""):
            raise SystemExit(f"texto com cara de resumo em {k['id']}: não uso")
    LINHAS.append([k.get(c, "") for c in CAB[:-1]] + [""])


# ---------------------------------------------------------------- A. as 18 divergências
MAPA_E = {"2": "E01", "4": "E02", "5": "E03", "6": "E04", "7": "E05", "9": "E06", "10": "E07", "12": "E08", "13": "E09",
          "18": "E10", "20": "E11", "22": "E12", "24": "E13", "27": "E14", "28": "E15", "38": "E16", "39": "E17",
          "43": "E18"}
for n, eid in MAPA_E.items():
    d = DIV[n]
    assert d["categoria"] == "DIVERGENTE", n
    atual, onde = texto_atual(d["cena"], d["idx"])
    assert atual == COP[(d["cena"], d["idx"])][5], f"#{n}: cena ≠ cópia restaurada"
    prop = d["3_proposta_texto_completo"]
    assert not resumo_suspeito(d["jp"], prop), n
    a = APROV[eid]
    teste = d["teste_visual_fase7"]
    muda = n == "6"
    add(id=eid, grupo="A. Divergência proposta × integrado (18)", assunto=f"#{n} ({d['locutor']})",
        chave=f"{d['cena']}@{d['idx']}", onde_esta=onde, jp=d["jp"], redacao_atual_completa=atual,
        alternativa=f"proposta ({d['3_proposta_decisao']}): {prop}",
        recomendacao_documentada=("ADOTAR A PROPOSTA" if muda else "MANTER O INTEGRADO") + f": {a['base']}",
        fonte="DECISOES_EDITORIAIS_09NOV §Tarefa 1; DECISOES_PARA_APROVACAO " + eid,
        decisao_provisoria_registrada_09nov=("adotar a proposta (#6)" if muda else "manter o integrado"),
        consequencia_se_alterar=("muda a cena (troca condicionada); reconstrução" if muda else
                                 "manter: nada muda (texto já na ISO V4). Adotar a proposta: muda a cena, reconstrução"),
        novo_teste=("SIM (texto muda)" if muda else
                    f"não, se mantido; teste da Fase 7: {teste}" + ("; nunca visto no jogo (depende de Record/variável)"
                                                                     if "NAO_TESTADO" in teste or n in ("13", "39") else "")),
        conteudo_reservado=reservado(d["cena"], d["idx"]),
        decisao_depende_de="L1 (lolicon)" if n in ("39", "43") else "")

# ---------------------------------------------------------------- B. #35
d = DIV["35"]
atual, _ = texto_atual(d["cena"], d["idx"])
ant = d["1_texto_anterior (TRABALHO_07NOV)"]
assert not resumo_suspeito(d["jp"], ant) and not resumo_suspeito(d["jp"], atual)
add(id="E19", grupo="B. Entrada #35", assunto="#35 (narração): versão do texto", chave=f"{d['cena']}@{d['idx']}",
    onde_esta="consolidado (cópia restaurada = V4 completa); a cena oficial ainda tem o trecho truncado até o patch das 7",
    jp=d["jp"], redacao_atual_completa=atual, alternativa=f"anterior (TRABALHO_07NOV): {ant}",
    recomendacao_documentada="V4: diz o que o JP diz (カウントを進ませるには至っていない) e mantém o contraste com a fala irmã @13 "
                             "(最後の１カウント); 'nem mais um número' acrescenta ênfase que o JP não tem",
    fonte="DECISOES_EDITORIAIS_09NOV §Tarefa 2; E19", decisao_provisoria_registrada_09nov="V4 completa",
    consequencia_se_alterar="V4: nenhuma além do patch das 7 (R7). Anterior: troca condicionada na cena",
    novo_teste="inspeção visual PENDENTE nos dois casos (ramo da variável 15, não alcançado nas Fases 10 e 12)",
    conteudo_reservado=reservado(d["cena"], d["idx"]))

# ---------------------------------------------------------------- C. lolicon
e = ENV["2619"]
add(id="L1", grupo="C. Padronização 'lolicon'", assunto="regra: forma de ロリコン (fala #39, título #43, envpsp)",
    chave="E17 (#39 _KIFK_0007A@120), E18 (#43 _LTAM_0003A@1), envpsp 2619 e 6109", onde_esta="cenas + envpsp",
    jp="ロリコンばんざい！！！ / ロリコン万歳！", redacao_atual_completa="#39 「｛150：Viva os lolicons!!!｝」; #43 「Viva os lolicons!」",
    alternativa="B: 'Viva o lolicon!!!' / 'Viva o lolicon!' · C: 'Lolicon, banzai!!!' / 'Lolicon, banzai!'",
    recomendacao_documentada="A ('os lolicons'): coerente com o uso de pessoa no masculino nos dois discos (Disco 1: 9 falas; "
                             "Disco 2: _DSAO_0020A@136 e as 4 do consolidado) e já testado; o título fica com minúscula",
    fonte="DECISOES_EDITORIAIS_09NOV §3a; E20; D01", decisao_provisoria_registrada_09nov="manter 'Viva os lolicons!'",
    consequencia_se_alterar="A: nada nas cenas. B ou C: muda #39 e #43 (reconstrução); em todos: registrar no GLOSSARIO",
    novo_teste="A: não (só #39 nunca vista no jogo, por depender de variável). B/C: sim",
    conteudo_reservado="SIM (#39/#43 das 303)")
add(id="L2", grupo="C. Padronização 'lolicon'", assunto="envpsp 2619 (resumo da rota; já aparece no jogo)", chave="envpsp 2619",
    onde_esta="traducao/disco2/sistema/envpsp.tsv", jp=e[1], redacao_atual_completa=e[3],
    alternativa="tirar o feminino sem base: 'despertei para a lolicon' → forma de pessoa (exemplo registrado: 'virei um lolicon'); "
                "'Viva a lolicon!!' → o mesmo texto da fala/título decidido em L1",
    recomendacao_documentada="em qualquer opção de L1, o feminino 'a lolicon' sai (não tem base no JP nem no resto do projeto)",
    fonte="DECISOES_EDITORIAIS_09NOV §3a", decisao_provisoria_registrada_09nov="adiado ('as outras ocorrências ficam como estão até a padronização')",
    consequencia_se_alterar="muda o envpsp (texto de sistema); a redação final do resumo é sua",
    novo_teste="conferir na tela do resumo (envpsp) depois do build", conteudo_reservado="resumo da rota Kanako",
    decisao_depende_de="L1")
e = ENV["6109"]
add(id="L3", grupo="C. Padronização 'lolicon'", assunto="envpsp 6109 (título de _LTAM_0003A), hoje VAZIO", chave="envpsp 6109",
    onde_esta="traducao/disco2/sistema/envpsp.tsv", jp=e[1], redacao_atual_completa="(vazio: aparece em japonês)",
    alternativa="o mesmo texto do título #43 decidido em L1", recomendacao_documentada="6109 = título da cena (L1)",
    fonte="DECISOES_EDITORIAIS_09NOV §3a; AUDITORIA 2c", decisao_provisoria_registrada_09nov="adiado",
    consequencia_se_alterar="sincronizar_envpsp.py --disco 2 copia o título da cena", novo_teste="conferir no fluxograma/lista",
    conteudo_reservado="título", decisao_depende_de="L1")

# ---------------------------------------------------------------- D. senpai × veterano
SEN = [("_GSEN_0003A", 69, "um senpai especialista", "um veterano especialista",
        "COLISÃO: é a #25, restaurada e VISTA COMPLETA NO JOGO na Fase 10 (2 caixas) e conferida de novo na Fase 12; mudar a "
        "palavra invalida essa inspeção"),
       ("_GSEN_0002A", 54, "o senpai do clube", "o veterano do clube", ""),
       ("_GSEN_0023A", 55, "relação de senpai e kouhai", "relação de veterano e caloura",
        "GLOSSARIO l.77 (a Sena é a caloura)"),
       ("_GSEN_0018A", 110, "os senpais", "os veteranos", ""),
       ("_GSEN_0020T", 1, "o senpai lerdo", "o veterano lerdo", "título de cena: sincroniza no envpsp"),
       ("_DSAO_0030A", 153, "\"senpai do assédio\"", "\"Veterano do Assédio\"",
        "apelido (GLOSSARIO l.276); a mesma fala diz 'as kouhais' para 後輩たち, sem gênero no JP: conferir junto (S11)"),
       ("_GSEN_0029E", 38, "o senpai do assédio", "o Veterano do Assédio", "apelido"),
       ("_GSEN_0000A", 82, "seu senpai assediador", "seu Veterano do Assédio", "apelido; consolidado: acertar ANTES de aprovar a linha"),
       ("_GSEN_0009T", 181, "dos senpais", "dos veteranos", "consolidado: acertar ANTES de aprovar a linha")]
add(id="S00", grupo="D. 先輩: 'senpai' × 'veterano'", assunto="regra de 先輩 como substantivo (as 9 unidades S01–S09)",
    chave="9 unidades", onde_esta="7 nas cenas (1 título), 2 no consolidado", jp="先輩 (substantivo) / セクハラ先輩",
    redacao_atual_completa="'senpai' também como substantivo nas 9; o apelido tem 4 formas no Disco 2 ('Veterano do Assédio', "
                           "'veterano do assédio', 'senpai do assédio', 'senpai assediador')",
    alternativa="A: GLOSSARIO l.77 estrito (substantivo = 'veterano' nas 9, inclusive a #25) · B: 'senpai' também como "
                "substantivo no Disco 2 inteiro (o Record vira 'Senpai do Assédio') · C: misto: 'senpai' substantivo só na fala "
                "da Sena e da Kuroneko (a #25 fica), 'veterano' na narração; apelido sempre 'Veterano do Assédio'",
    recomendacao_documentada="C (DECISOES_EDITORIAIS §3b): muda o mínimo e não mexe na #25",
    fonte="DECISOES_EDITORIAIS_09NOV §3b; E21; D05; PLANO §1.6",
    decisao_provisoria_registrada_09nov="seguir o GLOSSARIO (= opção A): as 9 viram 'veterano', inclusive a #25",
    consequencia_se_alterar="A: 7 cenas mudam (incl. a #25 e um título) + 2 linhas do consolidado. C: mudam 5 cenas "
                            "(_GSEN_0002A@54, _GSEN_0023A@55, título _GSEN_0020T@1, apelidos _DSAO_0030A@153 e _GSEN_0029E@38) "
                            "+ 1 do consolidado (apelido _GSEN_0000A@82); ficam a #25, _GSEN_0018A@110 e _GSEN_0009T@181 (fala "
                            "da Sena). Nas duas: registrar no GLOSSARIO",
    novo_teste="SIM para cada fala de cena que mudar; a #25 deixa de ser a validada nas Fases 10/12",
    conteudo_reservado="várias (ver S01–S09)",
    decisao_depende_de="confirmar a provisória (A) ou trocar por C: as duas recomendações divergem")
for i, (c, x, de, para, obs) in enumerate(SEN, 1):
    u = unidade(c, x)
    atual, onde = texto_atual(c, x)
    assert de in atual, (c, x, de)
    add(id=f"S{i:02d}", grupo="D. 先輩: 'senpai' × 'veterano'", assunto=f"{u.speaker_jp or 'narração'}: 先輩 substantivo",
        chave=f"{c}@{x}", onde_esta=onde, jp=u.jp, redacao_atual_completa=atual,
        alternativa=f"a mesma frase com '{de}' → '{para}' (troca pontual; nada mais muda)",
        recomendacao_documentada=("A e C concordam: trocar (apelido sempre 'Veterano do Assédio')" if "Assédio" in para else
                                  "A e C divergem aqui: A troca; C mantém 'senpai' (fala da Sena)" if u.speaker_jp in ("瀬菜", "黒猫")
                                  else "A e C concordam: trocar ('veterano' na narração/título)"),
        fonte="PLANO_INTEGRACAO_SEGURA §1 (tabela 'Consequência da decisão 6')",
        decisao_provisoria_registrada_09nov="trocar (decisão 6: seguir o GLOSSARIO)",
        consequencia_se_alterar=("cena: troca condicionada + reconstrução" if onde.startswith("cena") or "truncado" in onde
                                 else "consolidado: troca condicionada ANTES de gerar o arquivo de importação"),
        novo_teste=("SIM" if onde.startswith("cena") or "truncado" in onde else "na amostragem do lote importado"),
        conteudo_reservado=reservado(c, x), decisao_depende_de="S00" + (f"; {obs}" if obs else ""))
u = unidade("_GSEN_0018A", 21)
add(id="S10", grupo="D. 先輩: 'senpai' × 'veterano'", assunto="grafia do apelido (maiúsculas)", chave="_GSEN_0018A@21",
    onde_esta="cena oficial", jp=u.jp, redacao_atual_completa=u.pt,
    alternativa="'Veterano do Assédio' com maiúsculas, como no nome do Record (envpsp 2745/2748) e em _BKIR_0020T@48",
    recomendacao_documentada="unificar o apelido em 'Veterano do Assédio' (registrado como pergunta de grafia no PLANO)",
    fonte="PLANO_INTEGRACAO_SEGURA §1 (observação de grafia)", decisao_provisoria_registrada_09nov="não decidido",
    consequencia_se_alterar="cena: troca condicionada + reconstrução", novo_teste="SIM", conteudo_reservado=reservado("_GSEN_0018A", 21),
    decisao_depende_de="S00")
u = unidade("_DSAO_0030A", 153)
add(id="S11", grupo="D. 先輩: 'senpai' × 'veterano'", assunto="gênero de 後輩たち ('as kouhais') na mesma fala de S06",
    chave="_DSAO_0030A@153", onde_esta="cena oficial", jp=u.jp, redacao_atual_completa=u.pt,
    alternativa="masculino genérico ou forma sem gênero; se a regra 先輩/後輩 for 'veterano/calouro', 後輩たち = 'os calouros'",
    recomendacao_documentada="conferir junto com S06: o JP não dá gênero (regra do CLAUDE.md: não atribuir gênero sem base)",
    fonte="PLANO_INTEGRACAO_SEGURA §1", decisao_provisoria_registrada_09nov="não decidido",
    consequencia_se_alterar="mesma troca condicionada de S06", novo_teste="SIM (junto com S06)",
    conteudo_reservado=reservado("_DSAO_0030A", 153), decisao_depende_de="S00, S06")

# ---------------------------------------------------------------- E. mana; F. vocativo da Sena
u = unidade("_DSAO_0019A", 124)
add(id="M1", grupo="E. 'mana' × 'maninha'", assunto="お姉ちゃん dito pela Kaori (irmã MAIS VELHA)", chave="_DSAO_0019A@124",
    onde_esta="cena oficial (uma das 438 antigas; também na lista de 07/11)", jp=u.jp, redacao_atual_completa=u.pt,
    alternativa="A: Diga com mais sinceridade, tipo \"eu amo a minha mana①\". · B: Diga com mais sinceridade, tipo \"eu amo a "
                "minha irmãzona①\". (proposta de 07/11) · C: 'a Onee-chan' · D: manter",
    recomendacao_documentada="A ('mana'): a Saori já chama a Kaori de 'mana' em 5 falas das mesmas cenas; 'maninha' sugere irmã mais nova",
    fonte="DECISOES_EDITORIAIS_09NOV §3c; E22; D04; DECISOES_PENDENTES_07NOV (438)",
    decisao_provisoria_registrada_09nov="'mana'", consequencia_se_alterar="cena: troca condicionada + reconstrução",
    novo_teste="SIM", conteudo_reservado=reservado("_DSAO_0019A", 124))
add(id="M2", grupo="F. Vocativo da Sena para o irmão", assunto="お兄ちゃん na fala da Sena (vocativo)",
    chave="18 unidades: 'maninho' 8 (_GSEN_0016A@15/29/47/74/119/136, _GSEN_0017T@17, consolidado _GSEN_0016A@122); "
          "'mano' 8 (_GSEN_0025A@211/214/221/222/224/238/260/282); 'irmãozinho' 1 (_GSEN_0012A@114); 'Onii-chan' 1 "
          "(consolidado _GSEN_0002A@44)",
    onde_esta="16 nas cenas, 2 no consolidado", jp="お兄ちゃん",
    redacao_atual_completa="formas misturadas (contagem de 10/11 nas falas da Sena que têm お兄ちゃん; o uso referencial 'meu "
                           "irmão' tem 61 ocorrências e não está em questão)",
    alternativa="unificar em 'mano' · em 'maninho' · em 'Onii-chan' (GLOSSARIO l.176) · deixar como está",
    recomendacao_documentada="SEM recomendação registrada: decidir junto com M1 (se 'maninha' sai por sugerir mais nova, "
                             "'maninho' tem o mesmo problema)",
    fonte="DECISOES_EDITORIAIS_09NOV §3c; E23", decisao_provisoria_registrada_09nov="não decidido",
    consequencia_se_alterar="até 16 cenas (reconstrução) e 2 linhas do consolidado; registrar no GLOSSARIO",
    novo_teste="SIM, por amostragem nas cenas alteradas", conteudo_reservado="várias falas da Sena (rota com conteúdo reservado)")

# ---------------------------------------------------------------- G. 店員
txt = {x: texto_atual("_FAYA_0028A", x)[0] for x in (55, 69, 74)}
add(id="N1", grupo="G. Gênero de 店員 (_FAYA_0028A)", assunto="'o vendedor' × 'a vendedora' (as 3 juntas)",
    chave="_FAYA_0028A@55 (cena), _FAYA_0028A@69 e _FAYA_0028A@74 (consolidado; 2 das 14 de 07/11)", onde_esta="1 cena + 2 consolidado",
    jp=" / ".join(unidade("_FAYA_0028A", x).jp for x in (55, 69, 74)),
    redacao_atual_completa=" / ".join(f"@{x}: {t}" for x, t in txt.items()),
    alternativa="A: 'a vendedora' / 'da vendedora' / 'ela se recolheu' nas 3 · B: manter o masculino genérico · C: neutro "
                "('alguém da loja')",
    recomendacao_documentada="A, se a voz soar feminina: F0 288–410 Hz (Ayase 410–457, Kyousuke 203), EN 'she'; medição "
                             "automática ainda não confirmada de ouvido",
    fonte="DECISOES_EDITORIAIS_09NOV §3d; E24; D03; DECISOES_PENDENTES_07NOV @69/@74",
    decisao_provisoria_registrada_09nov="pendente até a conferência auditiva",
    consequencia_se_alterar="A: cena @55 (troca condicionada + reconstrução) e @69/@74 no consolidado antes da importação",
    novo_teste="SIM para @55", conteudo_reservado=reservado("_FAYA_0028A", 69),
    decisao_depende_de="OUVIR build/audio_conferencia/FAYA_0028A_0{54,56,61,73}_tenin.wav (só o Mike)")

# ---------------------------------------------------------------- H. as 14 de 07/11 (+ 3 notas do conjunto 438)
n = 0
for r in D0711:
    k = (r["cena"], r["idx"])
    if k in {("_FAYA_0028A", "69"), ("_FAYA_0028A", "74"), ("_DSAO_0019A", "124")}:
        continue  # em N1 e M1
    n += 1
    atual, onde = texto_atual(*k)
    assert atual == r["pt_atual_auditado"], k
    outra = r["pt_outra_versao"] or r["correcao_registrada"]
    ja = bool(r["pt_outra_versao"]) and r["correcao_registrada"] == r["pt_atual_auditado"]
    conj438 = r["conjunto"] == "438"
    add(id=f"K{n:02d}", grupo="H. Correções de 07/11 aguardando decisão" + (" (notas do conjunto 438, PT já na cena)" if conj438 else ""),
        assunto=r["classificacao"], chave=f"{k[0]}@{k[1]}", onde_esta=onde, jp=r["jp"], redacao_atual_completa=atual,
        alternativa=(f"texto original, antes da correção: {outra}" if ja else f"proposta registrada: {outra}"),
        recomendacao_documentada=f"{r['recomendacao']} — {r['parecer_07nov']}",
        fonte=f"DECISOES_PENDENTES_07NOV; {r['fontes_revisao']}",
        decisao_provisoria_registrada_09nov="—",
        consequencia_se_alterar=(("aceitar: nada muda (a correção já está no texto); rejeitar: troca condicionada no consolidado "
                                  "antes da importação") if ja else
                                 ("aceitar a proposta: troca condicionada na cena + reconstrução" if conj438 else
                                  "aceitar a proposta: troca condicionada no consolidado antes da importação; manter: nada")),
        novo_teste=("SIM se a cena mudar" if conj438 else "na amostragem do lote importado"),
        conteudo_reservado=reservado(*k),
        decisao_depende_de=("TÉCNICA: o '=' não existe na fonte do jogo; o '＝' foi visto desenhado no jogo na Fase 12"
                            if k == ("_GSEN_0009T", "184") else ""))

# ---------------------------------------------------------------- I. padronizações globais e nomes
add(id="G1", grupo="I. Padronizações globais", assunto="reticências 「……」 no meio e no fim da fala", chave="Disco 2 inteiro",
    onde_esta="cenas + consolidado", jp="……",
    redacao_atual_completa="cenas integradas: '......' ~91% (meio 1.863 × 184 '...'; fim 1.866 × 185); consolidado: maioria '...' "
                           "(meio 319 × 73; fim 365 × 73); Disco 1: '...' (regra)",
    alternativa="A: normalizar pelo GLOSSARIO l.21 ('...' no meio e no fim; '......' só no início) · B: registrar a exceção do "
                "Disco 2 ('......' em toda parte; converte ~680 do consolidado) · C: deixar misturado",
    recomendacao_documentada="A (regra escrita, Disco 1 e consolidado já seguem); inclui as 12 reticências de início encurtadas "
                             "que estão nas 302 propostas (não aplicadas)",
    fonte="DECISOES_EDITORIAIS_09NOV §3e; E25; D06", decisao_provisoria_registrada_09nov="sem normalização nesta etapa (adiado)",
    consequencia_se_alterar="A: ~3.700 trocas mecânicas nas cenas; quebras e caixas de continuação mudam; janelas de Record/"
                            "réplica que se deslocarem precisam do oráculo",
    novo_teste="SIM: teste_quebra, auditar_caixas, oráculo, build e PPSSPP por amostragem", conteudo_reservado="—",
    decisao_depende_de="fazer DEPOIS da importação, num passo próprio (para não misturar com o lote)")
add(id="G2", grupo="I. Padronizações globais", assunto="travessão ―― ", chave="Disco 2 inteiro", onde_esta="cenas",
    jp="――", redacao_atual_completa="379 '——' nas cenas do Disco 2 (57 no Disco 1)",
    alternativa="'——' → '—' (GLOSSARIO l.24) · manter", recomendacao_documentada="tratar junto com G1 (mesma lógica)",
    fonte="DECISOES_EDITORIAIS_09NOV §3e; E26", decisao_provisoria_registrada_09nov="sem normalização nesta etapa",
    consequencia_se_alterar="mecânico; mesmo procedimento de G1", novo_teste="idem G1", conteudo_reservado="—",
    decisao_depende_de="G1")
e = ENV["2768"]
add(id="G3", grupo="I. Padronizações globais", assunto="nome do Record 54 (ぼうぎょ)", chave="envpsp 2768 (descrição 2770)",
    onde_esta="envpsp", jp=e[1], redacao_atual_completa=e[3],
    alternativa="'DEFESA' (substantivo, como ぼうぎょ; não parece inglês) — se adotado, conferir a descrição 2770",
    recomendacao_documentada="sem recomendação forte; série LUTAR / DEFENDER / GOLPE ESPECIAL em maiúsculas de menu (como o Disco 1)",
    fonte="E27; D08", decisao_provisoria_registrada_09nov="manter 'DEFENDER'",
    consequencia_se_alterar="só envpsp", novo_teste="conferir a janela de Record (_GSEN_0024A)", conteudo_reservado="—")
add(id="G4", grupo="I. Padronizações globais", assunto="pares de variantes (mesmo JP, PT diferente)",
    chave="_CKUR_0018A@28×_CKUR_0018B@28; _CKUR_0018A@40×_CKUR_0018B@40; _CKUR_0018A@71×_CKUR_0018B@79; "
          "_EMAN_0027A@74×_EMAN_0027A@215",
    onde_esta="consolidado (a importar)", jp="(ver 1_INVENTARIO_303_E_6.tsv)", redacao_atual_completa="redações diferentes para o mesmo JP",
    alternativa="escolher uma redação para cada par", recomendacao_documentada="nenhuma: conteúdo reservado, o Claude não escolhe a redação",
    fonte="D07", decisao_provisoria_registrada_09nov="—", consequencia_se_alterar="consolidado: troca condicionada antes da importação",
    novo_teste="as 3 do CKUR já foram vistas no jogo como caixas de continuação (Fase 12); se o texto mudar, ver de novo",
    conteudo_reservado="SIM", decisao_depende_de="REVISÃO HUMANA ESPECIALIZADA")

for r in LINHAS:
    for c in (CAB.index("redacao_atual_completa"), CAB.index("alternativa")):
        assert "\n" not in r[c]
with open(OUT / "TABELA_DECISOES.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(CAB)
    w.writerows(LINHAS)

# ---------------------------------------------------------------- classificação das 2.567
liga = collections.defaultdict(list)
for r in LINHAS:
    for m in re.finditer(r"(_[A-Z]{4}_\d{4}[A-Z])@(\d+)", r[CAB.index("chave")]):
        liga[(m.group(1), m.group(2))].append(r[0])
f12 = {}
for r in tsv(AP / "FASE12_VALIDACAO_ISO_COMPLETA/RESULTADOS_20_CAIXAS.tsv"):
    f12[(r["cena"], r["idx_jp"])] = r["resultado"]
CAB2 = ["cena", "idx", "origem_traducao", "grupo_07nov", "classe_evidencia", "evidencia_individual_de_revisao",
        "reservada_revisao_humana", "motivo_reserva", "decisao_editorial_pendente_ligada", "validacao_tecnica",
        "aprovacao_humana", "proxima_acao"]
rows2, cont = [], collections.Counter()
for k, c in COB.items():
    cat = c["categoria"]
    if "RESERVADA" in cat:
        classe, ev, acao = "III. Reservada para revisão humana especializada", "não conta (conteúdo reservado; a evidência de IA, se houver, não substitui a revisão)", "revisão humana especializada"
    elif "DOCUMENTADA" in cat:
        classe, ev, acao = "I. Revisão linguística individual documentada (IA)", "SIM: " + c["evidencias"][:160], "aprovação humana (ler a nota registrada)"
    else:
        classe, ev, acao = "II. Só veredito de IA, sem justificativa individual", "NÃO (veredito 'OK'/'FIEL' sem nota)", "revisão/aprovação humana (critério a definir)"
    lig = sorted(set(liga.get(k, [])))
    if lig:
        acao += "; decidir antes: " + ", ".join(lig)
    tec = "importação simulada OK (Fase 11)" + (f"; exibição conferida no PPSSPP pela métrica (Fase 12): {f12[k]}" if k in f12 else "")
    rows2.append([k[0], k[1], c["origem_traducao"], c["grupo_07nov"], classe, ev, "SIM" if classe.startswith("III") else "não",
                  c["motivo_reserva_registrado"], ", ".join(lig) or "—", tec, "NÃO (nenhuma registrada)", acao])
    cont[classe] += 1
rows2.sort()
with open(OUT / "CLASSIFICACAO_2567.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(CAB2)
    w.writerows(rows2)

res = {"decisoes": len(LINHAS), "por_grupo": collections.Counter(r[1] for r in LINHAS),
       "classificacao_2567": cont, "total_2567": len(rows2),
       "com_decisao_pendente_ligada": sum(1 for r in rows2 if r[8] != "—"),
       "aprovacao_humana": 0}
(OUT / "_resumo.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
