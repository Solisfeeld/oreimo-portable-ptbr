#!/usr/bin/env python3
"""Auditoria pré-integração do Disco 2 (2.610 traduções consolidadas + 438 integradas sinalizadas). SOMENTE LEITURA.

Não altera traduções, cenas, ISOs nem ferramentas. Grava apenas na pasta de saída (padrão
traducao/disco2/auditoria_pre_integracao/; --saida DIR para testes):
  OCORRENCIAS.tsv, CONFERENCIA_232.tsv, COBERTURA_AUDITORIA.tsv, CONFERENCIA_438.tsv, ESTATISTICAS.json
Relatório já existente na pasta de saída é copiado para <saída>/_anteriores/<data_hora>/ antes de ser regravado.

Quatro coisas separadas (07/11/2026):
  1. Validação técnica (fonte, caracteres, códigos, escala, caixas, quebras, largura, integridade): roda em TODAS as
     unidades, sempre, sem depender de classificação nenhuma.
  2. Revisão linguística: o estado vem SÓ dos registros individuais por (conjunto, cena, idx) — entradas, nunca
     gravadas por este script, lidas da pasta oficial:
       REVISAO_SEMANTICA.tsv  (cena, idx, conjunto, resultado OK/OK-NOTA/DIVERGENCIA/DUVIDA/FORA-ESCOPO, nota, …)
       REVISAO_FINAL_1122.tsv (cena, idx, resultado FIEL/ERRO CORRIGIDO/NÃO ANALISADA, revisada_jp_pt, …)
     Sem registro = revisão NÃO COMPROVADA. Registros discordantes = CONFLITO (não se escolhe um em silêncio).
  3. Registros históricos (motivos "depende de tradução humana: …" de humana/pendentes.tsv, origem Claude2/Codex/
     externa232, gatilhos por regex das 438): só metadado de rastreabilidade e sinal para NÃO reproduzir texto em
     evidências. Não decidem estado linguístico, não sobrescrevem registro individual e não tiram ninguém dos lotes.
  4. Aprovação: só por registro explícito em APROVACOES.tsv (opcional; nunca criado por este script; colunas cena,
     idx, conjunto, pt, estado=APROVADA, aprovado_por, data; vale só se `pt` = texto auditado). Sem ele: NÃO APROVADA.

Texto auditado: --consolidado final (padrão; humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_FINAL.tsv) ou revisao_final
(cópia de trabalho …_REVISAO_FINAL.tsv, com as correções da revisão das 1.122) ou trabalho (…_TRABALHO_07NOV.tsv =
REVISAO_FINAL + CORRECOES_TRABALHO_07NOV.tsv, gerada por gerar_copia_trabalho_d2.py). A outra versão também é conferida
tecnicamente quando difere, e os relatórios dizem qual texto foi auditado. As 438 são auditadas pelo PT da cena.

Regras técnicas = as do próprio projeto (construir.layout, quebra.auditar, humana_disco2._conferir, verificar.py),
reutilizadas sem modificação. Nas unidades com registro individual NÃO ANALISADA/FORA-ESCOPO (o revisor deixou a
fala para o revisor humano de japonês) a evidência é só técnica (contagens, larguras, rótulos), sem reproduzir texto.
Não há filtro por palavras-chave (removidos RESTRITO e GATILHO_RESTRITO em 07/11/2026).

Uso: python3 ferramentas/auditoria_pre_integracao_d2.py [--saida DIR] [--consolidado final|revisao_final|trabalho]
                                                       [--lotes DIR_VAZIA] [--tam N]
"""
import argparse
import collections
import glob
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402
import construir  # noqa: E402
import quebra  # noqa: E402
import humana_disco2 as hd  # noqa: E402
from oreimo_core.fontmap import ADVANCE  # noqa: E402

H = ROOT / "traducao" / "disco2" / "humana"
CENAS = ROOT / "traducao" / "disco2" / "cenas"
OUT = ROOT / "traducao" / "disco2" / "auditoria_pre_integracao"   # pasta oficial (entradas de revisão ficam aqui)
FINAL = H / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_FINAL.tsv"
COPIA = H / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_FINAL.tsv"   # cópia de trabalho com as 8 correções da revisão 1122
# (07/11) 2ª cópia de trabalho = REVISAO_FINAL + correções de CORRECOES_TRABALHO_07NOV.tsv (gerar_copia_trabalho_d2.py)
TRAB = H / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv"
# motivo HISTÓRICO = observacoes "depende de tradução humana: …" (motivo da reserva, anterior à tradução).
# Só metadado/sinal de redação; não é estado de revisão. (censurados.tsv sumiu em 07/11 14:26, fora desta auditoria)
CENS = H / "pendentes.tsv"
AUD438 = H / "auditoria_fidelidade_revisao.tsv"
AUD438_G = H / "auditoria_fidelidade.tsv"
FRES = ROOT / "AS 232 FALAS" / "TRADUCAO_FINAL_COM_FRESCURA_ptbr.tsv"
XLSX = ROOT / "AS 232 FALAS" / "Traducao_PT-BR_REVISADA_com_cena_idx.xlsx"
# humana/ORIGEM_TRADUCOES_232.tsv (saída de consolidar_232_disco2.py) foi EXCLUÍDO de propósito pelo Mike (07/11).
# Não é mais lido: dele a auditoria só usava pt_revisada_xlsx e versoes_alternativas, que são derivados aqui, com a
# mesma regra do consolidador, das fontes preservadas (XLSX e FRES) — ver relacao_excel_frescura().
SEM = OUT / "REVISAO_SEMANTICA.tsv"
REVF = OUT / "REVISAO_FINAL_1122.tsv"
CORR1122 = OUT / "CORRECOES_REVISAO_1122.tsv"
CORRT = OUT / "CORRECOES_TRABALHO_07NOV.tsv"   # cena, idx, pt_anterior, pt_novo, tipo, justificativa, decisao
APROV = OUT / "APROVACOES.tsv"
COLS = ["cena", "idx", "jp", "en", "es", "pt-br", "falante", "ouvinte", "contexto", "codigos"]

OK_EXTRA = set("＿¶")                      # verificar.py
KW = re.compile(r"【([^】]*)】")             # verificar.py
ESC = re.compile(r"｛(\d+)：([^｛｝]*)｝")
JAP = re.compile(r"[぀-ヿ㐀-䶿一-鿿ｦ-ﾟ]")
MEIA_LARGURA = re.compile(r"[｡-ﾟ]")
FIM_PAUSA = re.compile(r"""[.!?…—~♪」』")\]]$""")
# (07/11/2026) RESTRITO (regex sobre os motivos históricos de pendentes.tsv) e GATILHO_RESTRITO (regex sobre palavras
# do JP das 438) foram REMOVIDOS: nenhuma palavra-chave separa, exclui, bloqueia ou classifica unidades.

GRAVES = ("CURTA", "PREP", "EXPR")          # humana_disco2.integrar: bloqueiam
import eboot_pt  # noqa: E402  (só as constantes)
# katakana de meia largura que o EBOOT PT remapeia para acentos (byte cp932 0xA1.. = U+FF61..); ﾉ ｼ ﾟ ･ ficaram de fora
# de propósito, por causa dos emoticons do PT (comentário de 25/10 em eboot_pt.py)
REMAPEADOS = {chr(0xFF61 + c - 0xA1) for c in eboot_pt.CODIGOS}
EMOTICON = re.compile(r"[(（][^()（）]{1,12}[)）]|ヽ\(|\)ﾉ|＼\(")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tsv_bruto(p):
    raw = Path(p).read_bytes()
    txt = raw.decode("utf-8")
    ls = txt.split("\n")
    assert ls[-1] == ""
    cab = ls[0].split("\t")
    rows = [l.split("\t") for l in ls[1:-1]]
    assert all(len(r) == len(cab) for r in rows), p
    assert ("\n".join(["\t".join(cab)] + ["\t".join(r) for r in rows]) + "\n").encode("utf-8") == raw
    return cab, rows


def dict_bruto(p):
    cab, rows = tsv_bruto(p)
    return [dict(zip(cab, r)) for r in rows]


def des_csv(c):
    if len(c) >= 2 and c[0] == c[-1] == '"':
        import csv
        return next(csv.reader([c], delimiter="\t"))[0]
    return c


GENERICOS = {"Irmãzinha", "Enfermeira", "Cliente", "Aluna", "Aluno", "Segurança", "Maid", "Otaku", "Vovô",
             "Presidente", "Funcionário", "Turista", "Vovó", "Atendente", "Todos", "Comentarista", "Mulher", "Mordomo",
             "Pestinha", "Fotógrafo", "Garota", "Fairy", "Fate", "Rock"}


def nomes():
    """Só nomes próprios de personagem (rótulos genéricos de falante como 二人/店員 ficam de fora) + formas usuais."""
    n = construir.load_names(disco="2")
    out = {j: p for j, p in n.items() if j and p and "＆" not in j and " " not in p and p[:1].isupper()
           and p not in GENERICOS and not re.search(r"[？?ＡＢ１２A-Z]$", j)}
    out.update({"ルリ": "Ruri", "高坂": "Kousaka", "ひなた": "Hinata", "たまき": "Tamaki", "きょうすけ": "Kyousuke"})
    return out


# ---------------------------------------------------------------- conferência de uma unidade
def auditar_unidade(e, pt, restrito, nm, nm_rev):
    """→ (ocorrências [(categoria, gravidade, descrição, evidência, sugestão, confiança)], info de layout)."""
    oc = []
    jp = e.jp

    def add(cat, grav, desc, evid="", sug="", conf="alta"):
        if restrito:  # sem reproduzir texto: tira trechos entre aspas simples/duplas
            evid = re.sub(r"'[^']*'", "'…'", evid)
            evid = re.sub(r"→ .*$", "", evid)
        oc.append((cat, grav, desc, evid, sug, conf))

    speech = e.type == 100 and e.speaker_jp is not None
    # ---- falante / 「」
    if "「" in pt or "」" in pt:
        add("falante/「」", "BLOQUEANTE", "PT contém 「」: o construtor já monta Nome「texto」 → prefixo/aspas duplicados",
            f"「 {pt.count('「')} × 」 {pt.count('」')}", "tirar nome e 「」, deixar só o texto da fala")
    for jn, pn in nm.items():
        if re.match(re.escape(pn) + r"\s*[「:：]", pt):
            add("falante/prefixo", "BLOQUEANTE", f"PT começa com o nome '{pn}' + separador (prefixo de falante)",
                "", "tirar o prefixo; o nome vem do bloco JP")
    # ---- glifos / caracteres
    sem_cmd = re.sub(r"｛\d+：|｝", "", pt)
    fora = sorted({c for c in sem_cmd if c not in ADVANCE and c not in OK_EXTRA})
    if fora:
        add("caracteres", "BLOQUEANTE", "glifos fora da fonte do jogo", " ".join(f"U+{ord(c):04X}" for c in fora))
    if "“" in pt or "”" in pt:
        add("caracteres", "ALTA", "aspas tipográficas “ ” (largura cheia; verificar.py exige \"\")", "", "trocar por \"\"")
    remap = {c for c in MEIA_LARGURA.findall(pt) if c in REMAPEADOS}
    if remap:
        add("caracteres", "ALTA", "katakana de meia largura que o EBOOT PT remapeia para letra acentuada (eboot_pt.CODIGOS)",
            " ".join(sorted(f"U+{ord(c):04X}" for c in remap)))
    resto = KW.sub("", pt)
    jap = JAP.findall(resto)
    if jap:
        if all(c in jp for c in jap) and EMOTICON.search(pt):
            add("caracteres", "INFO", "emoticon copiado do JP (caracteres japoneses/de meia largura fora do remapeamento)",
                f"{len(jap)} caractere(s)", "", "alta")
        else:
            add("nao_traduzido", "ALTA", "caracteres japoneses no PT (fora de 【】)", f"{len(jap)} caractere(s)",
                "conferir se é intencional; senão traduzir", "media")
    if "　" in pt:
        tokens = [t for t in pt.split(" ") if "　" in t]
        if all(t in jp for t in tokens) and EMOTICON.search(pt):
            add("caracteres", "INFO", "U+3000 dentro de emoticon idêntico ao do JP (token curto; não afeta a quebra)",
                "", "", "alta")
        else:
            add("caracteres", "ALTA", "espaço ideográfico U+3000 no PT: a quebra (split por espaço) não o separa", "",
                "trocar por espaço comum")
    # ---- pontuação (convenção das 16.376 integradas)
    if "…" in pt:
        add("pontuacao", "BAIXA", "'…' (U+2026) no PT; as 16.376 integradas usam sempre '...'",
            f"{pt.count('…')} ocorrência(s)", "trocar … por ... (sem mudar o número de pausas)", "alta")
    if "――" in pt or "──" in pt:
        add("pontuacao", "BAIXA", "travessão duplo japonês (――/──) no PT; as integradas usam '—'", "", "", "media")
    if "『" in pt or "』" in pt:
        add("pontuacao", "BAIXA", "『』 no PT; as integradas usam aspas \"\"", "", "", "media")
    if pt != pt.strip() or "  " in pt:
        add("pontuacao", "BAIXA", "espaço no início/fim ou espaço duplo", "", "normalizar espaços", "alta")
    if re.search(r" [,.!?;:](?![.])", pt):
        add("pontuacao", "BAIXA", "espaço antes de pontuação", "", "", "media")
    if pt.count('"') % 2:
        add("pontuacao", "BAIXA", "número ímpar de aspas \"", f"{pt.count(chr(34))} aspas", "", "media")
    if pt.count("(") != pt.count(")"):
        add("pontuacao", "BAIXA", "parênteses desbalanceados", "", "", "media")
    # ---- marcadores
    for c in "①♪":
        if c in jp and c not in pt:
            add("codigos", "BLOQUEANTE", f"{c} do JP ausente no PT (regra do _conferir)", f"JP {jp.count(c)} × PT 0")
        elif jp.count(c) != pt.count(c):
            add("codigos", "BAIXA", f"quantidade de {c} difere", f"JP {jp.count(c)} × PT {pt.count(c)}", "", "media")
    if len(KW.findall(jp)) != len(KW.findall(pt)) or pt.count("【") != pt.count("】"):
        add("codigos", "ALTA", "【】: quantidade difere do JP (verificar.py)", f"JP {len(KW.findall(jp))} × PT {len(KW.findall(pt))}")
    if "《" in pt or "》" in pt:
        add("codigos", "ALTA", "marcação de rubi 《》 no PT (verificar.py)")
    # ---- escala ｛N：texto｝
    jb, pb = ESC.findall(jp), ESC.findall(pt)
    malf = ESC.sub("", pt)
    if "｛" in malf or "｝" in malf:
        add("escala", "BLOQUEANTE", "comando de escala malformado no PT (｛｝ sem ｛N：texto｝)")
    if jb or pb:
        nj, np_ = [n for n, _ in jb], [n for n, _ in pb]
        falt = [n for n in set(nj) if np_.count(n) < nj.count(n)]
        if set(nj) != set(np_):
            add("escala", "BLOQUEANTE", "conjunto de escalas N difere do JP (verificar.py/_conferir)",
                f"JP {sorted(set(nj))} × PT {sorted(set(np_))}")
        elif nj != np_:
            g = "ALTA" if falt or len(nj) != len(np_) else "MEDIA"
            add("escala", g, "sequência de blocos ｛N：｝ difere do JP (as 281 integradas preservam a sequência)",
                f"JP {len(nj)} blocos {'-'.join(nj)} × PT {len(np_)} blocos {'-'.join(np_)}",
                "conferir no PPSSPP; manter a mesma sequência se o efeito depender dela", "media")
        vaz = [n for n, t in pb if not t.strip()]
        if vaz:
            add("escala", "ALTA", "bloco ｛N：｝ vazio no PT", f"{len(vaz)} bloco(s)")
        jbl = [n for n, t in pb if JAP.search(t)]
        if jbl:
            add("escala", "MEDIA", "texto japonês dentro de bloco ｛N：｝ no PT", f"{len(jbl)} bloco(s)", "", "media")
        fora_j = ESC.sub("", jp).replace("＿", "").strip(" 　")
        fora_p = ESC.sub("", pt).replace("＿", "").strip()
        if not fora_j and re.search(r"\w", fora_p):
            add("escala", "MEDIA", "no JP todo o texto está em escala; no PT há texto fora dos blocos", "", "", "media")
        if fora_j and not fora_p and jb:
            add("escala", "MEDIA", "no JP há texto fora da escala; no PT tudo ficou dentro de blocos", "", "", "media")
        # efeito por caractere (≥3 blocos encostados)
        if re.search(r"(｛\d+：[^｛｝]{1,3}｝){3,}", jp):
            add("escala", "INFO", "efeito por caractere/sílaba (≥3 blocos encostados no JP): conferir animação",
                f"JP {len(nj)} blocos × PT {len(np_)}", "teste visual no PPSSPP", "media")
        add("teste_visual", "INFO", "unidade com escala ｛N：｝: conferir no PPSSPP (tamanho, quebra e efeito)",
            f"{len(pb)} bloco(s) no PT", "teste visual")
    # ---- ¶
    if "¶" in pt:
        if e.type != 100:
            add("caixa/¶", "BLOQUEANTE", "¶ em título/aviso: o construtor não divide caixas nesses blocos")
        else:
            sem_p = pt.replace("¶", " ").replace("  ", " ")
            b_com = construir.layout(pt, speech)
            b_sem = construir.layout(sem_p, speech)
            s_sem = [x.split("(")[0] for x in quebra.auditar(b_sem, construir._LAYOUT.n_lines(sem_p.split(), speech)
                                                             if "＿" not in sem_p else 0)]
            justif = len(b_com) <= len(b_sem) and bool(s_sem)
            add("caixa/¶", "BAIXA" if justif else "MEDIA",
                "¶ no PT força caixa nova (não existe no JP; as integradas não usam)"
                + (" — tecnicamente justificado" if justif else ""),
                f"com ¶: {len(b_com)} caixa(s); sem ¶: {len(b_sem)} caixa(s), sinais: {', '.join(s_sem) or 'nenhum'}",
                "manter e conferir no PPSSPP" if justif else "justificar ou remover", "media")
    # ---- layout real
    info = dict(caixas=1, linhas=1, larg_max=0, sinais=[], caixas_auto=None, sinais_auto=None)
    if e.type == 100:
        boxes = construir.layout(pt, speech)
        g = construir._LAYOUT.n_lines(pt.split(), speech) if "¶" not in pt and "＿" not in pt else 0
        sig = quebra.auditar(boxes, g)
        larg = max(construir.width(ln, speech) for b in boxes for ln in b)
        info.update(caixas=len(boxes), linhas=sum(len(b) for b in boxes), larg_max=larg, sinais=sig)
        # 480 = alvo da quebra; até 484 = área segura (MAX_UMA_LINHA, decisão de 31/10) → normal.
        # >484 só acontece com ｛N：｝ (N>100): o layout mede cada palavra com o próprio comando (espaços a 100%) e
        # _juntar_escala põe os espaços dentro do comando (a N%) → a linha final fica mais larga que a medida.
        if larg > 512:
            add("largura", "BLOQUEANTE", "linha mais larga que a caixa (512; o EN nunca passa de 513)", f"{larg} unidades")
        elif larg > construir.MAX_UMA_LINHA:
            medida = max(construir.width(ln, speech) for b in construir._LAYOUT.layout(
                construir._escala_por_palavra(pt), speech) for ln in b) if "｛" in pt else larg
            add("largura", "MEDIA", "linha passa da área segura (484) — pode encostar na 1ª estrelinha (x≈426)",
                f"{larg} unidades na linha final; {medida} na medida usada pelo layout"
                + (" (diferença: espaços dentro de ｛N：｝ reagrupados por _juntar_escala)" if medida != larg else ""),
                "teste visual no PPSSPP; se encostar, corrigir a medida no construir.py (ferramenta compartilhada: "
                "pedir autorização)", "alta")
        for s in sig:
            rot = s.split("(")[0]
            grav = "ALTA" if rot in GRAVES else "MEDIA"
            add("caixa", grav, f"divisão de caixa: {rot}" + (" (bloqueia no integrar)" if grav == "ALTA" else ""),
                s, "reformular fielmente ou reposicionar a quebra; não cortar conteúdo", "alta")
        if "＿" in pt:
            auto = pt.replace("＿", " ").replace("  ", " ")
            b2 = construir.layout(auto, speech)
            g2 = construir._LAYOUT.n_lines(auto.split(), speech) if "¶" not in auto else 0
            info.update(caixas_auto=len(b2), sinais_auto=quebra.auditar(b2, g2))
    else:
        w = construir.width(pt.replace("＿", ""), False)
        partes = pt.split("＿")
        wl = max(construir.width(p, False) for p in partes)
        info.update(larg_max=wl)
        if e.type == 700 and "＿" not in pt and w > construir.TITULO_MAX:
            add("titulo", "INFO", "título longo: o construtor quebra automaticamente em 2 linhas (Histórico)",
                f"{w} > {construir.TITULO_MAX}")
        if e.type == 302 and wl > construir.MAX_WIDTH:
            add("largura", "ALTA", "aviso (bloco 302) mais largo que 480 e sem quebra automática no construtor",
                f"{wl} unidades")
    # ---- ＿
    jn, pn = jp.count("＿"), pt.count("＿")
    if pn:
        if pt.startswith("＿") or pt.endswith("＿") or "＿＿" in pt or "＿ ＿" in pt:
            add("quebra/＿", "MEDIA", "＿ no início/fim ou duplo (linha vazia)", "", "", "alta")
        if pn > jn:
            add("quebra/＿", "MEDIA", "PT tem mais ＿ que o JP (quebra forçada acrescentada)", f"JP {jn} × PT {pn}",
                "", "media")
        dentro = any("＿" in t for _, t in pb)
        for m in re.finditer("＿", pt):
            antes = pt[:m.start()].rstrip()
            depois = pt[m.end():].lstrip()
            fronteira = (FIM_PAUSA.search(antes) or antes.endswith("｝") or depois.startswith(("｛", "...", "—", "…")))
            if not fronteira and not dentro:
                ok_auto = info["caixas_auto"] is not None and info["caixas_auto"] <= info["caixas"] and \
                    len(info["sinais_auto"] or []) <= len(info["sinais"])
                add("quebra/＿", "MEDIA", "＿ no meio da frase (posição herdada do JP; quebra automática não usada)",
                    f"caixas com ＿ {info['caixas']} × automática {info['caixas_auto']}; sinais {len(info['sinais'])} × "
                    f"{len(info['sinais_auto'] or [])}",
                    "remover este ＿ e deixar a quebra automática" if ok_auto else "decidir no teste visual",
                    "media" if ok_auto else "baixa")
                break
        else:
            if info["caixas_auto"] is not None and info["caixas"] > info["caixas_auto"]:
                add("quebra/＿", "MEDIA", "os ＿ (em fronteira de frase) aumentam o nº de caixas",
                    f"com ＿ {info['caixas']} × automática {info['caixas_auto']}", "avaliar remover", "media")
            else:
                add("quebra/＿", "INFO", "＿ em fronteira de frase/pausa (mesmo uso das integradas que mantêm ＿)",
                    f"JP {jn} × PT {pn}", "", "media")
        if info["linhas"] > 3 and e.type == 100:
            add("quebra/＿", "MEDIA", "com ＿, a divisão em caixas é mecânica (a cada 3 linhas), sem a escolha por fim de frase",
                f"{info['linhas']} linhas, {info['caixas']} caixas", "conferir onde a caixa corta", "alta")
        if dentro:
            add("quebra/＿", "INFO", "＿ dentro de bloco ｛N：｝ (o construtor mantém o ＿ fora dos comandos por palavra)",
                "", "teste visual", "media")
    elif jn and re.search(r"｝\s*＿\s*｛", jp):
        add("quebra/＿", "BAIXA", "JP separa dois blocos de escala com ＿; o PT não mantém a separação em linhas",
            f"JP {jn} ＿", "verificar no PPSSPP se a separação visual faz falta (padrão das integradas: opcional)", "baixa")
    # ---- nomes no corpo do texto (sinal; não decide)
    for jn_, pn_ in nm.items():
        if jn_ in jp and pn_.lower() not in pt.lower() and not any(
                alt.lower() in pt.lower() for alt in nm_rev.get(pn_, ())):
            add("nomes", "BAIXA", f"nome do JP ({jn_} → {pn_}) não aparece no PT (pode ser pronome/vocativo omitido)",
                "", "conferir contra o JP", "baixa")
    jp_pt_nomes = {p.lower() for j, p in nm.items() if j in jp}
    for pn_ in sorted(set(nm.values())):
        if len(pn_) >= 4 and re.search(r"\b" + re.escape(pn_) + r"\b", pt) and pn_.lower() not in jp_pt_nomes:
            js = [j for j, p in nm.items() if p == pn_]
            if not any(j in jp for j in js):
                add("nomes", "BAIXA", f"nome '{pn_}' no PT sem forma correspondente no JP (sujeito explicitado?)",
                    "", "conferir: a regra é não acrescentar informação", "baixa")
    # ---- números
    dj = re.findall(r"\d+", jp.translate(str.maketrans("０１２３４５６７８９", "0123456789")))
    dj = [d for d in dj if not re.search(r"｛" + d + "：", jp)]
    dp = re.findall(r"\d+", ESC.sub(lambda m: m.group(2), pt))
    dj2 = re.findall(r"\d+", ESC.sub(lambda m: m.group(2), jp).translate(str.maketrans("０１２３４５６７８９", "0123456789")))
    if collections.Counter(dj2) != collections.Counter(dp):
        add("numeros", "BAIXA", "números em algarismos diferem JP × PT (pode estar por extenso)",
            f"JP {dj2} × PT {dp}", "", "baixa")
    # ---- proporção (sinal de omissão/acréscimo)
    lj = len(re.sub(r"[｛｝：\d＿\s…。、！？・―ー「」『』（）]", "", ESC.sub(lambda m: m.group(2), jp)))
    lp = len(re.sub(r"[\W\d_]", "", ESC.sub(lambda m: m.group(2), pt)))
    if lj >= 8 and (lp < 0.9 * lj or lp > 6.0 * lj):
        add("proporcao", "BAIXA", "proporção PT/JP atípica (sinal de possível omissão ou acréscimo)",
            f"letras PT {lp} / caracteres JP {lj} = {lp / lj:.2f}", "conferir contra o JP", "baixa")
    return oc, info


# ---------------------------------------------------------------- estado linguístico (só registros individuais)
# Resultado de cada arquivo de revisão → classe normalizada. Classe desconhecida = registro inválido (não conta).
MAPA_SEM = {"OK": "FIEL", "OK-NOTA": "FIEL_NOTA", "DIVERGENCIA": "DIVERGENCIA", "DUVIDA": "DUVIDA",
            "FORA-ESCOPO": "NAO_ANALISADA"}
MAPA_RF = {"FIEL": "FIEL", "ERRO CORRIGIDO": "CORRECAO", "NÃO ANALISADA": "NAO_ANALISADA"}
ANALISADAS = {"FIEL", "FIEL_NOTA", "DIVERGENCIA", "DUVIDA", "CORRECAO"}
ESTADOS = {  # código → (texto de verificacao_linguistica, revisão linguística concluída?)
    "REVISADA_FIEL": ("REVISADA JP×PT — fiel", True),
    "REVISADA_FIEL_NOTA": ("REVISADA JP×PT — fiel (com nota)", True),
    "CORRECAO_PENDENTE": ("REVISADA JP×PT — correção pendente de confirmação", False),
    "DUVIDA_PENDENTE": ("REVISADA JP×PT — dúvida pendente", False),
    "NAO_ANALISADA": ("NÃO ANALISADA (registro individual)", False),
    "SEM_REGISTRO": ("REVISÃO NÃO COMPROVADA (sem registro individual)", False),
    "CONFLITO": ("CONFLITO entre registros de revisão (decidir)", False),
    "REGISTRO_INVALIDO": ("REGISTRO DE REVISÃO NÃO RECONHECIDO (conferir)", False),
}
REVISAO_PENDENTE = {"NAO_ANALISADA", "SEM_REGISTRO", "CONFLITO", "REGISTRO_INVALIDO"}
LINGUISTICAS = {"semantica", "fora_do_escopo", "revisao_pendente", "conflito_revisao"}   # categorias não técnicas


def carregar_revisoes():
    """→ {(conjunto, cena, idx): [registro normalizado, na ordem SEM → RF (mais recente por último)]}, problemas.
    Só normaliza e guarda a linha de origem; não decide nada sozinho."""
    regs, prob = collections.defaultdict(list), []
    if SEM.exists():
        for n, r in enumerate(dict_bruto(SEM), 2):
            classe = MAPA_SEM.get(r["resultado"], "INVALIDO")
            if classe == "INVALIDO":
                prob.append(f"{SEM.name}:{n}: resultado não reconhecido {r['resultado']!r}")
            regs[(r.get("conjunto") or "2610", r["cena"], r["idx"])].append(dict(
                arquivo=SEM.name, linha=n, resultado=r["resultado"], classe=classe, nota=r.get("nota", ""),
                correcao=r.get("correcao_sugerida", ""), erro="",
                triagem=r["resultado"] == "FORA-ESCOPO",
                texto_ref="consolidado FINAL (presumido: lotes gerados dele; o registro não guarda o texto)"))
    if REVF.exists():
        cab, linhas = tsv_bruto(REVF)
        falt = {"cena", "idx", "resultado", "revisada_jp_pt"} - set(cab)
        if falt:
            raise SystemExit(f"{REVF}: colunas essenciais ausentes {sorted(falt)}")
        for c in ("erro_confirmado", "correcao_proposta", "observacoes"):
            if c not in cab:   # ex.: 07/11 15:40:54 o arquivo foi regravado por planilha sem `observacoes`
                prob.append(f"{REVF.name}: coluna {c!r} ausente (esquema atual: {', '.join(cab)}); tratada como vazia")
        for n, r in enumerate((dict(zip(cab, x)) for x in linhas), 2):
            classe = MAPA_RF.get(r["resultado"], "INVALIDO")
            if classe == "INVALIDO":
                prob.append(f"{REVF.name}:{n}: resultado não reconhecido {r['resultado']!r}")
            elif (r.get("revisada_jp_pt") == "SIM") != (classe in ANALISADAS):
                prob.append(f"{REVF.name}:{n}: resultado {r['resultado']!r} × revisada_jp_pt {r.get('revisada_jp_pt')!r}")
                classe = "INVALIDO"
            regs[("2610", r["cena"], r["idx"])].append(dict(
                arquivo=REVF.name, linha=n, resultado=r["resultado"], classe=classe,
                nota=des_csv(r.get("observacoes", "")),   # des_csv: escape "…""…" de planilha
                correcao=r.get("correcao_proposta", ""), erro=des_csv(r.get("erro_confirmado", "")),
                triagem=classe == "NAO_ANALISADA",   # o revisor registrou que não analisou (sem regex na nota)
                texto_ref="consolidado FINAL (= cópia REVISAO_FINAL fora das correções)" if classe != "CORRECAO" else
                "consolidado FINAL revisado; correção gravada só na cópia REVISAO_FINAL"))
    return regs, prob


def estado_de(regs):
    """Combina os registros individuais de uma unidade. Nada de histórico, origem ou regex aqui."""
    if not regs:
        return "SEM_REGISTRO"
    cl = [r["classe"] for r in regs]
    if "INVALIDO" in cl:
        return "REGISTRO_INVALIDO"
    an = {c in ANALISADAS for c in cl}
    if len(an) > 1:                       # um diz que leu JP×PT, outro diz que não
        return "CONFLITO"
    if not an.pop():
        return "NAO_ANALISADA"
    s = set(cl)
    if s <= {"FIEL", "FIEL_NOTA"}:
        return "REVISADA_FIEL_NOTA" if "FIEL_NOTA" in s else "REVISADA_FIEL"
    if len(s) > 1:                        # ex.: um FIEL e outro DIVERGENCIA → não escolher em silêncio
        return "CONFLITO"
    return "DUVIDA_PENDENTE" if s == {"DUVIDA"} else "CORRECAO_PENDENTE"


def fontes_txt(regs):
    return "; ".join(f"{r['arquivo']}:{r['linha']}={r['resultado']}" for r in regs) or "nenhum registro"


def carregar_aprovacoes():
    """APROVACOES.tsv (opcional, só o Mike cria): {(conjunto, cena, idx): linha}. Ausente → nenhuma aprovação."""
    if not APROV.exists():
        return {}, "APROVACOES.tsv ausente: nenhuma aprovação explícita registrada"
    cab, rows = tsv_bruto(APROV)
    falt = {"cena", "idx", "conjunto", "pt", "estado", "aprovado_por", "data"} - set(cab)
    if falt:
        raise SystemExit(f"{APROV}: colunas ausentes {sorted(falt)}")
    ap = {}
    for r in (dict(zip(cab, x)) for x in rows):
        k = (r["conjunto"], r["cena"], r["idx"])
        if k in ap:
            raise SystemExit(f"{APROV}: chave repetida {k}")
        ap[k] = r
    return ap, f"APROVACOES.tsv: {len(ap)} linha(s)"


def aprovacao(ap, chave, pt):
    a = ap.get(chave)
    if not a:
        return "NÃO APROVADA", False
    if a["estado"] != "APROVADA" or not a["aprovado_por"].strip():
        return "NÃO APROVADA (linha em APROVACOES.tsv sem estado APROVADA ou sem aprovado_por)", False
    if a["pt"] != pt:
        return "NÃO APROVADA — aprovação registrada para outro texto (desatualizada)", False
    return f"APROVADA ({a['aprovado_por']}, {a['data']})", True


def relacao_excel_frescura(pt_fr, pt_xl):
    """Relação entre a versão FRESCURA (a usada no consolidado) e a versão Excel de uma das 232 externas.
    Mesma regra de consolidar_232_disco2.main() (campo versoes_alternativas, parte do Excel), aplicada direto às fontes
    preservadas; substitui a leitura do ORIGEM_TRADUCOES_232.tsv excluído. Só compara texto, não julga tradução."""
    import difflib
    if not pt_fr.strip() or not pt_xl.strip():
        return "nenhuma"
    if pt_xl == pt_fr:
        return "idêntica"

    def nrm(s):
        s = re.sub(r"^[^「」]{1,30}「", "", s)
        s = re.sub(r"」$", "", s)
        return re.sub(r"\s+", " ", s.replace("＿", " ")).strip()
    if nrm(pt_xl) == nrm(pt_fr):
        return "mesmo texto, só difere na forma (nome do falante + 「」 e/ou ＿ copiados do EN)"
    return f"DIFERENTE (semelhança {difflib.SequenceMatcher(None, nrm(pt_fr), nrm(pt_xl)).ratio():.2f})"


def resumo_tecnico(oc):
    t = [o for o in oc if o[0] not in LINGUISTICAS and o[1] in ("BLOQUEANTE", "ALTA")]
    return "; ".join(sorted({f"{o[1]}: {o[2][:60]}" for o in t})) or "OK"


def main():
    global OUT
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("--saida", help="pasta dos relatórios (padrão: a oficial); entradas de revisão vêm sempre da oficial")
    ap_.add_argument("--consolidado", choices=("final", "revisao_final", "trabalho"), default="final",
                     help="texto auditado das 2.610: FINAL (padrão), a cópia REVISAO_FINAL ou a cópia TRABALHO_07NOV")
    ap_.add_argument("--lotes", help="grava os lotes por estado verificável nesta pasta (precisa estar vazia ou não existir)")
    ap_.add_argument("--tam", type=int, default=120)
    a = ap_.parse_args()
    saida = Path(a.saida).resolve() if a.saida else OUT
    saida.mkdir(parents=True, exist_ok=True)
    if a.lotes and Path(a.lotes).exists() and any(Path(a.lotes).iterdir()):
        raise SystemExit(f"pasta de lotes não está vazia (não sobrescrevo): {a.lotes}")
    CONS, OUTRO = {"final": (FINAL, COPIA), "revisao_final": (COPIA, FINAL), "trabalho": (TRAB, FINAL)}[a.consolidado]
    protegidos = [FINAL, COPIA, CENS, AUD438, AUD438_G, FRES, XLSX, H / "reservadas.tsv",
                  H / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_RECUPERADAS.tsv"] + \
        [p for p in (SEM, REVF, CORR1122, APROV, TRAB, CORRT) if p.exists()] + \
        sorted(Path(p) for p in glob.glob(str(CENAS / "*.txt"))) + \
        sorted(Path(p) for p in glob.glob(str(H / "devolucoes_*" / "*.tsv")))
    h0 = {str(p): sha(p) for p in protegidos}

    # ---- leitura do consolidado auditado + da outra versão: prova de leitura sem perda
    cab, rows = tsv_bruto(CONS)
    assert cab == COLS
    cab2, rows2 = tsv_bruto(OUTRO)
    assert cab2 == COLS
    outro = {(r[0], r[1]): r for r in rows2}
    chaves_rows = [(r[0], r[1]) for r in rows]
    assert len(set(chaves_rows)) == len(rows) and len(outro) == len(rows2) and set(outro) == set(chaves_rows), \
        "consolidado e cópia não têm o mesmo conjunto de chaves distintas"
    nm = nomes()
    nm_rev = collections.defaultdict(set)
    for j, p in nm.items():
        nm_rev[p].add(p)
    # formas comuns de vocativo/honorífico (só para não acusar falsa omissão)
    for p in list(nm_rev):
        nm_rev[p] |= {p.split("-")[0]}
    # registro HISTÓRICO (pendentes.tsv): só lido, preservado no relatório; não decide estado
    # des_csv: pendentes.tsv pode voltar de planilha com aspas de CSV ("…""…") — 07/11 17:54, 22 células
    cens = {(r["cena"], r["idx"]): "; ".join(x.split(": ", 1)[1] for x in des_csv(r["observacoes"]).split("; ")
                                         if x.startswith("depende de tradução humana:")) for r in dict_bruto(CENS)}
    revs, prob_revs = carregar_revisoes()
    aprov, aprov_txt = carregar_aprovacoes()
    corr_rf = {(k[1], k[2]): r["correcao"] for k, rs in revs.items() if k[0] == "2610"
               for r in rs if r["arquivo"] == REVF.name and r["classe"] == "CORRECAO"}
    # correções registradas da cópia TRABALHO_07NOV (técnicas e linguísticas, cada uma com justificativa por chave)
    corr_t = {(r["cena"], r["idx"]): r for r in dict_bruto(CORRT)} if CORRT.exists() and CONS == TRAB else {}
    # origem por chave: devoluções (TSV puro = texto verdadeiro). Origem é METADADO: não decide estado linguístico.
    def dev(pasta):
        d = {}
        for f in sorted(glob.glob(str(H / pasta / "_*.tsv"))):
            for r in dict_bruto(f):
                if r.get("pt", "").strip():
                    d[(r["cena"], r["idx"])] = r["pt"]
        return d
    C2, CX = dev("devolucoes_claude2"), dev("devolucoes_codex")
    FR = {(r["cena"], r["idx"]): r for r in dict_bruto(FRES)}
    import consolidar_232_disco2 as c232   # leitor de xlsx (biblioteca padrão, texto integral)
    _X = c232.ler_xlsx(XLSX)
    XL = {(d["cena"], d["idx"]): d for d in (dict(zip(_X[0], r)) for r in _X[1:])}
    stats232 = collections.Counter()
    # cenas
    ents = {}
    for f in sorted(CENAS.glob("*.txt")):
        _s, es = tradfile.parse(f)
        for e in es:
            ents[(f.stem, str(e.idx))] = e

    ocorr, cob, conf232, stats = [], [], [], collections.Counter()
    layout_stats = collections.Counter()
    leitura = collections.Counter()
    jp_para_pt = collections.defaultdict(set)
    unidades = []
    for r in rows:
        d = dict(zip(COLS, r))
        k = (d["cena"], d["idx"])
        e = ents.get(k)
        motivo = cens.get(k, "")
        origem = "Claude2" if k in C2 else "Codex" if k in CX else "externa232" if k in FR else "desconhecida"
        if k in C2 and k in CX:
            origem = "AMBÍGUA"
        # redação de evidência: só por registro individual de triagem (abaixo). Motivo histórico e origem: só metadado.
        sinais = []
        # texto verdadeiro do PT e forma no consolidado
        bruto = d["pt-br"]
        verdade = C2.get(k) or CX.get(k) or (FR[k]["pt"] if k in FR else None)
        if verdade is None:
            forma = "sem fonte"
            pt = des_csv(bruto)
        elif bruto == verdade:
            forma = "literal"
            pt = bruto
        elif des_csv(bruto) == verdade:
            forma = "escape CSV"
            pt = verdade
        elif k in corr_rf and des_csv(bruto) == corr_rf[k]:
            forma = "correção da revisão 1122"
            pt = corr_rf[k]
        elif k in corr_t and bruto == corr_t[k]["pt_novo"]:
            forma = "correção registrada (CORRECOES_TRABALHO_07NOV)"
            pt = bruto
        else:
            forma = "DIVERGE da fonte"
            pt = bruto
        leitura[forma] += 1
        ob = outro[k][5]
        pt_outro = None if ob == bruto or des_csv(ob) == pt else des_csv(ob)   # mesmo texto com/sem escape = igual
        u = dict(k=k, d=d, e=e, origem=origem, restrito=bool(sinais), sinais=sinais, motivo=motivo, pt=pt,
                 forma=forma, oc=[], pt_outro=pt_outro, tec_outro="", regs=revs.get(("2610",) + k, []))
        if any(r["triagem"] for r in u["regs"]):   # triagem individual: redação já na validação técnica
            u["restrito"] = True
            sinais.append("triagem individual (registro de revisão)")
        unidades.append(u)

        def add(cat, grav, desc, evid="", sug="", conf="alta"):
            u["oc"].append((cat, grav, desc, evid, sug, conf))

        if e is None:
            add("chave", "BLOQUEANTE", "unidade inexistente nos arquivos de cena")
            continue
        jp_bruto = d["jp"]
        if jp_bruto != e.jp:
            if des_csv(jp_bruto) == e.jp:
                add("formato_tsv", "INFO", "JP com escape CSV no consolidado (texto decodificado = JP da cena)")
            else:
                add("chave/jp", "BLOQUEANTE", "JP do consolidado diferente do JP do arquivo de cena")
        if e.pt:
            add("cena", "BLOQUEANTE", "a unidade já tem PT no arquivo de cena (não deveria: ainda não integrada)")
        if forma == "escape CSV":
            add("formato_tsv", "BLOQUEANTE", "pt-br gravado com escape CSV (\"…\"\"…\"); lido por split de tab entraria "
                "com aspas extras. O texto verdadeiro (devolução) está correto",
                "", "na importação, usar o texto da devolução / decodificar este campo", "alta")
        elif forma == "DIVERGE da fonte":
            add("origem", "ALTA", "pt-br do consolidado difere da devolução de origem", "", "decidir qual versão vale",
                "alta")
        elif forma.startswith("correção registrada"):
            add("origem", "INFO", "PT = correção registrada em CORRECOES_TRABALHO_07NOV (" + corr_t[k]["tipo"][:40] +
                "); difere da devolução de origem", "", "", "alta")
        elif forma == "correção da revisão 1122":
            add("origem", "INFO", "PT = correção registrada em REVISAO_FINAL_1122 (difere da devolução de origem por "
                "decisão de revisão ainda não confirmada)", "", "", "alta")
        # falante x metadado
        fal = des_csv(d["falante"])
        narr = "narração" in fal or "NÃO SE APLICA" in fal
        if e.type == 100 and (e.speaker_jp is None) != narr and "titulo" not in fal:
            add("falante/metadado", "BAIXA", "coluna falante não bate com o bloco JP (com/sem nome de falante)",
                f"bloco JP {'sem' if e.speaker_jp is None else 'com'} nome; falante = {fal[:40]}", "", "media")
        o2, info = auditar_unidade(e, pt, u["restrito"], nm, nm_rev)
        u["oc"] += o2
        u["info"] = info
        if pt_outro is not None:   # a outra versão (FINAL × cópia) passa pela MESMA validação técnica
            ox, ix = auditar_unidade(e, pt_outro, u["restrito"], nm, nm_rev)
            u["tec_outro"] = f"{ix.get('caixas', 1)} caixa(s); " + resumo_tecnico(ox)
        if e.type == 100:
            layout_stats["caixas_" + ("1" if info["caixas"] == 1 else "2+")] += 1
            layout_stats["caixas_extras_total"] += info["caixas"] - 1
        if len(e.jp) >= 6:
            jp_para_pt[e.jp].add(pt)
    # consistência: mesma fala JP com PT diferente
    for u in unidades:
        e = u["e"]
        if e is not None and len(e.jp) >= 6 and len(jp_para_pt[e.jp]) > 1:
            u["oc"].append(("consistencia", "BAIXA", "a mesma fala JP tem PT diferente em outra unidade das 2.610",
                            f"{len(jp_para_pt[e.jp])} versões", "uniformizar se o contexto for o mesmo", "media"))

    def ocorrencias_ling(u, conj):
        """Ocorrências linguísticas vindas dos registros individuais (categorias em LINGUISTICAS)."""
        est = u["estado"]
        for r in u["regs"]:
            if r["triagem"]:
                u["restrito"] = True     # registro individual de triagem: sem reprodução de texto
                if "triagem individual (registro de revisão)" not in u["sinais"]:
                    u["sinais"].append("triagem individual (registro de revisão)")
            if r["classe"] in ("DIVERGENCIA", "DUVIDA", "CORRECAO"):
                u["oc"].append(("semantica", "ALTA" if r["classe"] in ("DIVERGENCIA", "CORRECAO") else "MEDIA",
                                r["nota"] if r["arquivo"] == SEM.name else r["erro"],
                                f"revisão JP × PT ({r['arquivo']}:{r['linha']})", r["correcao"], "alta"))
        if est == "NAO_ANALISADA":
            tri = any(r["triagem"] for r in u["regs"])
            u["oc"].append(("fora_do_escopo" if tri else "revisao_pendente", "MEDIA",
                            "registro individual: não analisada JP×PT" +
                            (" (triagem de conteúdo) — revisor humano de japonês" if tri else ""),
                            fontes_txt(u["regs"]), "revisor humano de japonês" if tri else "revisar JP×PT", ""))
        elif est == "SEM_REGISTRO":
            u["oc"].append(("revisao_pendente", "MEDIA", "sem registro individual de revisão JP×PT (revisão não "
                            "comprovada)", "", "revisar JP×PT", ""))
        elif est in ("CONFLITO", "REGISTRO_INVALIDO"):
            u["oc"].append(("conflito_revisao", "ALTA", ESTADOS[est][0], fontes_txt(u["regs"]),
                            "decidir qual registro vale", ""))

    # revisão linguística: registros individuais (REVISAO_SEMANTICA + REVISAO_FINAL_1122)
    for u in unidades:
        u["estado"] = estado_de(u["regs"])
        ocorrencias_ling(u, "2610")
        u["aprov"], u["aprovada"] = aprovacao(aprov, ("2610",) + u["k"], u["pt"])

    # ---- saídas
    rotulo_texto = f"{CONS.name}" + (" (consolidado original)" if CONS == FINAL else " (cópia de trabalho revisada)")
    for u in unidades:
        c, i = u["k"]
        for cat, grav, desc, evid, sug, conf in u["oc"]:
            est = "PENDENTE (revisão humana)" if grav in ("BLOQUEANTE", "ALTA", "MEDIA") else \
                ("TESTE VISUAL" if cat == "teste_visual" else "REGISTRADO")
            ocorr.append(dict(conjunto="2610", cena=c, idx=i, origem=u["origem"],
                              conteudo="restrito" if u["restrito"] else "revisável",
                              categoria=cat, gravidade=grav, descricao=desc, evidencia=evid,
                              correcao_sugerida=sug, confianca=conf, estado_revisao=est))
        tec = [o for o in u["oc"] if o[0] not in LINGUISTICAS]
        graves = [o for o in tec if o[1] in ("BLOQUEANTE", "ALTA")]
        medias = [o for o in tec if o[1] == "MEDIA"]
        estr = [o for o in tec if o[0] in ("chave", "chave/jp", "cena", "formato_tsv", "origem", "codigos",
                                           "escala", "caracteres", "falante/「」", "falante/prefixo", "caixa/¶")
                and o[1] in ("BLOQUEANTE", "ALTA")]
        apres = [o for o in tec if o[0] in ("caixa", "largura", "quebra/＿", "caixa/¶") and o[1] != "INFO"]
        est = u["estado"]
        concl = ESTADOS[est][1]
        tri = any(r["triagem"] for r in u["regs"])
        info = u.get("info", {})
        if tri:
            rh = "SIM (registro individual: revisor humano de japonês)"
        elif est in ("NAO_ANALISADA", "SEM_REGISTRO"):
            rh = "SIM (sem revisão JP×PT comprovada)"
        elif not concl:
            rh = "SIM (decidir o registro de revisão)"
        elif graves or medias:
            rh = "SIM (pendências técnicas registradas)"
        else:
            rh = "SIM (aprovação final do Mike)"
        cob.append(dict(
            cena=c, idx=i, origem=u["origem"], traducao_presente="SIM" if u["pt"].strip() else "NÃO",
            forma_no_consolidado=u["forma"],
            validacao_estrutural="ERRO: " + "; ".join(sorted({o[2][:60] for o in estr})) if estr else "OK",
            apresentacao=(f"{info.get('caixas', 1)} caixa(s); " if u["e"] is not None and u["e"].type == 100 else "") +
            ("; ".join(sorted({o[2][:50] for o in apres})) if apres else "sem problema detectado"),
            verificacao_linguistica=ESTADOS[est][0],
            revisao_humana_necessaria=rh,
            aprovacao_para_integracao=u["aprov"] + (" — bloqueio técnico" if any(o[1] == "BLOQUEANTE" for o in tec)
                                                   else ""),
            estado_linguistico=est,
            revisao_linguistica_concluida="SIM" if concl else "NÃO",
            fontes_revisao=fontes_txt(u["regs"]),
            texto_auditado=rotulo_texto,
            outra_versao=("idêntica" if u["pt_outro"] is None else
                          f"DIFERE ({OUTRO.name}); técnica da outra versão: {u['tec_outro']}"),
            registro_historico=u["motivo"] or "—",
            sem_texto_nas_evidencias=("; ".join(u["sinais"])) if u["sinais"] else "—",
        ))
    # ---- 232: conferência técnica FRESCURA × Excel + o que os registros individuais dizem
    cr = {(r["cena"], r["idx"]): r for r in dict_bruto(CORR1122)} if CORR1122.exists() else {}
    for u in unidades:
        if u["origem"] != "externa232":
            continue
        k = u["k"]
        f = FR.get(k, {})
        cods = [x for x in u["oc"] if x[0] in ("codigos", "escala")]
        qb = [x for x in u["oc"] if x[0] == "quebra/＿"]
        cx = [x for x in u["oc"] if x[0] in ("caixa", "largura", "caixa/¶")]
        info = u.get("info", {})
        # mesma conferência técnica aplicada à versão Excel (não é comparação linguística)
        ptx = XL.get(k, {}).get("pt-br", "")
        if ptx and u["e"] is not None:
            ox, ix = auditar_unidade(u["e"], ptx, u["restrito"], nm, nm_rev)
            gx = sorted({f"{x[1]}: {x[2][:70]}" for x in ox if x[1] in ("BLOQUEANTE", "ALTA", "MEDIA")})
            excel_tec = f"{ix.get('caixas', 1)} caixa(s); " + ("; ".join(gx) if gx else "sem problema técnico detectado")
            stats232["excel_bloqueante"] += any(x[1] == "BLOQUEANTE" for x in ox)
            stats232["excel_caixas_extras"] += ix.get("caixas", 1) > 1
        else:
            excel_tec = "sem versão Excel"
        stats232["frescura_bloqueante"] += any(x[1] == "BLOQUEANTE" for x in u["oc"] if x[0] not in LINGUISTICAS)
        stats232["frescura_caixas_extras"] += info.get("caixas", 1) > 1
        est = u["estado"]
        an = est not in REVISAO_PENDENTE
        obs_rf = " | ".join([r["nota"] for r in u["regs"] if r["arquivo"] == REVF.name and r["nota"]] +
                            ([f"{CORR1122.name}: " + cr[k]["observacoes"]] if cr.get(k, {}).get("observacoes") else []))
        if re.search(r"alternativa XL (comparada|idêntica)", obs_rf):
            cmp_x = "SIM (registro individual)"
        elif re.search(r"não comparada", obs_rf):
            cmp_x = "NÃO (registro individual: não comparada)"
        else:
            cmp_x = "SEM REGISTRO"
        stats232["revisao_" + est] += 1
        stats232["comparacao_excel_" + cmp_x.split(" ")[0]] += 1
        conf232.append(dict(
            cena=k[0], idx=k[1],
            versao_frescura="SIM (usada provisoriamente no consolidado)" if f.get("pt") else "NÃO",
            versao_excel="SIM" if ptx.strip() else "NÃO",
            relacao_excel_frescura=relacao_excel_frescura(f.get("pt", ""), ptx),
            excel_situacao_tecnica=excel_tec,
            codigos="; ".join(f"{x[1]}: {x[2]}" for x in cods if x[0] != "teste_visual") or "OK",
            quebras="; ".join(f"{x[1]}: {x[2]}" for x in qb) or "sem ＿ no PT",
            caixas=f"{info.get('caixas', 1)} caixa(s)" + ("; " + "; ".join(f"{x[1]}: {x[2]}" for x in cx) if cx else ""),
            revisao_semantica=("SIM — " if an else "NÃO — ") + ESTADOS[est][0] + f" [{fontes_txt(u['regs'])}]",
            comparacao_alternativa_excel=cmp_x,
            versao_melhor_com_evidencia=("ver registro individual (" + obs_rf[:200] + ")" if cmp_x.startswith("SIM")
                                         else "NÃO DETERMINADA — sem comparação JP × versões registrada; a escolha "
                                              "FRESCURA é provisória"),
            texto_auditado=rotulo_texto,
            outra_versao="idêntica" if u["pt_outro"] is None else f"DIFERE ({OUTRO.name})",
            aprovacao_final=u["aprov"],
            depende_revisao_humana="SIM (revisor humano de japonês decide FRESCURA × Excel)" if not cmp_x.startswith("SIM")
            else "SIM (aprovação final do Mike)",
        ))
    # ---- 438 (integradas sinalizadas): estrutural × semântica × aprovação, separados
    aud = dict_bruto(AUD438)
    gat = {(r["cena"], r["idx"]): r["gatilho"] for r in dict_bruto(AUD438_G)}
    chaves2610 = {u["k"] for u in unidades}
    c438, s438, u438 = [], collections.Counter(), []
    for r in aud:
        k = (r["cena"], r["idx"])
        e = ents.get(k)
        g = gat.get(k, "")
        sinais = []   # o gatilho (auditoria_fidelidade.tsv) fica só como metadado na coluna `gatilho`
        u = dict(k=k, e=e, origem="438", restrito=bool(sinais), sinais=sinais, oc=[],
                 pt=e.pt if e is not None else "", regs=revs.get(("438",) + k, []))
        u["estado"] = estado_de(u["regs"])
        if e is None:
            u["oc"].append(("chave", "BLOQUEANTE", "unidade inexistente nas cenas", "", "", "alta"))
            info = {}
        else:
            if k in chaves2610:
                u["oc"].append(("chave", "ALTA", "chave também está nas 2.610 externas", "", "", "alta"))
            if not e.pt:
                u["oc"].append(("cena", "ALTA", "sem PT no arquivo de cena (deveria estar integrada)", "", "", "alta"))
            if e.pt != r["pt_atual"]:
                u["oc"].append(("cena", "ALTA", "pt_atual da planilha ≠ PT do arquivo de cena", "", "", "alta"))
            if e.jp != r["jp"] and e.jp != des_csv(r["jp"]):
                u["oc"].append(("chave/jp", "BLOQUEANTE", "JP da planilha ≠ JP da cena", "", "", "alta"))
        ocorrencias_ling(u, "438")          # antes da técnica: a triagem individual também liga a redação
        if e is not None:
            o2, info = auditar_unidade(e, e.pt, u["restrito"], nm, nm_rev)
            u["oc"] += o2
        u["aprov"], u["aprovada"] = aprovacao(aprov, ("438",) + k, u["pt"])
        u438.append(u)
        oc = u["oc"]
        for cat, grav, desc, evid, sug, conf in oc:
            ocorr.append(dict(conjunto="438", cena=k[0], idx=k[1], origem="integrada (1ª IA)",
                              conteudo="restrito" if u["restrito"] else "revisável", categoria=cat, gravidade=grav,
                              descricao=desc, evidencia=evid, correcao_sugerida=sug, confianca=conf,
                              estado_revisao="PENDENTE (revisão humana)" if grav in ("BLOQUEANTE", "ALTA", "MEDIA")
                              else ("TESTE VISUAL" if cat == "teste_visual" else "REGISTRADO")))
        tec = [o for o in oc if o[0] not in LINGUISTICAS]
        est = u["estado"]
        c438.append(dict(cena=k[0], idx=k[1], gatilho=g, conteudo="restrito" if u["restrito"] else "revisável",
                         na_cena_com_pt="SIM" if e is not None and e.pt else "NÃO",
                         pt_atual_igual_cena="SIM" if e is not None and e.pt == r["pt_atual"] else "NÃO",
                         nas_2610="SIM" if k in chaves2610 else "NÃO",
                         estrutural="; ".join(sorted({f"{o[1]}: {o[2][:50]}" for o in tec if o[1] in ("BLOQUEANTE", "ALTA")}))
                         or "OK",
                         apresentacao=(f"{info.get('caixas', 1)} caixa(s); " if info else "") +
                         ("; ".join(sorted({o[2][:50] for o in tec if o[0] in ("caixa", "largura", "quebra/＿") and
                                            o[1] != "INFO"})) or "sem problema detectado"),
                         verificacao_linguistica=ESTADOS[est][0],
                         revisao_humana_necessaria="SIM",
                         estado_linguistico=est,
                         comparacao_semantica_realizada="SIM" if est not in REVISAO_PENDENTE else "NÃO",
                         fontes_revisao=fontes_txt(u["regs"]),
                         texto_auditado="PT do arquivo de cena (traducao/disco2/cenas)",
                         sem_texto_nas_evidencias=("; ".join(u["sinais"]))
                         if u["sinais"] else "—",
                         aprovacao_final=u["aprov"]))
        s438["triagem_individual" if u["restrito"] else "sem_triagem"] += 1
        s438["estado_" + est] += 1
        s438["estrutural_" + ("OK" if c438[-1]["estrutural"] == "OK" else "com_erro")] += 1

    stamp = __import__("datetime").datetime.now().strftime("%Y%m%d_%H%M%S")
    preservados = []

    def preservar(p):
        if p.exists():
            dst = saida / "_anteriores" / stamp
            dst.mkdir(parents=True, exist_ok=True)
            (dst / p.name).write_bytes(p.read_bytes())
            preservados.append(str(dst / p.name))

    def grava(nome, linhas, campos=None):
        campos = campos or list(linhas[0])
        preservar(saida / nome)
        with open(saida / nome, "w", encoding="utf-8", newline="") as fh:
            fh.write("\t".join(campos) + "\n")
            for l in linhas:
                vals = [str(l.get(c, "")).replace("\t", " ").replace("\n", " ") for c in campos]
                fh.write("\t".join(vals) + "\n")

    grava("OCORRENCIAS.tsv", ocorr)
    grava("CONFERENCIA_232.tsv", conf232)
    grava("COBERTURA_AUDITORIA.tsv", cob)
    grava("CONFERENCIA_438.tsv", c438)

    # ---- estatísticas
    st = collections.OrderedDict()
    st["texto_auditado"] = dict(arquivo=str(CONS.relative_to(ROOT)), sha256=sha(CONS),
                                outra_versao=str(OUTRO.relative_to(ROOT)), sha256_outra=sha(OUTRO),
                                unidades_que_diferem=sum(u["pt_outro"] is not None for u in unidades),
                                chaves_que_diferem=[f"{u['k'][0]}@{u['k'][1]}" for u in unidades
                                                    if u["pt_outro"] is not None],
                                as_438="PT dos arquivos de cena")
    st["leitura_consolidado"] = dict(leitura)
    st["unidades"] = len(unidades)
    st["chaves_distintas"] = len({u["k"] for u in unidades})
    st["origem"] = dict(collections.Counter(u["origem"] for u in unidades))
    st["redacao_por_registro_individual"] = {f"{a}/{b}": n for (a, b), n in collections.Counter(
        (u["origem"], "sem texto (triagem individual)" if u["restrito"] else "com texto") for u in unidades).items()}
    occ = [o for o in ocorr if o["conjunto"] == "2610"]
    occ_t = [o for o in occ if o["categoria"] not in LINGUISTICAS]
    st["ocorrencias_2610_por_gravidade"] = dict(collections.Counter(o["gravidade"] for o in occ_t))   # só técnicas
    st["ocorrencias_2610_linguisticas"] = {f"{a} | {b}": n for (a, b), n in sorted(collections.Counter(
        (o["categoria"], o["gravidade"]) for o in occ if o["categoria"] in LINGUISTICAS).items())}
    st["ocorrencias_2610_por_categoria"] = {f"{a} | {b}": n for (a, b), n in
                                            sorted(collections.Counter((o["categoria"], o["gravidade"]) for o in occ).items())}
    ordem = ["BLOQUEANTE", "ALTA", "MEDIA", "BAIXA", "INFO"]
    cnt = collections.Counter()
    for u in unidades:
        gs = [o[1] for o in u["oc"] if o[0] not in LINGUISTICAS]
        gmax = next((g for g in ordem if g in gs), "nenhuma")
        cnt[(u["origem"], gmax)] += 1
    st["unidades_2610_por_origem_e_gravidade_tecnica_max"] = {f"{a} | {b}": n for (a, b), n in sorted(cnt.items())}
    st["layout_2610"] = dict(layout_stats)
    st["caixas_extras_por_origem"] = dict(collections.Counter(
        u["origem"] for u in unidades if u.get("info", {}).get("caixas", 1) > 1))
    st["unidades_por_descricao"] = {}
    for o in occ:
        st["unidades_por_descricao"].setdefault(f"{o['gravidade']} | {o['descricao'][:90]}", collections.Counter())[o["origem"]] += 1
    st["unidades_por_descricao"] = {k: dict(v) for k, v in sorted(st["unidades_por_descricao"].items())}
    # revisão linguística: só registros individuais
    st["revisao_linguistica_2610"] = dict(collections.Counter(u["estado"] for u in unidades))
    st["revisao_linguistica_2610_concluida"] = sum(ESTADOS[u["estado"]][1] for u in unidades)
    st["revisao_linguistica_2610_por_origem"] = {f"{a} | {b}": n for (a, b), n in sorted(collections.Counter(
        (u["origem"], u["estado"]) for u in unidades).items())}
    st["revisao_linguistica_2610_nao_analisada_por_triagem"] = sum(
        u["estado"] == "NAO_ANALISADA" and any(r["triagem"] for r in u["regs"]) for u in unidades)
    univ = {"2610": {u["k"] for u in unidades}, "438": {(r["cena"], r["idx"]) for r in aud}}
    reg_st = {}
    for arq in (SEM.name, REVF.name):
        ks = [(c, (ce, ix)) for (c, ce, ix), rs in revs.items() for r in rs if r["arquivo"] == arq]
        reg_st[arq] = dict(
            existe=(OUT / arq).exists(), registros=len(ks),
            por_conjunto=dict(collections.Counter(c for c, _ in ks)),
            chaves_distintas=len(set(ks)), duplicadas=len(ks) - len(set(ks)),
            fora_do_universo=sorted(f"{c}:{k[0]}@{k[1]}" for c, k in set(ks) if k not in univ.get(c, set())),
            por_resultado=dict(collections.Counter(r["resultado"] for rs in revs.values() for r in rs
                                                   if r["arquivo"] == arq)))
    sobre = [(k, rs) for k, rs in revs.items() if len({r["arquivo"] for r in rs}) > 1]
    reg_st["sobreposicao_SEM_x_RF"] = dict(
        chaves=len(sobre),
        resultados=dict(collections.Counter(" × ".join(r["resultado"] for r in rs) for _, rs in sobre)),
        estado_combinado=dict(collections.Counter(estado_de(rs) for _, rs in sobre)))
    reg_st["problemas"] = prob_revs
    st["registros_de_revisao"] = reg_st
    # conferência das correções da revisão 1122: qual texto está em cada arquivo
    fin = {(r[0], r[1]): des_csv(r[5]) for r in (rows if CONS == FINAL else rows2)}
    cop = {(r[0], r[1]): des_csv(r[5]) for r in (rows2 if CONS == FINAL else rows)}
    conf_c = []
    for k, corr in sorted(corr_rf.items()):
        c = cr.get(k, {})
        conf_c.append(dict(chave=f"{k[0]}@{k[1]}",
                           final_igual_pt_original=fin.get(k) == c.get("pt_original"),
                           copia_igual_correcao_proposta=cop.get(k) == corr,
                           correcoes_tsv_igual_proposta=c.get("pt_corrigida") == corr,
                           texto_na_auditoria="corrigido (cópia)" if CONS != FINAL else "original (FINAL)"))
    st["correcoes_revisao_1122"] = conf_c
    st["232"] = dict(stats232)
    st["438"] = dict(s438)
    st["revisao_linguistica_438"] = dict(collections.Counter(u["estado"] for u in u438))
    o438 = [o for o in ocorr if o["conjunto"] == "438"]
    st["ocorrencias_438_por_descricao"] = dict(collections.Counter(f"{o['gravidade']} | {o['descricao'][:80]}" for o in o438))
    st["aprovacoes"] = dict(arquivo=aprov_txt, aprovadas_2610=sum(u["aprovada"] for u in unidades),
                            aprovadas_438=sum(u["aprovada"] for u in u438))
    st["observacao"] = ("estado linguístico = só registros individuais (REVISAO_SEMANTICA.tsv, REVISAO_FINAL_1122.tsv); "
                        "pendentes.tsv/origem/gatilhos = histórico e sinal de redação; aprovação = só APROVACOES.tsv")
    h1 = {str(p): sha(p) for p in protegidos}
    st["arquivos_protegidos"] = len(protegidos)
    st["arquivos_protegidos_alterados"] = [p for p in h0 if h0[p] != h1[p]]
    st["sha256_consolidado"] = h1[str(FINAL)]
    st["relatorios_anteriores_preservados"] = preservados

    # ---- lotes por estado verificável (nunca por origem, motivo histórico ou regex)
    if a.lotes:
        dst = Path(a.lotes)
        dst.mkdir(parents=True, exist_ok=True)
        todos = [("2610", u) for u in unidades] + [("438", u) for u in u438]
        sem_cena = [(c, u) for c, u in todos if u["e"] is None]
        todos = [(c, u) for c, u in todos if u["e"] is not None]
        tri = lambda u: any(r["triagem"] for r in u["regs"])   # noqa: E731
        pend = [(c, u) for c, u in todos if u["estado"] in REVISAO_PENDENTE and not tri(u)]
        humano = [(c, u) for c, u in todos if u["estado"] in REVISAO_PENDENTE and tri(u)]
        corr = [(c, u) for c, u in todos if u["estado"] in ("CORRECAO_PENDENTE", "DUVIDA_PENDENTE") or
                (u["estado"] == "REVISADA_FIEL_NOTA" and any(r["correcao"] for r in u["regs"]))]
        aguard = [(c, u) for c, u in todos if ESTADOS[u["estado"]][1] and not u["aprovada"]]
        aprovadas = [(c, u) for c, u in todos if u["aprovada"]]
        # (1) revisão pendente com texto: JP e PT auditado
        for n in range(0, len(pend), a.tam):
            with open(dst / f"lote_{n // a.tam:03d}.txt", "w", encoding="utf-8") as fh:
                for conj, u in pend[n:n + a.tam]:
                    e = u["e"]
                    fal = e.speaker_jp or ("título" if e.type == 700 else "aviso" if e.type == 302 else "narr")
                    extra = f"|estado={u['estado']}"
                    fh.write(f"{conj}|{u['k'][0]}|{u['k'][1]}|{u['origem']}|{fal}{extra}\nJ: {e.jp}\nP: {u['pt']}\n")

        def tsv(nome, campos, linhas):
            with open(dst / nome, "w", encoding="utf-8", newline="") as fh:
                fh.write("\t".join(campos) + "\n")
                for l in linhas:
                    fh.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in l) + "\n")
        # (2) revisão pendente por registro individual de triagem: só chaves e onde ler (sem reproduzir texto)
        tsv("revisao_pendente_revisor_humano.tsv", ["conjunto", "cena", "idx", "origem", "estado", "fontes_revisao",
                                                    "onde_ler"],
            [(c, u["k"][0], u["k"][1], u["origem"], u["estado"], fontes_txt(u["regs"]),
              f"traducao/disco2/cenas/{u['k'][0]}.txt @{u['k'][1]} + " +
              (f"{CONS.name}" if c == "2610" else "PT da cena")) for c, u in humano])
        # (3) correções/dúvidas a confirmar (já revisadas: não voltam para a revisão pendente)
        tsv("correcoes_a_confirmar.tsv", ["conjunto", "cena", "idx", "origem", "estado", "fontes_revisao", "jp",
                                          "pt_auditado", "pt_outra_versao", "correcao_registrada", "nota"],
            [(c, u["k"][0], u["k"][1], u["origem"], u["estado"], fontes_txt(u["regs"]), u["e"].jp, u["pt"],
              u.get("pt_outro") or "", " | ".join(r["correcao"] for r in u["regs"] if r["correcao"]),
              " | ".join((r["erro"] if r["arquivo"] == REVF.name else r["nota"]) for r in u["regs"]
                         if r["classe"] != "FIEL"))
             for c, u in corr])
        # (4) revisadas, aguardando a aprovação explícita (sem texto; não são lote de revisão)
        tsv("aguardando_aprovacao.tsv", ["conjunto", "cena", "idx", "origem", "estado", "fontes_revisao",
                                         "validacao_tecnica_bloqueante_alta"],
            [(c, u["k"][0], u["k"][1], u["origem"], u["estado"], fontes_txt(u["regs"]), resumo_tecnico(u["oc"]))
             for c, u in aguard])
        tsv("aprovadas.tsv", ["conjunto", "cena", "idx", "aprovacao"],
            [(c, u["k"][0], u["k"][1], u["aprov"]) for c, u in aprovadas])
        resumo = collections.OrderedDict(
            texto_auditado_2610=CONS.name, texto_auditado_438="PT da cena",
            revisao_pendente_com_texto=len(pend), lotes=(len(pend) + a.tam - 1) // a.tam,
            revisao_pendente_por_estado=dict(collections.Counter(f"{c}:{u['estado']}" for c, u in pend)),
            revisao_pendente_revisor_humano=len(humano),
            correcoes_a_confirmar=len(corr), aguardando_aprovacao=len(aguard), aprovadas=len(aprovadas),
            sem_arquivo_de_cena=[f"{c}:{u['k'][0]}@{u['k'][1]}" for c, u in sem_cena])
        (dst / "RESUMO_LOTES.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        st["lotes"] = dict(resumo, pasta=str(dst))
        print(f"{len(pend)} em revisão pendente ({resumo['lotes']} lotes), {len(humano)} para o revisor humano, "
              f"{len(corr)} correções a confirmar, {len(aguard)} aguardando aprovação -> {dst}")

    preservar(saida / "ESTATISTICAS.json")
    (saida / "ESTATISTICAS.json").write_text(json.dumps(st, ensure_ascii=False, indent=1, default=str) + "\n",
                                             encoding="utf-8")
    print(json.dumps({k: st[k] for k in ("texto_auditado", "leitura_consolidado", "origem",
                                         "ocorrencias_2610_por_gravidade", "revisao_linguistica_2610",
                                         "revisao_linguistica_438", "aprovacoes", "layout_2610",
                                         "arquivos_protegidos_alterados")},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
