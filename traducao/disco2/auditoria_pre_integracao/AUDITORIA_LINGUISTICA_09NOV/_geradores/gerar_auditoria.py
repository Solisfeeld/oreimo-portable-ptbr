#!/usr/bin/env python3
"""Auditoria linguística do Disco 2 (09/11/2026) — SÓ LEITURA dos arquivos do projeto.

Gera a pasta traducao/disco2/auditoria_pre_integracao/AUDITORIA_LINGUISTICA_09NOV/ (recusa sobrescrever).
Não altera cenas, consolidados, pendentes.tsv, envpsp, álbum, ferramentas nem ISOs.
"""
import csv
import collections
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 9)
D2 = ROOT / "traducao" / "disco2"
A = D2 / "auditoria_pre_integracao"
OUT = A / "AUDITORIA_LINGUISTICA_09NOV"
SCR = Path(sys.argv[1]) if len(sys.argv) > 1 else None   # pasta com tk_jp.tsv e album_en.tsv
if OUT.exists():
    sys.exit(f"{OUT} já existe: não sobrescrevo")
OUT.mkdir()


def load(p, key=("cena", "idx")):
    with open(p, encoding="utf-8") as f:
        return {(r[key[0]], int(r[key[1]])): r for r in csv.DictReader(f, delimiter="\t")}


def write(name, header, rows):
    with open(OUT / name, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        for r in rows:
            w.writerow(["" if x is None else x for x in r])
    return len(rows)


# ---------------------------------------------------------------- fontes
TRAB = load(D2 / "humana" / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv")
V4 = load(A / "VALIDACAO_CLAUDE46_303" / "v4" / "TRADUCOES_2610_COPIA_REVISADA_V4.tsv")
R303 = load(A / "REVISAO_FINAL_303_07NOV" / "RESULTADO_REVISAO_303.tsv")
R6 = load(A / "REVISAO_FINAL_303_07NOV" / "RESULTADO_REVISAO_6_ANTIGAS.tsv")
C46 = load(A / "VALIDACAO_CLAUDE46_303" / "REVISAO_303_CLAUDE46.tsv")
C6 = load(A / "VALIDACAO_CLAUDE46_303" / "REVISAO_6_ANTIGAS_CLAUDE46.tsv")
D52 = load(A / "VALIDACAO_CLAUDE46_303" / "v2" / "DUVIDAS_52_RECLASSIFICADAS.tsv")
V43 = load(A / "VALIDACAO_CLAUDE46_303" / "v2" / "VERIFICACAO_43_CORRECOES.tsv")
PROP = load(A / "APROVACAO_EDITORIAL_V4" / "PROPOSTA_FINAL_43" / "DECISOES_PROPOSTAS_43.tsv")
PAR = load(A / "APROVACAO_EDITORIAL_V4" / "PARECER_INDEPENDENTE_43.tsv")
REA = load(A / "REAVALIACAO_CRITICA_V4" / "TABELA_REAVALIACAO_43_CORRIGIDA.tsv")
TES = {}
with open(A / "TESTES_INSPECAO_V4" / "RESULTADOS_43_ENTRADAS.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        TES[(r["cena"], int(r["idx_jp"]))] = r
F438 = load(D2 / "humana" / "auditoria_fidelidade.tsv")

CENAS = {}
for p in sorted((D2 / "cenas").glob("*.txt")):
    CENAS[p.stem] = {e.idx: e for e in tradfile.parse(p)[1]}


def ent(k):
    return CENAS[k[0]][k[1]]


def pt_atual(k):
    """(texto, onde) — o PT que hoje vale para a chave."""
    e = ent(k)
    if e.pt:
        return e.pt, "cena (integrado; entra na ISO)"
    if k in TRAB:
        return TRAB[k]["pt-br"], "consolidado TRABALHO_07NOV (não entra na ISO até importar)"
    return "", "sem PT"


# ---------------------------------------------------------------- verificações objetivas
JPW = re.compile(r"[぀-ヿ一-鿿々ー]{2,}")
RUN_JP = re.compile(r"[…‥]+")
RUN_PT = re.compile(r"\.{3,}")
HON = re.compile(r"([一-鿿ァ-ヺ]{1,6})(ちゃん|さん|くん|君|氏|先輩|様)")
HON_PT = {"ちゃん": "-chan", "さん": "-san", "くん": "-kun", "君": "-kun", "氏": "-shi", "様": "-sama"}


def strip_code(s):
    return re.sub(r"｛\d+：|｝", "", s)


def chk_reticencias(jp, pt):
    """Só o que foge do GLOSSARIO (l.21) E da prática do Disco 2: 「……」 no início da fala ou 「…………」+ reduzidos a '...'.
    (No meio/fim o Disco 2 usa '......' em ~92% dos casos e o Disco 1/GLOSSARIO usam '...': divergência global, ver relatório.)"""
    j = strip_code(jp)
    p = strip_code(pt)
    runs_j = [(m.start(), len(m.group())) for m in RUN_JP.finditer(j)]
    runs_p = [len(m.group()) for m in RUN_PT.finditer(p)]
    if not runs_j or len(runs_j) != len(runs_p):
        return ""
    dif = []
    for (pos, n), g in zip(runs_j, runs_p):
        inicio = pos == 0 or j[:pos].strip("　「『（") == ""
        if (n >= 4 or inicio) and g < 6:
            dif.append(f"「{'…'*n}」{'no início' if inicio else ''} → '{'.'*g}' (GLOSSARIO l.21 e prática do Disco 2: '......')")
    return "reticências encurtadas: " + "; ".join(dif) if dif else ""


def chk_w(jp, pt):
    nj = jp.count("ｗ") + jp.count("w")
    if not nj:
        return ""
    m = re.findall(r"\bk{1,}\b", pt)
    if not m:
        return f"JP tem {'ｗ'*nj}; PT sem k (GLOSSARIO l.35)"
    if max(len(x) for x in m) != nj and nj <= 4:
        return f"JP {'ｗ'*nj} × PT {max(m, key=len)} (intensidade)"
    return ""


def chk_hon(jp, pt):
    out = []
    for nome, suf in HON.findall(jp):
        if "兄" in nome or "姉" in nome or nome.endswith(("彼", "嬢", "子")) or nome in ("可愛い子",):
            continue
        if suf == "先輩":
            if not re.search(r"senpai|veteran", pt, re.I):
                out.append(f"{nome}{suf}: PT sem 'senpai'/'veterano'")
        elif HON_PT[suf] not in pt:
            out.append(f"{nome}{suf}: PT sem '{HON_PT[suf]}'")
    return "; ".join(out)


# índice JP -> ocorrências (para variantes paralelas)
POR_JP = collections.defaultdict(list)
for cena, d in CENAS.items():
    for idx, e in d.items():
        t, onde = pt_atual((cena, idx))
        if t and len(e.jp) >= 6:
            POR_JP[e.jp].append(((cena, idx), t))


def chk_variantes(k):
    e = ent(k)
    meu = pt_atual(k)[0]
    out = []
    for k2, t2 in POR_JP.get(e.jp, []):
        if k2 != k and t2 != meu:
            out.append(f"{k2[0]}@{k2[1]}: «{t2[:70]}»")
    return " | ".join(out[:3])


REM = re.compile(r"(?:Idêntico|Duplicata|Variante|idêntico|duplicata|variante|Idem)[^@]*?(?:(\d{4}[A-Z])\s*)?@\s*(\d+)")


def classif_evid(k, just):
    toks = JPW.findall(just)
    e = ent(k)
    if toks and any(t in e.jp for t in toks):
        return "ESPECIFICA (cita termo do JP da unidade)"
    m = REM.search(just)
    if m:
        cena2 = k[0] if not m.group(1) else re.sub(r"\d{4}[A-Z]$", m.group(1), k[0])
        k2 = (cena2, int(m.group(2)))
        if k2[0] in CENAS and k2[1] in CENAS[k2[0]]:
            e2 = CENAS[k2[0]][k2[1]]
            jp_ok = e2.jp == e.jp
            pt_ok = pt_atual(k2)[0] == pt_atual(k)[0]
            if jp_ok:
                return f"REMISSIVA_VERIFICADA (JP = {k2[0]}@{k2[1]}; PT {'igual' if pt_ok else 'DIFERENTE'})"
            return f"REMISSIVA_FALHA (JP de {k2[0]}@{k2[1]} é outro)"
        return f"REMISSIVA_SEM_ALVO ({k2[0]}@{k2[1]} não existe)"
    if "Revisão manual complementar" in just or len(just) < 45:
        return "GENERICA (sem evidência verificável)"
    return "DESCRITIVA (explica a escolha, sem citar o JP)"


# ---------------------------------------------------------------- 1. inventário 303 + 6
inv = []
cont = collections.Counter()
for k in sorted(R303):
    e = ent(k)
    c = C46[k]
    texto, onde = pt_atual(k)
    revisto = c["pt_anterior"]
    n43 = PROP[k]["n"] if k in PROP else ""
    ev = classif_evid(k, c["justificativa"])
    passes = ["07/11 Sonnet: classificou sem comparar (REVISAO_HUMANA_NECESSARIA)", f"07/11 Claude 4.6: {c['resultado']}"]
    if k in D52:
        passes.append(f"07/11 V2: {D52[k]['classificacao']}")
    if k in V43:
        passes.append(f"07/11 V2 (correção verificada): {V43[k]['tipo']}")
    if k in PAR:
        passes.append("08/11 parecer independente")
    if k in REA:
        passes.append(f"08/11 reavaliação crítica: {REA[k]['classificacao']}")
    if k in PROP:
        passes.append(f"08/11 proposta final: {PROP[k]['decisao']}")
    if k in PROP:
        nivel = "N3 — comparação múltipla (4 passes independentes)"
    elif k in D52:
        nivel = "N2 — duas passagens (Claude 4.6 + reclassificação V2)"
    elif ev.startswith(("ESPECIFICA", "REMISSIVA_VERIFICADA", "DESCRITIVA")):
        nivel = "N1 — uma passagem (Claude 4.6) com evidência"
    else:
        nivel = "N0 — declarada sem evidência verificável"
    efetiva = "SIM" if nivel[:2] in ("N1", "N2", "N3") else "NÃO"
    atual_eq_revisto = "SIM" if texto == revisto else "NÃO"
    obs = []
    if texto.startswith("...") and not strip_code(e.jp).startswith(("…", "‥", "・")):
        obs.append("TEXTO TRUNCADO na cena (perda de conteúdo)")
    for f in (chk_reticencias(e.jp, texto), chk_w(e.jp, texto), chk_hon(e.jp, texto)):
        if f:
            obs.append(f)
    var = chk_variantes(k)
    if var:
        obs.append("variante paralela com PT diferente: " + var)
    pend = "conferência humana especializada (critério de conteúdo do projeto; nenhuma aprovação humana registrada)"
    cont[nivel[:2]] += 1
    inv.append([k[0], k[1], "303 nova", R303[k]["origem"], e.speaker_jp or "narração", n43, nivel, efetiva, ev,
                " → ".join(passes), atual_eq_revisto, onde, e.jp, texto, " || ".join(obs), pend])
for k in sorted(R6):
    e = ent(k)
    c = C6[k]
    texto, onde = pt_atual(k)
    ev = classif_evid(k, c["justificativa"])
    nivel = "N1 — uma passagem (Claude 4.6) com evidência" if not ev.startswith("GENERICA") else "N0 — declarada sem evidência verificável"
    cont["6_" + nivel[:2]] += 1
    obs = [x for x in (chk_reticencias(e.jp, texto), chk_w(e.jp, texto), chk_hon(e.jp, texto)) if x]
    inv.append([k[0], k[1], "6 antigas (438)", "cena (anterior a 04/11)", e.speaker_jp or "narração", "", nivel,
                "SIM" if nivel.startswith("N1") else "NÃO", ev,
                f"07/11 Sonnet: sem comparação → 07/11 Claude 4.6: {c['resultado']}",
                "SIM" if texto == c.get("pt_anterior", texto) else "NÃO", onde, e.jp, texto, " || ".join(obs),
                "conferência humana especializada (está entre as 438 de CONFERÊNCIA EXTERNA)"])
write("1_INVENTARIO_303_E_6.tsv",
      ["cena", "idx", "conjunto", "origem", "locutor", "n_43", "nivel_comparacao", "comparacao_jp_pt_efetiva",
       "evidencia_claude46", "historico_de_revisao", "texto_atual_igual_ao_revisado", "onde_esta_o_pt_atual",
       "jp", "pt_atual", "achados_objetivos_09nov", "pendencia"], inv)

# ---------------------------------------------------------------- 2. as 43: proposta × V4 × testada
t43 = []
cont43 = collections.Counter()
for k, r in sorted(PROP.items(), key=lambda x: int(x[1]["n"])):
    e = ent(k)
    cena_txt = e.pt
    v4c = V4[k]["pt-br"]
    ant = TRAB[k]["pt-br"]
    prop_col = r["pt_final_proposto"]
    resumida = prop_col.startswith("...") and not v4c.startswith("...") and not ant.startswith("...")
    if r["decisao"] == "MANTER_V4":
        completo = v4c if resumida else prop_col
    elif r["decisao"] == "MANTER_ANTERIOR":
        completo = ant if (prop_col.startswith("...") and not ant.startswith("...")) else prop_col
    else:
        completo = prop_col
    teste = TES[k]
    situ = []
    if cena_txt == completo:
        situ.append("CENA = PROPOSTA")
    else:
        if cena_txt.startswith("...") and not completo.startswith("..."):
            situ.append("CENA TRUNCADA (só um trecho da fala)")
        if k in REA and cena_txt == REA[k]["traducao_final_proposta"]:
            situ.append(f"CENA = reavaliação crítica ({REA[k]['classificacao']}), não a proposta")
        elif not situ:
            situ.append("CENA difere da proposta")
    if resumida:
        situ.append("coluna pt_final_proposto da PROPOSTA está RESUMIDA ('...'): texto completo reconstruído")
    cont43[situ[0]] += 1
    t43.append([r["n"], k[0], k[1], r["decisao"], r["classificacao"], e.jp, ant, v4c, prop_col, completo, cena_txt,
                teste["status_visual"], teste["status_navegacao"], " | ".join(situ),
                "Viva o lolicon (proposta) × Viva os lolicons (cena/teste)" if "lolicon" in v4c.lower() else ""])
write("1b_CONFERENCIA_43_PROPOSTA_x_V4_TESTADA.tsv",
      ["n", "cena", "idx", "decisao_proposta", "classificacao", "jp", "pt_anterior_TRABALHO", "pt_V4_arquivo",
       "pt_final_proposto_COMO_ESTA_NA_PROPOSTA", "pt_final_proposto_TEXTO_COMPLETO", "pt_na_cena_e_na_ISO_V4",
       "status_visual_teste", "status_navegacao_teste", "situacao", "obs"], t43)

# ---------------------------------------------------------------- 3. textos sem PT (inventário individual)
sem = []
# 3a falas: unidades das cenas sem PT
for cena, d in CENAS.items():
    for idx, e in sorted(d.items()):
        if not e.pt:
            k = (cena, idx)
            cand = TRAB.get(k, {}).get("pt-br", "")
            st = "303 (sem revisão humana)" if k in R303 else "2.307 revisadas por IA (1122/semântica)"
            sem.append(["FALA" if e.type == 100 else ("TITULO_CENA_OBJ" if e.type == 700 else "AVISO"), cena, idx,
                        e.kind, "EXIBIDO (sai em japonês na ISO V4)", e.jp, " ".join(e.en)[:200],
                        cand, f"PT existe só no consolidado (reservada; {st}); depende de aprovação + importação"])
# 3b truncadas (exibidas incompletas)
for row in t43:
    if "TRUNCADA" in row[13]:
        sem.append(["FALA_TRUNCADA", row[1], row[2], "fala", "EXIBIDO INCOMPLETO", row[5], "", row[9],
                    "a cena tem só o trecho final; ver 3_PROPOSTAS_POR_CENA.tsv"])
write_sem = sem  # completado abaixo com balões, títulos, álbum, Record e imagens

# ---------------------------------------------------------------- balões de réplica (91)
BAL_PROP = {
 # nome: (ref_idx | None, proposta | None, nota)
 "BKIR_0004TA": (None, "Claro que não", "fala exata não localizada; mesmo JP de CKUR_0009TC (@117 'Claro que não!') e do Disco 1 (んなわけあるかぁ → 'Claro que não!')"),
 "BKIR_0004TB": (None, "Não é isso!", "fala exata não localizada (@136 é 最後だけ違う); conferir a fala que segue a réplica"),
 "BKIR_0013TA": (39, "A gente tá namorando", "= @39"),
 "BKIR_0020TA": (37, "Esse bordão é dos outros!", "@37 'Não copia o bordão dos outros!'; 人の芸風 = o estilo de outra pessoa (o do Kyousuke)"),
 "BKIR_0020TB": (70, "É mentira, boba", "@70 'É mentira, óbvio, sua boba.' (Kirino)"),
 "BKIR_0023TA": (44, "Tá bem da cabeça?", "= @44"),
 "BKIR_0030TA": (46, None, ""), "BKIR_0030TB": (105, None, ""),
 "CKUR_0001TA": (41, "Quero falar agora", "= @41"),
 "CKUR_0001TB": (118, "Não é isso", "@118 'Então, não é isso......' / @91 'Não é nada disso!'"),
 "CKUR_0001TC": (132, "Ei, tá tudo bem!?", "@132 'Ei, Kuroneko. Tá tudo bem?'"),
 "CKUR_0005TA": (33, "Concordo", "= @33"),
 "CKUR_0005TB": (63, "Vamos numa loja de eletrônicos?", "= @63; 31 caracteres — conferir largura no balão (alternativa: 'Loja de eletrônicos?')"),
 "CKUR_0005TC": (94, "Eu pago", "@94 'Esta eu pago.'"),
 "CKUR_0009TA": (37, "Sim", "おう genérico; Disco 1 おう！ → 'Sim!'; @37 'Q-quero.' (a resposta depende da pergunta: conferir no jogo)"),
 "CKUR_0009TB": (68, "Acho que já tá bem fofa", "@68 'Acho que você já tá bem fofa assim.'"),
 "CKUR_0009TC": (117, "Claro que não", "@117 'Claro que não!'"),
 "CKUR_0016TA": (35, None, ""), "CKUR_0016TB": (47, None, ""), "CKUR_0016TC": (100, None, ""),
 "CKUR_0020TA": (38, "Que nada", "= @38"),
 "CKUR_0020TB": (65, None, "precedente do Disco 1: TKA0020B 見てねーよ！ → 'Não vi nada!'"),
 "CKUR_0020TC": (91, None, ""),
 "DSAO_0003TA": (33, "Por que fugiu?", "@33 'Por que você fugiu assim, do nada?'"),
 "DSAO_0003TB": (100, "Era só vir de Bajeena", "@100 'Era só vir de Bajeena, ué.'"),
 "DSAO_0025TA": (39, "Vocês", "@39 'Em vocês.' (resposta a uma pergunta) — se o balão tiver de casar com a fala: 'Em vocês'"),
 "EMAN_0002TA": (40, "Deixa comigo", "@40 'Deixa comigo!'"),
 "EMAN_0002TB": (86, "Isso é a Manami", "= @86"),
 "EMAN_0002TC": (130, "Não decidi nada", "= @130"),
 "EMAN_0008TA": (33, "É impressão sua, Manami", "= @33/@189"),
 "EMAN_0008TB": (78, "Meu coração disparou", "= @78/@234"),
 "EMAN_0008TC": (110, "Quer ir ver de novo?", "@110 もう一度見に行くか？ (o balão diz また: mesmo sentido)"),
 "EMAN_0015TA": (35, "Nem precisa dizer isso agora", "contexto @35 'Por que esse obrigada agora?' (今頃); fala exata não localizada"),
 "EMAN_0015TB": (74, "Tenho que responder?", "@74 'T-tenho que responder?'"),
 "EMAN_0015TC": (None, None, "fala exata não localizada; candidata @(linha 457) 'Mais que o pé, outra parte é que......' tem duplo sentido — decisão humana"),
 "EMAN_0018TA": (41, "É o Rokuon-ji", "@41 'Essa eu sei. Rokuon-ji, né?'"),
 "EMAN_0018TB": (68, "Não, não foi", "= @68/@235"),
 "EMAN_0018TC": (107, "Foi em 1394, não?", "= @107/@274"),
 "EMAN_0023TA": (44, "Tipo magistrado corrupto?", "= @44/@250"),
 "EMAN_0023TB": (84, "Você quase caiu, né", "@84 'Você quase caiu de verdade, né.'"),
 "EMAN_0023TC": (115, "Claro", "@115 'Claro que vamos.'; もちろんだ isolado = 'Claro'"),
 "FAYA_0005TA": (39, "Claro", "@39 'Claro. Eu já vi ela de cosplay...'"),
 "FAYA_0005TB": (83, "É pela Kirino", "@83 'Isto também é pela Kirino.'"),
 "FAYA_0005TC": (112, None, ""),
 "FAYA_0009TA": (None, None, "rota Ayase (romance; conteúdo reservado)"), "FAYA_0009TB": (66, None, ""), "FAYA_0009TC": (106, None, ""),
 "FAYA_0013TA": (34, None, ""), "FAYA_0013TB": (63, None, ""), "FAYA_0013TC": (88, None, ""),
 "FAYA_0017TA": (37, None, ""), "FAYA_0017TB": (75, None, ""), "FAYA_0017TC": (105, None, ""),
 "FAYA_0025TA": (39, None, ""), "FAYA_0025TB": (70, None, ""), "FAYA_0025TC": (108, None, ""),
 "GSEN_0001TA": (32, "Não é desculpa!", "@32 'Não é desculpa, aquilo foi força maior!'"),
 "GSEN_0001TB": (48, "Não era essa a intenção", "@48; Disco 1 そういうつもりじゃ → 'Não foi o que eu quis dizer'"),
 "GSEN_0001TC": (68, None, ""),
 "GSEN_0005TA": (49, None, ""),
 "GSEN_0005TB": (85, "Ele deve ter os motivos dele", "@85 '...mas ele deve ter os motivos dele, não acha?'"),
 "GSEN_0005TC": (111, "Você também fez!?", "@111 'Você também fez isso!?'"),
 "GSEN_0009TA": (53, "Apoio", "@53 'O de apoio, digamos.'"),
 "GSEN_0009TB": (84, "Testador", "@84/@116/@119 'testador'"),
 "GSEN_0009TC": (166, "A vida tá zerada", "@166 '...a vida do Makabe-kun tá zerada.'"),
 "GSEN_0013TA": (37, "Ah, chega, para com isso!!", "= @37 (1ª frase)"),
 "GSEN_0013TB": (91, "Gosta de alguém?", "@88+@91 repartem a pergunta ('...g-gosta......' / 'de alguém?')"),
 "GSEN_0013TC": (120, "Essa é a parte principal?", "= @120"),
 "GSEN_0017TA": (20, "Calma, calma", "@20 'Calma, calma, não fica tão irritada.'"),
 "GSEN_0017TB": (47, "Tô acostumado com o Akagi", "@47 'Bom, eu tô acostumado a lidar com o Akagi.' (forma curta para o balão)"),
 "GSEN_0017TC": (76, "A Kuroneko também disse, né?", "= @76 (1ª frase)"),
 "GSEN_0020TA": (32, "Não tem problema, né?", "@32 'Acho que não tem problema, né?'"),
 "GSEN_0020TB": (56, "Acho que é fofa", "@55-56 'A Sena é...... bom...... f...... fofa, não......?'"),
 "GSEN_0020TC": (87, "Claro que pode", "@87 '...é claro que pode.'"),
 "IYAM_0003TA": (33, "Tanto faz", "= @33"),
 "IYAM_0003TB": (53, "Tô preocupado com você", "@53 'Eu tô preocupado com você.'"),
 "KIFK_0001TA": (78, None, ""), "KIFK_0001TB": (92, None, ""), "KIFK_0001TC": (121, None, ""),
 "KIFK_0006TA": (43, None, "（笑） = '(risos)'"), "KIFK_0006TB": (60, None, "depende também da decisão sobre 'lolicon' (ver 4_DECISOES_HUMANAS.tsv)"),
 "KIFK_0019TA": (30, "......E aí", "= @30 (GLOSSARIO l.21: …… no início → ......)"),
 "KIFK_0019TB": (85, "Mais ou menos", "@85 '......Bom, mais ou menos.'"),
 "KIFK_0019TC": (131, "Me ensina a cozinhar", "@131 'Me ensina...... a cozinhar, por favor!'"),
 "KIFK_0028TA": (28, "Tá me ouvindo?", "@28 'Ei, tá me ouvindo?'"),
 "KIFK_0028TB": (54, "Eu fico triste", "@54 'Porque eu fico triste, ué.'"),
 "KIFK_0028TC": (88, "Não tem nada a ver, né?", "@88 (narração) 関係なくないか？ 'Não tem nada a ver, tem?'"),
 "KIFK_0028TD": (98, "Não muda de assunto", "= @98"),
 "KIFK_0030TA": (72, None, ""),
 "KIFK_0033TA": (67, "O quêêê!", "@67 'O quêêê! Como assim!?'"),
 "KIFK_0033TB": (141, None, "ｗｗ → 'kk' (GLOSSARIO l.35)"),
}
bal_rows = []
cb = collections.Counter()
for line in open(SCR / "tk_jp.tsv", encoding="utf-8"):
    nome, jp = line.rstrip("\n").split("\t")
    cena = "_" + nome[:-1]
    ref, prop, nota = BAL_PROP[nome]
    jp_l = pt_l = orig = ""
    if ref is not None and ref in CENAS[cena]:
        e = CENAS[cena][ref]
        jp_l = e.jp
        k = (cena, ref)
        if e.pt:
            pt_l, orig = e.pt, ("cena (438: conferência externa)" if k in F438 else "cena")
        elif k in TRAB:
            pt_l, orig = TRAB[k]["pt-br"], "consolidado 2610 (reservada)"
    reservado = orig.startswith("consolidado") or "438" in orig or (prop is None)
    if prop and not reservado:
        estado = "PROPOSTA (Claude, 09/11)"
    elif prop is None and orig.startswith("consolidado"):
        estado = "RESERVADO — derivar da tradução externa da fala; aprovação humana"
    else:
        estado = "DECISÃO HUMANA"
    cb[estado.split(" —")[0].split(" (")[0]] += 1
    bal_rows.append([nome, f"image_tukkomi/{nome}.gim (+ script/{cena}/000/003image_tukkomi/)", jp,
                     f"{cena}@{ref}" if ref is not None else "", jp_l, pt_l, orig, prop or "", estado, nota])
    write_sem.append(["BALAO_REPLICA", cena, nome, "imagem", "EXIBIDO (balão em japonês)", jp, "", prop or "",
                      estado])
write("2b_BALOES_REPLICA_91.tsv",
      ["imagem", "arquivos", "jp_balao", "fala_de_referencia", "jp_fala", "pt_fala", "origem_pt_fala",
       "proposta_pt_balao", "estado", "nota"], bal_rows)

# ---------------------------------------------------------------- títulos de cena do envpsp
TIT = collections.defaultdict(list)
for cena, d in CENAS.items():
    for idx, e in d.items():
        if e.type == 700:
            TIT[e.jp].append((cena, idx, e.pt, TRAB.get((cena, idx), {}).get("pt-br", "")))
with open(D2 / "sistema" / "envpsp.tsv", encoding="utf-8") as f:
    ENV = list(csv.DictReader(f, delimiter="\t"))
JPC = re.compile(r"[぀-ヿ一-鿿]")
tit_rows = []
ct = collections.Counter()
meta = collections.Counter()
for r in ENV:
    if r["pt"]:
        continue
    if not JPC.search(r["jp"]):
        j = r["jp"]
        cat = ("nome de arquivo de cena" if j.endswith(".txt") else "código de produto/save" if re.match(r"^[A-Z]{4}\d{5}", j) or "SAVEDATA" in j
               else "código de imagem (BG…)" if re.match(r"^BG\d", j) else "números/símbolos/tempo" if re.match(r"^[\d０-９\-\.\s/:Ｎｏ．_%％：ǀༀĀ]*$", j)
               else "nome de música (em inglês no próprio JP)" if 4033 <= int(r["token"]) <= 4060 or 4794 <= int(r["token"]) <= 4821
               else "outro (ON/OFF/OK/H/command1/hoge…)")
        meta[cat] += 1
        continue
    alvo = TIT.get(r["jp"], [])
    pt_c = next((x[2] for x in alvo if x[2]), "")
    pt_r = next((x[3] for x in alvo if x[3]), "")
    cenas_ = ", ".join(f"{x[0]}@{x[1]}" for x in alvo)
    if pt_c:
        est = "SINCRONIZAR (o PT já existe no bloco 700 da cena)"
    elif pt_r:
        est = "DEPENDE DAS 2.610 (título reservado; PT só no consolidado)"
    else:
        est = "SEM FONTE"
    ct[est.split(" (")[0]] += 1
    tit_rows.append([r["token"], r["jp"], r["en"], cenas_, pt_c or pt_r, est])
    write_sem.append(["TITULO_ENVPSP", cenas_, r["token"], "título (envpsp)", "EXIBIDO (fluxograma/lista de cenas)",
                      r["jp"], r["en"], pt_c or pt_r, est])
write("2c_TITULOS_ENVPSP_232.tsv", ["token", "jp", "en", "cena@bloco700", "pt_fonte", "estado"], tit_rows)

# ---------------------------------------------------------------- álbum
ALB_EN = {}
for line in open(SCR / "album_en.tsv", encoding="utf-8"):
    n, t = line.rstrip("\n").split("\t", 1)
    ALB_EN[int(n)] = t
ALB_PROP = {
 0: ("Yamineko e a crônica da queda no caça-níquel", "paródia de 賭博堕天録カイジ; 闇猫 = Yamineko (IYAM_0003T @33) — confirmar a paródia"),
 1: ("Kanako, enterrada", "埋まる = ficar enterrada/soterrada; o JP não diz onde"),
 4: ("O trabalho de Kurusu Kanata", "ordem de nome JP, como 'Kousaka Kirino'"),
 5: ("O talento da idol Kanako", "実力 = capacidade real; GLOSSARIO: Kanako, idol de evento"),
 10: ("Papo de garotas, cada uma do seu jeito", "三者三様 = três pessoas, três jeitos"),
 19: ("Saori leva um tombo", "すってんころりん = onomatopeia de tombo"),
 23: ("A descida de Kamineko!?", "= título da cena (bloco 700) 神猫降臨！？"),
 27: ("O Cruzado Encapuzado de orelhas pontudas", "ケープド・クルセイダー = 'Caped Crusader' (Batman); no Brasil, 'Cruzado Encapuzado'"),
 34: ("Bajeena, feito peixe na água, em Akihabara", "水を得た(魚); a cena usa 'feito peixe na água'"),
 35: ("Um passeio elegante", "a rota usa 'feriado elegante' (優雅な休日)"),
 36: ("Kyousuke encara a maior provação", ""),
 39: ("A derrota da irmã mais velha perfeita", "完全無欠 = sem nenhum defeito; 姉 = irmã mais velha"),
 42: ("O vovô animadíssimo entra em cena!", "参上 = entrada teatral; a rota usa 'vovô'"),
 44: ("Minha amiga de infância é uma moça do povo nata", "parodia o título da série; a cena usa 'moça do povo' (町娘); 47 caracteres — conferir largura"),
 47: ("A família Tamura inteira vem receber", "総出 = todos juntos"),
 53: ("Ayase do Lado Sombrio!?", ""),
 60: ("Um dia de clube no 3º ano do ensino médio", "GLOSSARIO l.67: 高校 = ensino médio"),
 62: ("Desenvolvendo o jogo", ""),
 63: ("O dia a dia da família Akagi... será?", "…… → ... (GLOSSARIO l.21)"),
 64: ("Sena e o café de mordomos", "a rota usa 'café de mordomos'"),
 65: ("A batalha final contra o Akagi", ""),
 67: ("Caminhando com os companheiros", "仲間: sujeito omitido, mantido oculto"),
 68: ("Entrada na empresa: final feliz, segundo a Sena", "瀬菜的に = do ponto de vista da Sena; a rota usa 'entrar na empresa'"),
 70: ("Família Oreimo completa!", ""),
}
ALB_HUM = {
 6: "教え子 sem gênero no JP (a aluna/o aluno de quem?) — ver a CG antes de traduzir",
 13: "quem diz 高坂くん? (registro e gênero do falante) — ver a CG; candidata: '\"O Kousaka-kun é superdescolado!\" — a cena'",
 26: "rota Kuroneko (romance); candidata neutra: 'A purikura que não dá pra mostrar a ninguém'",
 37: "友達: número e gênero não ditos no JP (amigos/amigas) — ver a CG",
 38: "宿敵 sem gênero; quem fala わたくし? — ver a CG",
}
alb_rows = []
ca = collections.Counter()
with open(D2 / "sistema" / "album.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        n = int(r["n"])
        if r["pt"]:
            est, prop, nota = "JÁ TEM PT", r["pt"], r["nota"]
        elif n in ALB_PROP:
            prop, nota = ALB_PROP[n]
            est = "PROPOSTA (Claude, 09/11)"
        elif n in ALB_HUM:
            prop, nota, est = "", ALB_HUM[n], "DECISÃO HUMANA"
        else:
            prop, nota, est = "", "romance/intimidade de rota com personagem menor de idade (critério de conteúdo do projeto)", "RESERVADO — tradução externa"
        ca[est.split(" —")[0].split(" (")[0]] += 1
        alb_rows.append([n, r["jp"], ALB_EN.get(n, ""), r["pt"], prop, len(prop), est, nota])
        if not r["pt"]:
            write_sem.append(["ALBUM", "omake_cg/AlbumList.txt", n, "título de CG", "EXIBIDO (Extras › Álbum)",
                              r["jp"], ALB_EN.get(n, ""), prop, est])
write("2d_ALBUM_71.tsv", ["n", "jp", "en (ISO EN, referência)", "pt_atual", "proposta_pt", "caracteres",
                           "estado", "nota"], alb_rows)

# ---------------------------------------------------------------- Record 54 e imagens
rec = next(r for r in ENV if r["token"] == "2768")
write_sem.append(["NOME_RECORD", "envpsp", "2768 (Record 54)", "interface", "EXIBIDO", rec["jp"], rec["en"], rec["pt"],
                  "JÁ ESTÁ EM PT: 'DEFENDER' é o verbo português (série LUTAR / DEFENDER / GOLPE ESPECIAL, paródia de menu de RPG; nota do token 2765). O teste o leu como inglês. Ver 4_DECISOES_HUMANAS.tsv"])
with open(D2 / "sistema" / "imagens_qa.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if not r["estado"].startswith("APROVADO"):
            write_sem.append(["IMAGEM", r["origem"][:80], "", "imagem", "EXIBIDO (arte com texto)", r["JP"][:120], "",
                              r["PT"], f"imagens_qa.tsv: {r['estado']} (revisão visual suspensa pelo Mike em 04/11)"])
write_sem.append(["IMAGEM", "selo do canto superior direito da janela de Record", "", "imagem", "EXIBIDO",
                  "(japonês; visto em TESTES_INSPECAO_V4/DIAGNOSTICO_RECORDS.md l.118)", "", "",
                  "não identificado no imagens_qa.tsv — localizar a textura antes de propor"])
write("2_TEXTOS_SEM_PT.tsv", ["categoria", "cena_ou_arquivo", "indice_ou_token", "tipo", "exibicao", "jp", "en",
                               "pt_candidato_ou_fonte", "estado"], write_sem)
write("2e_METADADOS_ENVPSP_SEM_PT.tsv", ["categoria", "quantidade", "tratamento"],
      [[k, v, "não exibido como texto traduzível ou mantido como no JP/Disco 1 (FORMATOS §7: nomes de músicas já em inglês no JP)"]
       for k, v in sorted(meta.items(), key=lambda x: -x[1])])

# ---------------------------------------------------------------- estatísticas para o relatório
st = {
    "niveis_303": dict(sorted((k, v) for k, v in cont.items() if not k.startswith("6_"))),
    "niveis_6": {k[2:]: v for k, v in cont.items() if k.startswith("6_")},
    "evid_303": collections.Counter(r[8].split(" (")[0] for r in inv if r[2] == "303 nova"),
    "situacao_43": cont43,
    "baloes": cb, "titulos": ct, "album": ca, "meta": meta,
    "falas_sem_pt": sum(1 for r in write_sem if r[0] == "FALA"),
    "falas_sem_pt_303": sum(1 for r in write_sem if r[0] == "FALA" and "303" in r[8]),
    "achados": sum(1 for r in inv if r[14]),
}
for k, v in st.items():
    print(k, dict(v) if isinstance(v, collections.Counter) else v)
