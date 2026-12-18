#!/usr/bin/env python3
"""Recuperação dos truncamentos e integridade editorial do Disco 2 (09/11/2026) — SÓ LEITURA do projeto.

Escreve apenas em traducao/disco2/auditoria_pre_integracao/RECUPERACAO_INTEGRIDADE_09NOV[_N]/ (pasta nova).
Uso: python3 gerar_recuperacao.py <scratchpad>   (precisa de iso_v4/RES.DAT extraído da ISO V4 e de rec/*.json)
"""
import collections
import contextlib
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path

SCR = Path(sys.argv[1])
sys.path.insert(0, str(SCR / "rec"))
from mapa_exato import mapa_exato, osc, construir, tradfile  # noqa: E402  (cópia só leitura do script da Fase 7)

csv.field_size_limit(10 ** 9)
ROOT = Path("/home/mike/Documentos/Oreimo")
D2 = ROOT / "traducao/disco2"
A = D2 / "auditoria_pre_integracao"
OUT = A / "RECUPERACAO_INTEGRIDADE_09NOV"
n = 2
while OUT.exists():
    OUT = A / f"RECUPERACAO_INTEGRIDADE_09NOV_{n}"
    n += 1
OUT.mkdir()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p, kc=("cena", "idx")):
    with open(p, encoding="utf-8", newline="") as f:
        return {(r[kc[0]], int(r[kc[1]])): r for r in csv.DictReader(f, delimiter="\t")}


def write(name, header, rows):
    with open(OUT / name, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writerow(header)
        w.writerows([["" if x is None else x for x in r] for r in rows])
    return len(rows)


F = {
    "TRAB": D2 / "humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv",
    "V3": A / "VALIDACAO_CLAUDE46_303/v3/TRADUCOES_2610_COPIA_REVISADA_V3.tsv",
    "V4": A / "VALIDACAO_CLAUDE46_303/v4/TRADUCOES_2610_COPIA_REVISADA_V4.tsv",
    "CAND": A / "APROVACAO_EDITORIAL_V4/VALIDACAO_CANDIDATA/TRADUCOES_2610_CANDIDATA_PROPOSTA_FINAL.tsv",
    "TAB43": A / "APROVACAO_EDITORIAL_V4/TABELA_APROVACAO_43.tsv",
    "PROP": A / "APROVACAO_EDITORIAL_V4/PROPOSTA_FINAL_43/DECISOES_PROPOSTAS_43.tsv",
    "PAR": A / "APROVACAO_EDITORIAL_V4/PARECER_INDEPENDENTE_43.tsv",
    "REA": A / "REAVALIACAO_CRITICA_V4/TABELA_REAVALIACAO_43_CORRIGIDA.tsv",
    "REAF": A / "REAVALIACAO_CRITICA_V4/TRADUCOES_FINAIS_PROPOSTAS_CORRIGIDA.tsv",
    "INTEG": A / "INTEGRACAO_V4/COMPARACAO_ANTES_DEPOIS.tsv",
    "DIFV4": A / "VALIDACAO_CLAUDE46_303/v4/DIFERENCAS_V4_VS_TRABALHO.tsv",
    "T37": A / "VALIDACAO_CLAUDE46_303/pre_aprovacao/TABELA_37_DIFERENCAS.tsv",
    "TES": A / "TESTES_INSPECAO_V4/RESULTADOS_43_ENTRADAS.tsv",
    "R303": A / "REVISAO_FINAL_303_07NOV/RESULTADO_REVISAO_303.tsv",
    "R6": A / "REVISAO_FINAL_303_07NOV/RESULTADO_REVISAO_6_ANTIGAS.tsv",
    "C46": A / "VALIDACAO_CLAUDE46_303/REVISAO_303_CLAUDE46.tsv",
    "C6": A / "VALIDACAO_CLAUDE46_303/REVISAO_6_ANTIGAS_CLAUDE46.tsv",
    "D52": A / "VALIDACAO_CLAUDE46_303/v2/DUVIDAS_52_RECLASSIFICADAS.tsv",
    "SEM": A / "REVISAO_SEMANTICA.tsv",
    "C438": A / "CONFERENCIA_438.tsv",
    "F438": D2 / "humana/auditoria_fidelidade.tsv",
    "R1122": A / "REVISAO_FINAL_1122.tsv",
}
SHA_FONTES = {k: sha(p) for k, p in F.items()}
TRAB, V3, V4, CAND = load(F["TRAB"]), load(F["V3"]), load(F["V4"]), load(F["CAND"])
TAB43, PROP, PAR, REA, REAF = load(F["TAB43"]), load(F["PROP"]), load(F["PAR"]), load(F["REA"]), load(F["REAF"])
INTEG, DIFV4, T37 = load(F["INTEG"]), load(F["DIFV4"]), load(F["T37"])
TES = load(F["TES"], ("cena", "idx_jp"))
R303, R6, C46, C6, D52 = load(F["R303"]), load(F["R6"]), load(F["C46"]), load(F["C6"]), load(F["D52"])
C438, F438, R1122 = load(F["C438"]), load(F["F438"]), load(F["R1122"])
with open(F["SEM"], encoding="utf-8") as f:
    SEM = collections.defaultdict(list)
    for i, r in enumerate(csv.DictReader(f, delimiter="\t"), 2):
        SEM[(r["cena"], int(r["idx"]))].append((i, r))
CENAS = {p.stem: {e.idx: e for e in tradfile.parse(p)[1]} for p in sorted((D2 / "cenas").glob("*.txt"))}
ISOJ = json.load(open(SCR / "rec/iso_vs_cenas.json"))["res"]

# ---------------------------------------------------------------- texto bruto emitido na ISO V4 para as 43
jp_res = osc.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
v4_res = osc.ResDat.load(SCR / "iso_v4/RES.DAT")
names = construir.load_names(disco=2)
ISO43 = {}
for cena in sorted({k[0] for k in PROP}):
    oj, ov = jp_res.obj(cena), v4_res.obj(cena)
    with contextlib.redirect_stdout(io.StringIO()):
        mapa, extras, how = mapa_exato(2, cena, oj, ov, names)
    o = osc.parse_obj(ov)
    ext = set(extras)
    for k in [k for k in PROP if k[0] == cena]:
        b = mapa[k[1]]
        partes = [o.blocks[b].text]
        bb = b + 1
        while bb in ext:
            partes.append(o.blocks[bb].text)
            bb += 1
        ISO43[k] = (" ¶ ".join(partes), len(partes), f"bloco V4 {b} ({how})")


def excerto(t, jp):
    t2 = re.sub(r"^｛\d+：", "", t)
    return t2.startswith("...") and not re.sub(r"^｛\d+：", "", jp).startswith(("…", "‥", "・"))


def nucleo(t):
    return re.sub(r"^\.\.\.|\.\.\.?$", "", t).strip()


def completa(reg, jp, candidatos):
    """Se `reg` é excerto ('...'+trecho), devolve (texto completo, fonte) em que o trecho aparece literalmente."""
    if not excerto(reg, jp):
        return reg, "registro já completo"
    core = reg[3:]
    core2 = core[:-3] if core.endswith("...") and not core.endswith("......") else core
    for nome, txt in candidatos:
        if core in txt or core2 in txt:
            return txt, nome
    return None, "SEM FONTE"


def caixas(pt, fala):
    b = construir.layout(pt, fala)
    return len(b), max(construir._LAYOUT.width_fn(l, fala) for x in b for l in x)


# ---------------------------------------------------------------- 1. TRUNCAMENTOS_CONFIRMADOS
ARQS_EXCERTO = ["APROVACAO_EDITORIAL_V4/TABELA_APROVACAO_43.tsv (08/11 14:00) — 1ª ocorrência, colunas pt_anterior e pt_v4",
                "APROVACAO_EDITORIAL_V4/CORRECOES_INDISPENSAVEIS.tsv / MELHORIAS_OPCIONAIS.tsv (14:00)",
                "APROVACAO_EDITORIAL_V4/PROPOSTA_FINAL_43/DECISOES_PROPOSTAS_43.tsv (15:28) — pt_anterior, pt_v4, pt_final_proposto",
                "APROVACAO_EDITORIAL_V4/PARECER_INDEPENDENTE_43.tsv (15:52)",
                "REAVALIACAO_CRITICA_V4/TABELA_REAVALIACAO_43(_CORRIGIDA).tsv e TRADUCOES_FINAIS_PROPOSTAS(_CORRIGIDA).tsv (18:01/18:24) — traducao_final_proposta",
                "INTEGRACAO_V4 (19:25) — escreveu traducao_final_proposta nas cenas oficiais",
                "ISO V4 (19:37) — RES.DAT idêntico às cenas"]
trunc = []
restaura = {}
for k, p in sorted(PROP.items(), key=lambda x: int(x[1]["n"])):
    e = CENAS[k[0]][k[1]]
    if not excerto(e.pt, e.jp):
        continue
    ant, v4 = TRAB[k]["pt-br"], V4[k]["pt-br"]
    integrado = REA[k]["classificacao"]  # o que a integração aplicou
    alvo_v4 = v4 if integrado == "APROVAR_V4" else None
    rec, fonte = completa(e.pt, e.jp, [("V4 (TRADUCOES_2610_COPIA_REVISADA_V4.tsv, pt-br)", v4)])
    assert rec == alvo_v4, (k, integrado)
    core = e.pt[3:]
    core = core[:-3] if core.endswith("...") and not core.endswith("......") and not v4.endswith(core) else core
    pos = v4.find(core)
    assert pos >= 0, k
    perdido_ini, perdido_fim = v4[:pos].strip(), v4[pos + len(core):].strip()
    fontes = [nome for nome, txt in (("V4", v4), ("CANDIDATA_PROPOSTA_FINAL (15:34)", CAND[k]["pt-br"]),
                                     ("DIFERENCAS_V4_VS_TRABALHO.tsv:pt_v4", DIFV4.get(k, {}).get("pt_v4")),
                                     ("TABELA_37_DIFERENCAS.tsv:pt_novo", T37.get(k, {}).get("pt_novo"))) if txt == v4]
    nb, lw = caixas(v4, e.speaker_jp is not None)
    iso_txt, iso_cx, iso_bloco = ISO43[k]
    t = TES[k]
    if t["status_visual"] == "APROVADO_VISUALMENTE":
        tv = "APROVADO_VISUALMENTE (Fase 7) → INVALIDADO: o teste confirmou o texto truncado; retestar após restaurar"
    else:
        tv = f"{t['status_visual']} / {t['status_navegacao']} → testar após restaurar"
    obs = ""
    if p["decisao"] == "MANTER_ANTERIOR":
        prop_full, _ = completa(p["pt_final_proposto"], e.jp, [("anterior", ant)])
        obs = (f"TAMBÉM DIVERGENTE: a PROPOSTA_FINAL_43 decide MANTER_ANTERIOR («{prop_full}»); a reavaliação/integração "
               "escolheu a V4. A restauração devolve o texto integrado completo (V4); a escolha entre os dois continua pendente (D02)")
    trunc.append([p["n"], k[0], k[1], e.speaker_jp or "narração", e.jp, ant, v4, p["pt_final_proposto"], REAF[k]["traducao_final_proposta"],
                  e.pt, iso_txt, f"{iso_cx} caixa(s) na ISO; {iso_bloco}", perdido_ini, perdido_fim, v4,
                  " = ".join(fontes) + f" (sha256 V4 {SHA_FONTES['V4'][:12]}…)",
                  "SIM: o texto truncado é trecho literal do texto completo da V4",
                  "TABELA_APROVACAO_43 (08/11 14:00) mostrou só o trecho alterado, com '...', nas colunas pt_anterior e pt_v4; "
                  "a proposta e a reavaliação copiaram esse trecho como se fosse a fala inteira, e a integração o gravou nas cenas",
                  " → ".join(a.split(" — ")[0].split(" (")[0] for a in ARQS_EXCERTO),
                  f"{nb} caixa(s), maior linha {lw:.0f}u (limite 480)" + (" — a ISO perdeu a caixa de continuação" if nb > iso_cx else ""),
                  tv, obs])
    restaura[k] = v4
write("TRUNCAMENTOS_CONFIRMADOS.tsv",
      ["n", "cena", "idx", "locutor", "jp", "pt_anterior_completo (TRABALHO_07NOV)", "pt_v4_completo (arquivo V4)",
       "texto_na_PROPOSTA_FINAL_43", "texto_na_reavaliacao_critica", "texto_na_cena_oficial", "texto_no_RES.DAT_da_ISO_V4",
       "caixas_na_ISO", "texto_perdido_no_inicio", "texto_perdido_no_fim", "texto_recuperado", "fonte_verificavel",
       "prova_de_que_e_trecho", "causa", "propagacao", "apos_restauracao", "validacao_visual", "observacao"], trunc)

# ---------------------------------------------------------------- 2. DIVERGENCIAS_43
div = []
cat43 = collections.Counter()
for k, p in sorted(PROP.items(), key=lambda x: int(x[1]["n"])):
    e = CENAS[k[0]][k[1]]
    ant, v4 = TRAB[k]["pt-br"], V4[k]["pt-br"]
    pf, pfonte = completa(p["pt_final_proposto"], e.jp, [("V4", v4)] if p["decisao"] == "MANTER_V4" else [("anterior", ant), ("V4", v4)])
    rf, rfonte = completa(REAF[k]["traducao_final_proposta"], e.jp, [("V4", v4), ("anterior", ant)])
    cena_full = restaura.get(k, e.pt)
    trunc_k = k in restaura
    if pf == rf:
        cat = "TRUNCADA (proposta = reavaliação)" if trunc_k else "IGUAL (proposta = texto integrado)"
        recom = pf
        rec_estado = "RECOMENDADA (sem divergência; texto completo)"
    else:
        cat = "TRUNCADA E DIVERGENTE" if trunc_k else "DIVERGENTE"
        recom = ""
        rec_estado = "DECISÃO EDITORIAL PENDENTE — opção A = proposta; opção B = reavaliação/integrada (ambas completas)"
    cat43[cat] += 1
    iso_txt, iso_cx, _ = ISO43[k]
    iso_igual = ISOJ[f"{k[0]}@{k[1]}"]["ok"] or re.sub(r"｛\d+：|｝|\s", "", ISOJ[f"{k[0]}@{k[1]}"]["emit"]) == re.sub(r"｛\d+：|｝|\s", "", ISOJ[f"{k[0]}@{k[1]}"]["exp"])
    t = TES[k]
    if t["status_visual"] == "APROVADO_VISUALMENTE":
        tv = "INVALIDADO (confirmou texto truncado) — retestar" if trunc_k else (
            "VÁLIDO só como verificação técnica (renderização do texto integrado); não é aprovação linguística"
            + ("; se a decisão for pela proposta, retestar" if cat == "DIVERGENTE" else ""))
    else:
        tv = "NÃO TESTADO — testar depois da restauração/decisão"
    obs = []
    if "lolicon" in (v4 + e.pt).lower():
        obs.append("forma de 'lolicon' = decisão do Mike (D01); nenhuma preferência registrada em documento")
    if p["decisao"] == "TERCEIRA_VERSÃO":
        obs.append("a 3ª versão da proposta nunca esteve em cena nem foi testada")
    div.append([p["n"], k[0], k[1], e.speaker_jp or "narração", e.jp, ant, v4,
                p["decisao"], p["classificacao"], p["pt_final_proposto"], pf, "SIM" if excerto(p["pt_final_proposto"], e.jp) else "NÃO",
                REA[k]["classificacao"], REA[k]["confianca"], REAF[k]["traducao_final_proposta"], rf,
                "SIM" if excerto(REAF[k]["traducao_final_proposta"], e.jp) else "NÃO",
                PAR[k].get("parecer_independente", ""), e.pt, iso_txt, "SIM" if iso_igual else "NÃO", iso_cx,
                f"{t['status_visual']} / {t['status_navegacao']}", tv, cat, recom, rec_estado,
                p["justificativa_decisao"], REA[k]["justificativa_critica"], " | ".join(obs)])
write("DIVERGENCIAS_43.tsv",
      ["n", "cena", "idx", "locutor", "jp", "1_texto_anterior (TRABALHO_07NOV)", "2_V4_original (arquivo V4)",
       "3_proposta_decisao", "3_proposta_classificacao", "3_proposta_texto_registrado", "3_proposta_texto_completo",
       "3_registro_resumido", "4_reavaliacao_classificacao", "4_reavaliacao_confianca", "4_reavaliacao_texto_registrado",
       "4_reavaliacao_texto_completo", "4_registro_resumido", "parecer_independente_08nov", "5_texto_na_cena_oficial",
       "5_texto_no_RES.DAT_ISO_V4", "5_ISO_igual_a_cena", "5_caixas_ISO", "teste_visual_fase7", "validade_do_teste",
       "categoria", "6_versao_integra_recomendada", "6_estado", "fundamentacao_proposta", "fundamentacao_reavaliacao", "observacao"], div)

# ---------------------------------------------------------------- 3. COPIA_RESTAURADA_2610 (bytes da TRABALHO preservados)
raw = F["TRAB"].read_bytes().decode("utf-8").split("\n")
hdr = raw[0].split("\t")
ipt, ic, ii = hdr.index("pt-br"), hdr.index("cena"), hdr.index("idx")
with open(F["TRAB"], encoding="utf-8", newline="") as f:
    parsed = list(csv.reader(f, delimiter="\t"))
modo_linha = {}
novo = list(raw)
alt = []
for i, line in enumerate(raw[1:], 1):
    if not line:
        continue
    row = next(csv.reader([line], delimiter="\t"))
    k = (row[ic], int(row[ii]))
    if k not in PROP:
        continue
    e = CENAS[k[0]][k[1]]
    alvo = restaura.get(k, e.pt)
    assert "\t" not in alvo and "\n" not in alvo and not alvo.startswith('"')
    c = line.split("\t")
    if c == row:                       # linha sem escape CSV: troca só o campo pt-br
        c[ipt] = alvo
        novo[i] = "\t".join(c)
        modo_linha[k] = "campo trocado (linha sem escape)"
    else:                              # linha com escape: regrava a linha no dialeto csv e confere
        row[ipt] = alvo
        b = io.StringIO()
        csv.writer(b, delimiter="\t", lineterminator="").writerow(row)
        novo[i] = b.getvalue()
        modo_linha[k] = "linha regravada pelo csv (tinha escape)"
    assert next(csv.reader([novo[i]], delimiter="\t")) == [x if j != ipt else alvo for j, x in enumerate(next(csv.reader([line], delimiter="\t")))]
    d = next(x for x in div if (x[1], x[2]) == k)
    alt.append([PROP[k]["n"], k[0], k[1], TRAB[k]["pt-br"], alvo,
                "RESTAURADO (texto completo da V4; a cena tem só um trecho)" if k in restaura else "TEXTO INTEGRADO NAS CENAS (08/11), sem mudança",
                d[24] + " | " + modo_linha[k], "decisão D02 pendente: o texto da cópia é o integrado, não uma escolha" if "DIVERGENTE" in d[24] else ""])
(OUT / "COPIA_RESTAURADA_2610.tsv").write_bytes("\n".join(novo).encode("utf-8"))
write("COPIA_RESTAURADA_2610_ALTERACOES.tsv",
      ["n", "cena", "idx", "pt_TRABALHO_07NOV", "pt_na_copia_restaurada", "origem", "categoria_43", "observacao"], alt)

# conferência da cópia
cop = load(OUT / "COPIA_RESTAURADA_2610.tsv")
with open(OUT / "COPIA_RESTAURADA_2610.tsv", encoding="utf-8", newline="") as f:
    ordem = [(r["cena"], int(r["idx"])) for r in csv.DictReader(f, delimiter="\t")]
chk = {
    "linhas": len(ordem), "chaves_unicas": len(set(ordem)),
    "ordem_igual_TRABALHO": ordem == list(TRAB),
    "cabecalho_igual": (OUT / "COPIA_RESTAURADA_2610.tsv").read_text(encoding="utf-8").split("\n")[0] == raw[0],
    "campos_nao_pt_identicos": all(cop[k][c] == TRAB[k][c] for k in TRAB for c in TRAB[k] if c != "pt-br"),
    "pt_diferente_de_TRABALHO": sum(cop[k]["pt-br"] != TRAB[k]["pt-br"] for k in TRAB),
    "pt_diferente_fora_das_43": sum(cop[k]["pt-br"] != TRAB[k]["pt-br"] for k in TRAB if k not in PROP),
    "linhas_brutas_identicas": sum(1 for a, b in zip(raw[1:], novo[1:]) if a == b and a),
    "linhas_brutas_alteradas_fora_das_43": sum(1 for a, b in zip(raw[1:], novo[1:]) if a != b and next(csv.reader([a], delimiter="\t")) and (next(csv.reader([a], delimiter="\t"))[ic], int(next(csv.reader([a], delimiter="\t"))[ii])) not in PROP),
    "modo_de_gravacao_das_43": dict(collections.Counter(modo_linha.values())),
    "43_iguais_a_cena_exceto_restauradas": all(cop[k]["pt-br"] == CENAS[k[0]][k[1]].pt for k in PROP if k not in restaura),
    "restauradas_iguais_a_V4": all(cop[k]["pt-br"] == V4[k]["pt-br"] for k in restaura),
    "nenhum_pt_comeca_com_..._sem_base": [f"{k[0]}@{k[1]}" for k in TRAB if excerto(cop[k]["pt-br"], cop[k]["jp"])],
    "codigos_escala_presenca_igual_ao_JP": sum(bool(re.search(r"｛\d+：", cop[k]["jp"])) != bool(re.search(r"｛\d+：", cop[k]["pt-br"])) for k in TRAB),
    "codigos_escala_balanceados": sum(cop[k]["pt-br"].count("｛") != cop[k]["pt-br"].count("｝") for k in TRAB),
    "marcadores_circulados_iguais_ao_JP": sum(len(re.findall(r"[①-⑳]", cop[k]["jp"])) != len(re.findall(r"[①-⑳]", cop[k]["pt-br"])) for k in TRAB),
    "pt_vazio": sum(not cop[k]["pt-br"].strip() for k in TRAB),
    "sha256_copia": sha(OUT / "COPIA_RESTAURADA_2610.tsv"),
}
json.dump(chk, open(OUT / "COPIA_RESTAURADA_2610_VERIFICACAO.json", "w"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- 4. COBERTURA_REVISAO_JP_PT
JPW = re.compile(r"[぀-ヿ一-鿿々ー]{2,}")
REM = re.compile(r"(?:Idêntico|Duplicata|Variante|idêntico|duplicata|variante|Idem)[^@]*?(?:(\d{4}[A-Z])\s*)?@\s*(\d+)")


def evid(k, just):
    e = CENAS[k[0]][k[1]]
    toks = JPW.findall(just)
    if toks and any(t in e.jp for t in toks):
        return "ESPECIFICA"
    m = REM.search(just)
    if m:
        c2 = k[0] if not m.group(1) else re.sub(r"\d{4}[A-Z]$", m.group(1), k[0])
        e2 = CENAS.get(c2, {}).get(int(m.group(2)))
        return "REMISSIVA_VERIFICADA" if e2 is not None and e2.jp == e.jp else "REMISSIVA_FALHA"
    if "Revisão manual complementar" in just or len(just) < 45:
        return "GENERICA"
    return "DESCRITIVA"


cob = []
cnt = collections.Counter()
for conj, base, cl in (("303 novas", R303, C46), ("6 antigas", R6, C6)):
    for k in sorted(base):
        e = CENAS[k[0]][k[1]]
        c = cl[k]
        ev = evid(k, c["justificativa"])
        passes = [f"Claude Opus 4.6 (07/11): {c['resultado']} — evidência {ev}"]
        if k in D52:
            passes.append(f"V2 (07/11): {D52[k]['classificacao']}")
        if k in PROP:
            passes += ["parecer independente (08/11)", f"reavaliação crítica (08/11): {REA[k]['classificacao']}",
                       f"proposta final (08/11): {PROP[k]['decisao']}"]
        if conj == "6 antigas":
            s = SEM.get(k, [])
            passes.insert(0, "REVISAO_SEMANTICA: " + ", ".join(f"linha {i} = {r['resultado']}" for i, r in s))
        if k in PROP:
            nivel = "N3"
        elif k in D52:
            nivel = "N2"
        elif ev in ("ESPECIFICA", "REMISSIVA_VERIFICADA", "DESCRITIVA"):
            nivel = "N1"
        else:
            nivel = "N0"
        sentido = ("FEITA POR IA, com evidência individual" if nivel != "N0" else "DECLARADA POR IA, SEM EVIDÊNCIA INDIVIDUAL — tratar como não feita")
        tec = R303.get(k, R6.get(k, {})).get("verificacao_tecnica", "")
        if k in PROP:
            t = TES[k]
            vis = (f"Fase 6 (conteúdo na ISO) OK; Fase 7: {t['status_visual']}"
                   + (" → INVALIDADO (texto truncado)" if k in restaura and t["status_visual"] == "APROVADO_VISUALMENTE" else ""))
        else:
            vis = "não está na ISO (só no consolidado)" if conj == "303 novas" else "na ISO desde antes de 04/11; sem teste visual específico"
        auto = ("verificações objetivas por script (09/11, AUDITORIA_LINGUISTICA_09NOV): " +
                ("TRUNCADA" if k in restaura else "sem truncamento") + "; códigos/marcadores/glifos OK (07/11)")
        cnt[(conj, nivel)] += 1
        cob.append([k[0], k[1], conj, R303.get(k, {}).get("origem", "cena (438)"),
                    "cena + ISO V4" if CENAS[k[0]][k[1]].pt else "só consolidado (no jogo aparece em JP)",
                    PROP[k]["n"] if k in PROP else "", auto, " → ".join(passes), ev, nivel, sentido,
                    f"{tec} | {vis}" if tec else vis, "NÃO", "revisor humano especializado (japonês)", e.jp, CENAS[k[0]][k[1]].pt or TRAB[k]["pt-br"]])
write("COBERTURA_REVISAO_JP_PT.tsv",
      ["cena", "idx", "conjunto", "origem_traducao", "onde_esta", "n_43", "revisao_automatizada (scripts)",
       "revisao_linguistica_documentada (IA)", "evidencia_individual", "nivel", "analise_de_sentido",
       "verificacao_tecnica (códigos, largura, ISO, PPSSPP)", "aprovacao_humana", "pendencia", "jp", "pt_atual"], cob)

# 438 — reconciliação
r438 = []
c438 = collections.Counter()
for k in sorted(F438):
    s = SEM.get(k, [])
    res = s[-1][1]["resultado"] if s else "SEM REGISTRO"
    nota = s[-1][1]["nota"].strip() if s else ""
    cf = C438[k]
    claude = C6[k]["resultado"] if k in C6 else ""
    if k in C6:
        sit = "Claude 4.6 (07/11) FIEL, com evidência individual"
    elif res == "OK-NOTA":
        sit = "IA (REVISAO_SEMANTICA) com nota individual"
    elif res == "OK":
        sit = "IA (REVISAO_SEMANTICA) veredito 'OK' sem justificativa individual"
    else:
        sit = res
    c438[sit] += 1
    r438.append([k[0], k[1], ", ".join(f"linha {i}: {r['resultado']} (lote {r['lote']})" for i, r in s), nota[:200],
                 cf["comparacao_semantica_realizada"], cf["estado_linguistico"], claude, sit, cf["aprovacao_final"]])
write("COBERTURA_438_RECONCILIACAO.tsv",
      ["cena", "idx", "REVISAO_SEMANTICA", "nota", "CONFERENCIA_438:comparacao_semantica_realizada",
       "CONFERENCIA_438:estado_linguistico", "Claude4.6_07nov", "situacao_real", "aprovacao_humana"], r438)

# ---------------------------------------------------------------- ocorrências da varredura de versões
occ = json.load(open(SCR / "rec/ocorrencias_versoes.json"))
rows = []
for o in occ:
    sinais = [x for x in o["sinais"] if o["antes"]]
    rows.append([o["de"], o["para"], o["cena"], o["idx"], "SIM" if o["documentada"] else "NÃO", "; ".join(sinais),
                 "preenchimento de célula vazia" if not o["antes"] else "alteração", o["antes"], o["depois"]])
write("OCORRENCIAS_VERSOES_2610.tsv", ["de", "para", "cena", "idx", "documentada", "sinais", "tipo", "pt_antes", "pt_depois"], rows)
iso_rows = [[k, v["kind"], "IGUAL" if v["ok"] else "IGUAL SEM OS CÓDIGOS ｛N：｝ (o construtor reabre a escala por linha)",
             v["caixas_extra"], v["exp"][:300], v["emit"][:300]]
            for k, v in ISOJ.items() if not v["ok"] or v["caixas_extra"]]
write("ISO_V4_x_CENAS_EXCECOES.tsv", ["cena@idx", "esperado", "comparacao", "caixas_de_continuacao", "texto_esperado", "texto_no_RES.DAT"], iso_rows)

json.dump({"pasta": str(OUT), "sha256_fontes": SHA_FONTES, "trunc": len(trunc), "cat43": cat43,
           "copia": chk, "cobertura": {f"{a}|{b}": v for (a, b), v in cnt.items()}, "c438": c438,
           "ocorrencias": collections.Counter(f"{o['de']}→{o['para']}" for o in occ)},
          open(OUT / "_resumo.json", "w"), ensure_ascii=False, indent=1)
print(OUT)
print("truncamentos", len(trunc), dict(cat43))
print(json.dumps(chk, ensure_ascii=False))
print(dict(cnt))
print(dict(c438))
