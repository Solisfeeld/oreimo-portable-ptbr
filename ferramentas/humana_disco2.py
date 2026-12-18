#!/usr/bin/env python3
"""Fluxo de tradução humana / revisão do Disco 2 (ver traducao/disco2/humana/GUIA_DE_INTEGRACAO.md).

    python3 ferramentas/humana_disco2.py revisao CENA [--lote L.py] [--tirar-da-cena]  → revisao_humana/CENA.tsv
    python3 ferramentas/humana_disco2.py revisao --todas                               → todas as cenas pendentes
    python3 ferramentas/humana_disco2.py exportar          → humana/pendentes.tsv (índice consolidado, só leitura)
    python3 ferramentas/humana_disco2.py validar ARQ.tsv|todas [--provisorias]   → confere sem gravar nada
    python3 ferramentas/humana_disco2.py importar ARQ.tsv [--simular] [--parcial] [--sobrescrever]
    python3 ferramentas/humana_disco2.py situacao          → contagem por estado (cenas e revisão)
    python3 ferramentas/humana_disco2.py glossario         → humana/glossario_consolidado.tsv (nomes + GLOSSARIO + Records)
    python3 ferramentas/humana_disco2.py integrar LOTE.py [--simular]  → tradução do PRÓPRIO Claude: valida e grava na cena

TSV (UTF-8, tabulação, 1 linha por unidade; colunas em CAMPOS). Edita-se só `pt`, `estado` e `observacoes`.
`pt` = texto sem nome e sem 「」, como nos arquivos de cena ('＿' quebra linha, '¶' nova caixa; códigos ｛N：…｝ mantidos).
Estados: AGUARDANDO REVISÃO (provisória), APROVADA (só estas são importadas), PENDENTE DE TRADUÇÃO (pt vazio).
O importador confere, para cada linha APROVADA: cena e unidade existem; o JP é o mesmo do arquivo de cena; os códigos
do JP estão no PT; o PT não tem 「」 nem está vazio; a unidade ainda não tem PT (salvo --sobrescrever). Se houver
qualquer erro no arquivo, nada é gravado (salvo --parcial, que grava as linhas sem erro). Grava PT, ST rev1 e NT
"tradução humana (importada em AAAA-MM-DD)". Avisos de caixa/linha (auditar_caixas) são mostrados, não bloqueiam.
OREIMO_CENAS_D2=<dir> troca a pasta de cenas (usado nos testes do importador sobre uma cópia).
"""
import argparse
import collections
import csv
import datetime
import os
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402
import construir  # noqa: E402
import quebra  # noqa: E402
import oreimo_script as osc  # noqa: E402

CENAS = Path(os.environ.get("OREIMO_CENAS_D2", ROOT / "traducao" / "disco2" / "cenas"))
HUMANA = ROOT / "traducao" / "disco2" / "humana"
SAIDA = HUMANA / "pendentes.tsv"
RESERVADAS = HUMANA / "reservadas.tsv"   # cena, idx + tipo, falante, ouvinte, jp, en, es, contexto (CAMPOS_RES; sem motivo)
# (17/11, estratégia B aprovada pelo Mike) os motivos das reservas ficam num arquivo próprio: cena, idx, motivo.
# Nenhum comando deste script o regrava; `integrar` só ACRESCENTA motivos de reservas novas. Conferido antes/depois (_guarda).
MOTIVOS = HUMANA / "motivos_reservas_2610.tsv"
REVISAO = ROOT / "traducao" / "disco2" / "revisao_humana"
CAMPOS = ["cena", "idx", "tipo", "locutor_jp", "locutor_pt", "genero_locutor", "destinatario", "genero_destinatario",
          "evidencia_destinatario", "relacao", "personagens_cena", "situacao_cena", "forma_enunciado",
          "notas_linguisticas", "jp", "en", "alinhamento_en", "es", "alinhamento_es",
          "contexto_antes", "contexto_depois", "codigos", "pt", "estado", "observacoes"]
# colunas de contexto (desde 04/11): calculadas de humana/personagens.tsv, relacoes.tsv, resumos_cenas.tsv e do script JP;
# o importador as ignora (usa cena, idx, jp, pt, estado, observacoes)
TIPOS = {100: "fala", 700: "titulo", 302: "aviso"}
AGUARDANDO, APROVADA, PENDENTE = "AGUARDANDO REVISÃO", "APROVADA", "PENDENTE DE TRADUÇÃO"
PENDENTE_EXT = "PENDENTE DE TRADUÇÃO EXTERNA"   # reservadas: o Claude não traduz; vão para outra IA / tradutor
INTEGRADA = "REVISADA E INTEGRADA"              # tradução do Claude revisada e integrada (NÃO é aprovação do Mike)
MARCA_CLAUDE = "Claude: revisada e integrada"   # NT das unidades integradas por `integrar`
ND, INCERTO = "NÃO DISPONÍVEL", "ALINHAMENTO INCERTO"


def codigos(jp: str) -> str:
    c = re.findall(r"｛\d+：", jp) + [x for x in "①♪【】" if x in jp]
    if "＿" in jp:
        c.append("＿ (quebra do JP: opcional no PT)")
    if "《" in jp:
        c.append("《rubi》 (não usar no PT; traduzir o sentido)")
    return " ".join(c)


def _chave(nome):
    nome = unicodedata.normalize("NFKD", nome or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", nome)


def _nomes_en():
    f = ROOT / "traducao" / "disco2" / "nomes_aprendidos.tsv"   # JP → EN aprendido do alinhamento por id
    return {r["jp"]: r["en"] for r in csv.DictReader(open(f, encoding="utf-8"), delimiter="\t")} if f.exists() else {}


NOMES_EN = _nomes_en()


def referencias(ents, i, nomes):
    """EN e ES da unidade, o estado de cada alinhamento e observações sobre diferenças (heurísticas, sem palpite)."""
    e = ents[i]
    en = [x for x in e.en if x and x.strip()]
    es = [x for x in e.es if x and x.strip()]
    obs = []
    if not en:
        al_en = ND
    elif e.method == "id":
        al_en = "id de voz (confiável)"
    else:
        spk = [osc.split_speaker(x)[0] for x in en]
        pt_nome = nomes.get(e.speaker_jp, "") if e.speaker_jp else ""
        if e.type == 700:
            al_en = "sequência (título)"
        elif e.speaker_jp and spk[0] and unicodedata.normalize("NFKC", e.speaker_jp) == unicodedata.normalize("NFKC", spk[0]):
            al_en = "sequência (locutor confere)"
        elif e.speaker_jp is None and all(s is None for s in spk):
            al_en = "sequência (narração ↔ narração)"
        elif e.speaker_jp and spk[0] and any(k and (_chave(spk[0]) == k or _chave(spk[0]) in k or k in _chave(spk[0]))
                                             for k in (_chave(pt_nome), _chave(NOMES_EN.get(e.speaker_jp, "")))):
            al_en = "sequência (locutor confere)"
        else:
            al_en = INCERTO
            obs.append(f"EN por sequência; locutor JP={e.speaker_jp or 'narração'} × EN={spk[0] or 'narração'}")
    if len(en) > 1:
        obs.append(f"o EN junta {len(en)} falas nesta unidade")
        if al_en != ND and al_en != INCERTO and e.method != "id":
            al_en = INCERTO
    vizinhos = [ents[j] for j in (i - 1, i + 1) if 0 <= j < len(ents)]
    if en and any([x for x in v.en if x.strip()] == en for v in vizinhos):
        obs.append("o mesmo EN está na unidade vizinha (o EN juntou ou dividiu falas)")
        if al_en != INCERTO:
            al_en = INCERTO
    if en and len(e.jp) >= 20:
        corpo = sum(len(osc.split_speaker(x)[1]) for x in en)
        if corpo < 0.6 * len(e.jp):
            obs.append("EN bem mais curto que o JP (possível resumo ou corte no EN)")
    if not es:
        al_es = ND
    elif al_en == INCERTO or len(es) != len(en):
        al_es = INCERTO
    else:
        al_es = "pelo texto EN"
    return " ‖ ".join(en) or ND, al_en, " ‖ ".join(es) or ND, al_es, obs


AUTO = ("depende de tradução humana", "EN ", "o EN ", "o mesmo EN", "locutor sem nome PT")


def _notas_humanas(r):
    """Observações de uma linha anterior que não são geradas automaticamente (as automáticas são recalculadas)."""
    if not r or r.get("estado") == PENDENTE:
        return []
    return [x for x in (r.get("observacoes") or "").split("; ") if x and not x.startswith(AUTO)]


def contexto(ents, i, passo):
    fmt = lambda x: f"@{x.idx} {x.speaker_jp or x.kind}: {x.jp}" + (f" → {x.pt}" if x.pt else "")
    idx = [i - 3, i - 2, i - 1] if passo < 0 else [i + 1, i + 2, i + 3]
    return " ‖ ".join(fmt(ents[j]) for j in idx if 0 <= j < len(ents))


# ------------------------------------------------------------------ contexto narrativo (só o verificável)
ND_ = "NÃO DETERMINADO"


def _tabela(nome, chave):
    f = HUMANA / nome
    return {tuple(r[c] for c in chave) if len(chave) > 1 else r[chave[0]]: r
            for r in csv.DictReader(open(f, encoding="utf-8"), delimiter="\t")} if f.exists() else {}


PERSONAGENS = _tabela("personagens.tsv", ["jp"])
RELACOES = _tabela("relacoes.tsv", ["a", "b"])
RESUMOS = _tabela("resumos_cenas.tsv", ["cena"])
ROTAS = {"_AASTARTPOINT": "início", "_AKYO": "abertura comum", "_BKIR": "rota Kirino", "_CKUR": "rota Kuroneko",
         "_DSAO": "rota Saori", "_EMAN": "rota Manami", "_FAYA": "rota Ayase", "_GSEN": "rota Sena",
         "_IYAM": "rota das irmãs da Kuroneko (Hinata e Tamaki)", "_JDAI": "rota do Daisuke (\"consultório\")",
         "_KIFK": "rota IF da Kanako", "_LTAM": "rota da Tamaki"}
# vocativos: nome/tratamento → personagem (alguns dependem de quem fala)
VOCATIVOS = {"京介": "京介", "京ちゃん": "京介", "きょうちゃん": "京介", "高坂": "京介", "桐乃": "桐乃", "黒猫": "黒猫",
             "瑠璃": "黒猫", "沙織": "沙織", "麻奈実": "麻奈実", "まなみ": "麻奈実", "あやせ": "あやせ", "加奈子": "加奈子",
             "瀬菜": "瀬菜", "日向": "日向", "珠希": "珠希", "香織": "香織", "赤城": "赤城", "ブリジット": "ブリジット"}
VOC_POR_LOCUTOR = {("桐乃", "兄貴"): "京介", ("桐乃", "あんた"): None, ("黒猫", "先輩"): "京介", ("瀬菜", "先輩"): "京介",
                   ("珠希", "おにぃちゃん"): "京介", ("日向", "高坂くん"): "京介", ("京介", "親父"): "大介",
                   ("京介", "お袋"): "佳乃", ("桐乃", "お父さん"): "大介", ("桐乃", "お母さん"): "佳乃",
                   ("大介", "母さん"): "佳乃", ("佳乃", "お父さん"): "大介", ("佳乃", "あなた"): "大介"}
PRONOMES = {"1ª pessoa": ["俺", "オレ", "僕", "ボク", "私", "わたし", "わたくし", "あたし", "あたい", "拙者", "うち"],
            "2ª pessoa": ["あんた", "お前", "おまえ", "君", "きみ", "あなた", "貴様", "てめえ", "テメー", "おぬし"],
            "tratamento": ["さん", "くん", "ちゃん", "先輩", "兄貴", "お兄ちゃん", "おにぃちゃん", "兄さん", "様", "殿", "氏", "先生"],
            "plural": ["たち", "達", "みんな", "二人", "ふたり", "お前ら", "あんたら", "私達", "あたしたち", "俺たち"]}


def _genero(jp):
    if not jp:
        return ""
    r = PERSONAGENS.get(jp)
    return r["genero"] if r else ND_


def _relacao(a, b):
    if not a or not b or a == b:
        return ""
    r = RELACOES.get((a, b)) or RELACOES.get((b, a))
    return r["relacao"] if r else ""


def _narrador_jp(cena, ents):
    """Narrador da cena: o registrado no resumo (cenas lidas) ou 京介 quando a narração usa 俺 com clareza; senão None."""
    r = RESUMOS.get(cena)
    if r and r.get("narrador"):
        return r["narrador"], "registrado no resumo da cena"
    c = collections.Counter(p_ for e in ents if e.type == 100 and e.speaker_jp is None
                            for p_ in ("俺", "あたし", "私", "わたし", "僕") for _ in range(e.jp.count(p_)))
    if c and c.most_common(1)[0][0] == "俺" and c["俺"] >= 3 and c["俺"] >= 3 * (sum(c.values()) - c["俺"]):
        return "京介", f"narração com 俺 ({dict(c.most_common(3))})"
    if c and c["俺"] >= 1 and sum(c.values()) == c["俺"]:
        return "京介", f"narração com 俺 e nenhum outro pronome de 1ª pessoa ({dict(c)})"
    return None, f"1ª pessoa na narração: {dict(c.most_common(3)) or 'nenhuma'}"


def _narrador(ents):
    c = collections.Counter()
    for e in ents:
        if e.type == 100 and e.speaker_jp is None:
            for p_ in ("俺", "あたし", "私", "わたし", "僕"):
                c[p_] += e.jp.count(p_)
    if not c:
        return "narração sem pronome de 1ª pessoa"
    (top, n), = c.most_common(1)
    resto = sum(c.values()) - n
    alvo = {"俺": "provável Kyousuke (俺)", "あたし": "1ª pessoa feminina (あたし): conferir quem narra"}.get(top)
    if alvo and n >= 3 and n >= 3 * max(resto, 1) - (0 if resto else 2):
        return f"narração em 1ª pessoa: {alvo} ({dict(c.most_common(3))})"
    return f"narrador {ND_} (1ª pessoa na narração: {dict(c.most_common(3))})"


def _contexto_cena(cena, ents):
    rota = next((v for k, v in ROTAS.items() if cena.startswith(k)), ND_)
    tit = next((e for e in ents if e.type == 700), None)
    loc = collections.Counter(e.speaker_jp for e in ents if e.speaker_jp)
    pres = ", ".join(f"{PERSONAGENS.get(j, {}).get('pt') or j} ({PERSONAGENS.get(j, {}).get('genero', ND_)})"
                     for j, _n in loc.most_common())
    res = RESUMOS.get(cena)
    nj, ev = _narrador_jp(cena, ents)
    narr = f"narrador: {PERSONAGENS[nj]['pt']} ({ev})" if nj else f"narrador {ND_} ({ev})"
    sit = f"{rota}; título: {tit.jp + (' → ' + tit.pt if tit.pt else '') if tit else '—'}; {narr}; " + \
          (f"resumo ({res['leitura']}): {res['resumo']}" if res else "resumo: cena ainda não lida (NÃO DETERMINADO)")
    return "locutores na cena: " + (pres or "—") + " (só quem fala; personagens mudos não são listados)", sit


def _vocativo(e):
    jp = re.sub(r"｛\d+：|｝", "", e.jp)
    cands = []
    for termo in list(VOCATIVOS) + [t_ for (s, t_) in VOC_POR_LOCUTOR if s == e.speaker_jp]:
        if re.match(rf"^[…―ー　]*{re.escape(termo)}(さん|くん|ちゃん|先輩|氏)?[、。！？…―っッー～　]", jp) or \
                re.search(rf"[、。！？…]　?{re.escape(termo)}(さん|くん|ちゃん|先輩)?[！？。…っッー～]*$", jp):
            alvo = VOC_POR_LOCUTOR.get((e.speaker_jp, termo), VOCATIVOS.get(termo))
            if alvo and alvo != e.speaker_jp:
                cands.append((alvo, termo))
    return cands[0] if cands else None


def _destinatario(ents, i):
    e = ents[i]
    if e.type == 700:
        return "—", "título de cena"
    if e.type == 302:
        return "o jogador", "aviso de sistema"
    if e.speaker_jp is None:
        if e.jp.startswith("（") or e.jp.startswith("("):
            return "—", "pensamento"
        return "—", "narração (monólogo do narrador, não é fala dirigida)"
    if e.speaker_jp in ("きりりん", "くろにゃん") and not any(x.speaker_jp in ("京介",) for x in ents):
        v = _vocativo(e)
        if not v:
            return "o jogador (e a outra fada)", "Teatro: as fadas falam com o jogador; réplicas entre elas também"
    v = _vocativo(e)
    if v:
        return v[0], f"vocativo no JP: 「{v[1]}」"
    janela = [x for x in ents[max(0, i - 4):i + 5] if x.type == 100 and x.speaker_jp and "＆" not in x.speaker_jp]
    locs = {x.speaker_jp for x in janela}
    if len(locs) == 2 and e.speaker_jp in locs:
        outro = (locs - {e.speaker_jp}).pop()
        return outro, f"provável: diálogo alternado só entre {e.speaker_jp} e {outro} nas falas vizinhas (±4)"
    if len(locs) <= 1:
        return ND_, "não há outro locutor nas falas vizinhas (pode falar com alguém calado, consigo ou com o grupo)"
    return ND_, f"mais de dois locutores nas falas vizinhas ({'、'.join(sorted(locs))})"


def _forma(e):
    jp = e.jp.rstrip("｝")
    if e.type == 700:
        return "título"
    if e.type == 302:
        return "aviso de sistema"
    if e.speaker_jp is None:
        return "pensamento" if jp.startswith(("（", "(")) else "narração"
    if re.fullmatch(r"[…―ー！？!?・、。　\s～〜っッ]+", jp):
        return "reação sem palavras (pontuação)"
    if jp.endswith(("？", "?", "か", "の？")) or "？" in jp[-3:]:
        return "pergunta (pela pontuação)"
    if jp.endswith(("！", "!", "！！")) or "！" in jp[-3:]:
        return "exclamação (pela pontuação)"
    return "afirmação/fala (intenção: ver contexto)"


def _notas(e):
    jp = re.sub(r"《[^：》]*：([^》]*)》", "", e.jp)
    achados = []
    jp_ = jp.replace("さんきゅ", "")
    for cls, lst in PRONOMES.items():
        ach = [x for x in lst if x in jp_]
        if ach:
            achados.append(f"{cls}: {'、'.join(ach)}")
    if e.type == 100 and e.speaker_jp and not any(a.startswith(("1ª", "2ª")) for a in achados) \
            and not any(n in jp for n in VOCATIVOS) and len(jp) > 6:
        achados.append("sujeito/objeto omitidos (sem pronome nem nome)")
    fem = [x for x in ("わよ", "かしら", "のよ", "だわ", "ですわ") if x in jp]
    mas = [x for x in ("だぜ", "だぞ", "ぜ！", "ぞ！") if x in jp]
    if fem:
        achados.append(f"partículas de registro feminino: {'、'.join(fem)}")
    if mas:
        achados.append(f"partículas de registro masculino: {'、'.join(mas)}")
    return "; ".join(achados)


# (07/11) a coluna `motivo` foi retirada de reservadas.tsv pelo Mike: a reserva é identificada só por (cena, idx).
# Arquivos antigos com `motivo` (10 colunas, ou o formato cena/idx/motivo) continuam legíveis; nunca é recriada.
CAMPOS_RES = ["cena", "idx", "tipo", "falante", "ouvinte", "jp", "en", "es", "contexto"]
CAMPOS_RES_ANTIGO = ["cena", "idx", "motivo", "tipo", "falante", "ouvinte", "jp", "en", "es", "contexto"]
PREFIXO_MOTIVO = "depende de tradução humana"
NSA = "NÃO SE APLICA"


def _ler_reservadas():
    """Linhas de humana/reservadas.tsv. Formato atual: CAMPOS_RES (sem motivo), gravado por este script em TSV puro ou
    por planilha com aspas de CSV ("…""…"); também lê os antigos (CAMPOS_RES_ANTIGO e cena/idx/motivo com aspas).
    TSV puro = cabeçalho conhecido e nenhuma célula no padrão de escape de planilha; senão, decodifica as aspas.
    Em qualquer caso as chaves (cena, idx) e o número de linhas são conferidos contra o split simples por tab."""
    if not RESERVADAS.exists():
        return []
    texto = open(RESERVADAS, encoding="utf-8").read().lstrip("\ufeff")
    ls = texto.splitlines()
    cab = ls[0].split("\t")
    escape = any(len(c) > 1 and c[0] == c[-1] == '"' and '""' in c for ln in ls[1:] for c in ln.split("\t"))
    puro = cab in (CAMPOS_RES, CAMPOS_RES_ANTIGO) and not escape
    linhas = list(csv.DictReader(ls, delimiter="\t", **({"quoting": csv.QUOTE_NONE} if puro else {})))
    brutas = [ln.split("\t")[:2] for ln in ls[1:] if ln]
    if [[r["cena"], r["idx"]] for r in linhas] != brutas:
        raise SystemExit(f"{RESERVADAS}: leitura com aspas de CSV não preserva as chaves (cena, idx) linha a linha")
    return linhas


def _gravar_reservadas(linhas):
    """(17/11) ANTES: gravava sempre CAMPOS_RES, apagando sem aviso qualquer outra coluna (ex.: `motivo`). Agora grava o
    cabeçalho que o arquivo JÁ tem (mais as colunas de CAMPOS_RES que faltarem, ao fim) e confere que nenhuma chave
    (cena, idx) nem nenhuma célula preenchida de coluna fora de CAMPOS_RES se perdeu."""
    cab = []
    if RESERVADAS.exists():
        cab = open(RESERVADAS, encoding="utf-8").read().lstrip("\ufeff").split("\n", 1)[0].split("\t")
    cab = cab + [c for c in CAMPOS_RES if c not in cab] if cab else list(CAMPOS_RES)
    antes = {(r["cena"], r["idx"]): r for r in _ler_reservadas()} if RESERVADAS.exists() else {}
    with open(RESERVADAS, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cab, delimiter="\t", lineterminator="\n", extrasaction="ignore",
                           restval="", quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(linhas)
    depois = {(r["cena"], r["idx"]): r for r in _ler_reservadas()}
    faltam = set(antes) - set(depois)
    extras = [c for c in cab if c not in CAMPOS_RES]
    perdidas = [(k, c) for k, r in antes.items() if k in depois for c in extras if (r.get(c) or "") and depois[k].get(c) != r.get(c)]
    if faltam or perdidas:
        raise SystemExit(f"{RESERVADAS}: gravação perderia dados (chaves: {sorted(faltam)[:5]}; células: {perdidas[:5]})")


_MOTIVOS_HIST = None


def _motivos_historicos():
    """Motivos já registrados em humana/pendentes.tsv ("depende de tradução humana: …"). Usados só quando
    reservadas.tsv não tem a coluna `motivo`, para que exportar/revisao não apaguem um registro existente; nada é
    inventado (sem registro → motivo vazio)."""
    global _MOTIVOS_HIST
    if _MOTIVOS_HIST is None:
        _MOTIVOS_HIST = {}
        if SAIDA.exists():
            for r in _ler(SAIDA):
                obs = r.get("observacoes") or ""
                if len(obs) > 1 and obs[0] == obs[-1] == '"':      # célula salva por planilha com aspas de CSV
                    obs = next(csv.reader([obs], delimiter="\t"))[0]
                for o in obs.split("; "):
                    if o.startswith(PREFIXO_MOTIVO + ": "):
                        _MOTIVOS_HIST[(r["cena"], int(r["idx"]))] = o.split(": ", 1)[1]
    return _MOTIVOS_HIST


def _reservadas():
    """{(cena, idx): motivo}. A reserva vale pela chave; motivo = coluna `motivo` (formato antigo), senão o registro
    histórico de pendentes.tsv, senão vazio. Nunca exige a coluna."""
    linhas = _ler_reservadas()
    arq = _ler_motivos()
    hist = _motivos_historicos() if linhas and "motivo" not in linhas[0] and not arq else {}
    out = {}
    for r in linhas:
        k = (r["cena"], int(r["idx"]))
        out[k] = r["motivo"] if "motivo" in r else arq.get(k, hist.get(k, ""))
    return out


def _ler_motivos():
    """{(cena, idx): motivo} de humana/motivos_reservas_2610.tsv (estratégia B), ou {} se não existir."""
    if not MOTIVOS.exists():
        return {}
    return {(r["cena"], int(r["idx"])): r["motivo"] for r in
            csv.DictReader(open(MOTIVOS, encoding="utf-8").read().lstrip("\ufeff").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)}


def _guarda(acao):
    """(17/11) Conferência de integridade das reservas antes/depois de todo comando que grava: as chaves de reservadas.tsv e
    as do arquivo de motivos têm de coincidir e nenhum motivo pode estar vazio; o arquivo de motivos só pode crescer (por
    `integrar`), nunca mudar o que já tem. Devolve um retrato para comparar depois."""
    import hashlib
    res = {(r["cena"], int(r["idx"])) for r in _ler_reservadas()}
    mot = _ler_motivos()
    if MOTIVOS.exists():
        if set(mot) != res:
            raise SystemExit(f"[{acao}] reservadas.tsv ({len(res)}) × {MOTIVOS.name} ({len(mot)}): chaves diferentes — nada gravado")
        vaz = [k for k, v in mot.items() if not v.strip()]
        if vaz:
            raise SystemExit(f"[{acao}] {len(vaz)} motivos vazios em {MOTIVOS.name} — nada gravado")
    return dict(res=res, mot=dict(mot), sha=hashlib.sha256(MOTIVOS.read_bytes()).hexdigest() if MOTIVOS.exists() else None)


def _guarda_depois(acao, antes, novas=()):
    depois = _guarda(acao)
    perdidas = antes["res"] - depois["res"]
    alteradas = [k for k, v in antes["mot"].items() if depois["mot"].get(k) != v]
    if perdidas or alteradas or (not novas and antes["sha"] != depois["sha"]):
        raise SystemExit(f"[{acao}] INTEGRIDADE: reservas perdidas {sorted(perdidas)[:5]}, motivos alterados {alteradas[:5]}")
    print(f"[{acao}] reservas conferidas: {len(depois['res'])} chaves, {len(depois['mot'])} motivos (nenhuma perda)")


def _gen_maiusc(g):
    g = (g or "").strip()
    if g.startswith("masculino"):
        return "MASCULINO"
    if g.startswith("feminino"):
        return "FEMININO" + (" (grupo)" if "grupo" in g else "")
    if g.startswith("misto"):
        return "MISTO (grupo)"
    return "GÊNERO NÃO DETERMINADO"


def _pessoa(jp):
    """'Nome (MASCULINO)' a partir de personagens.tsv; nome sem gênero confirmado → 'Nome (GÊNERO NÃO DETERMINADO)'."""
    r = PERSONAGENS.get(jp)
    if not r:
        return f"{jp} (GÊNERO NÃO DETERMINADO)" if jp else ND_
    return f"{r['pt']} ({_gen_maiusc(r['genero'])})"


DIVERG_RES = {}


def enriquecer_reservadas(cenas=None):
    """Completa humana/reservadas.tsv com tipo, FALANTE, OUVINTE (nome + gênero confirmado), JP, EN, ES e CONTEXTO, a
    partir dos mesmos dados das planilhas de revisão (scripts, personagens.tsv, alinhamento EN/ES, resumos). Preserva
    cena e idx; só recalcula as cenas pedidas (todas, se None). Grava CAMPOS_RES (sem motivo: não é recriada)."""
    linhas = _ler_reservadas()
    if not linhas:
        return 0
    nomes, reserv = construir.load_names(disco="2"), _reservadas()
    por_cena = collections.defaultdict(list)
    for r in linhas:
        por_cena[r["cena"]].append(r)
    n = preenchidos = 0
    for cena, rs in por_cena.items():
        if cenas is not None and cena not in cenas and all(r.get("jp") for r in rs):
            continue
        f = CENAS / f"{cena}.txt"
        if not f.exists():
            continue
        _, ents = tradfile.parse(f)
        pos = {e.idx: i for i, e in enumerate(ents)}
        for r in rs:
            i = pos.get(int(r["idx"]))
            if i is None:
                continue
            e, L = ents[i], linha(cena, ents, i, nomes, reserv)
            if e.type in (700, 302) or L["tipo"] in ("título", "aviso", "escolha"):
                falante, ouvinte = f"{NSA} ({L['tipo']})", NSA
            elif e.speaker_jp:
                falante = f"{_pessoa(e.speaker_jp)} — fala"
                ouvinte = L["destinatario"]
            else:
                narr = _narrador_jp(cena, ents)[0]
                falante = f"{_pessoa(narr)} — narração/pensamento" if narr else f"{ND_} (narração)"
                ouvinte = NSA + " (narração/pensamento)"
            if ouvinte not in (NSA,) and not ouvinte.startswith(NSA):
                d_jp = _destinatario(ents, i)[0]
                ouvinte = _pessoa(d_jp) if d_jp in PERSONAGENS else (
                    "Kyousuke (MASCULINO) — o jogador" if str(d_jp).startswith("o jogador") else
                    NSA if d_jp == "—" else ND_)
            ctx = [f"{ROTAS.get(cena[:5], cena[:5])}, cena {cena} @{r['idx']}",
                   L["situacao_cena"], f"forma: {L['forma_enunciado']}" if L["forma_enunciado"] else "",
                   f"evidência do ouvinte: {L['evidencia_destinatario']}" if L["evidencia_destinatario"] else "",
                   f"relação: {L['relacao']}" if L["relacao"] else "",
                   f"personagens da cena: {L['personagens_cena']}" if L["personagens_cena"] else "",
                   f"antes: {L['contexto_antes']}", f"depois: {L['contexto_depois']}"]
            novo = dict(tipo=L["tipo"], falante=falante, ouvinte=ouvinte, jp=e.jp,
                        en=L["en"] or "NÃO DISPONÍVEL", es=L["es"] or "NÃO DISPONÍVEL",
                        contexto=" | ".join(x.replace("\t", " ").replace("\n", " ") for x in ctx if x))
            for k in ("jp", "en", "es"):
                novo[k] = novo[k].replace("\t", " ").replace("\n", "＿")
            # (17/11) ANTES: r.update(novo) — recalculava e SOBRESCREVIA EN/ES/contexto já preenchidos (ensaio de 17/11: 47 EN
            # e 5 ES reescritos). Agora só completa campos vazios; o que já existe fica e a divergência é só contada.
            for k, v in novo.items():
                if not (r.get(k) or "").strip():
                    r[k] = v
                    preenchidos += 1
                elif r[k] != v:
                    DIVERG_RES[k] = DIVERG_RES.get(k, 0) + 1
            n += 1
    if preenchidos:              # (17/11) nada a completar → o arquivo não é regravado (fica byte a byte como está)
        _gravar_reservadas(linhas)
    return n


_CTX_CENA = {}


def linha(cena, ents, i, nomes, reserv, pt="", estado=None, extra=()):
    e = ents[i]
    en, al_en, es, al_es, obs = referencias(ents, i, nomes)
    if cena not in _CTX_CENA:
        _CTX_CENA[cena] = _contexto_cena(cena, ents) + (_narrador_jp(cena, ents)[0],)
    pres, sit, narrador = _CTX_CENA[cena]
    dest, evid = _destinatario(ents, i)
    nome_dest = PERSONAGENS.get(dest, {}).get("pt") or dest
    g_dest = _genero(dest) if dest in PERSONAGENS else ("" if dest in ("—",) else ND_ if dest == ND_ else
                                                         "conforme o jogador (Kyousuke: masculino)" if dest.startswith("o jogador") else ND_)
    obs = list(extra) + obs
    if (cena, e.idx) in reserv:
        obs.insert(0, PREFIXO_MOTIVO + (": " + reserv[(cena, e.idx)] if reserv[(cena, e.idx)] else ""))
        # (17/11) ANTES: `pt = ""` — apagava o PT de toda unidade reservada nas planilhas/índices, mesmo traduzida (e, com
        # `revisao --tirar-da-cena`, a tradução saía da cena e não ia para a planilha: perda real). Agora o PT recebido é
        # mantido; a distinção da reserva continua no estado e na observação, e `revisao` não aceita PT de lote do Claude
        # para unidade reservada (ver revisao).
    if e.speaker_jp and e.speaker_jp not in nomes:
        obs.append("locutor sem nome PT em traducao/disco2/nomes.tsv")
    if (cena, e.idx) in reserv and estado != APROVADA and not pt:
        estado = PENDENTE_EXT
    return dict(cena=cena, idx=e.idx, tipo=TIPOS.get(e.type, e.kind), locutor_jp=e.speaker_jp or "",
                locutor_pt=nomes.get(e.speaker_jp, "") if e.speaker_jp else "",
                genero_locutor=_genero(e.speaker_jp) if e.speaker_jp else (
                    "—" if e.type in (700, 302) else
                    f"{_genero(narrador)} (narrador: {PERSONAGENS[narrador]['pt']})" if narrador else f"{ND_} (narrador não determinado)"),
                destinatario=f"{nome_dest} ({dest})" if dest in PERSONAGENS else nome_dest,
                genero_destinatario=g_dest, evidencia_destinatario=evid,
                relacao=_relacao(e.speaker_jp, dest if dest in PERSONAGENS else None),
                personagens_cena=pres, situacao_cena=sit, forma_enunciado=_forma(e), notas_linguisticas=_notas(e),
                jp=e.jp, en=en, alinhamento_en=al_en,
                es=es, alinhamento_es=al_es, contexto_antes=contexto(ents, i, -1), contexto_depois=contexto(ents, i, 1),
                codigos=codigos(e.jp), pt=pt, estado=estado or (AGUARDANDO if pt else PENDENTE),
                observacoes="; ".join(dict.fromkeys(o for o in obs if o)))


def _gravar(arq, linhas):
    arq.parent.mkdir(parents=True, exist_ok=True)
    with open(arq, "w", encoding="utf-8", newline="") as fh:
        # TSV puro (sem aspas de CSV): abre igual em planilha "sem delimitador de texto"; campo com tab/quebra = erro
        w = csv.DictWriter(fh, fieldnames=CAMPOS, delimiter="\t", lineterminator="\n", extrasaction="ignore",
                           quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(linhas)


def _ler(arq):
    """TSV puro (sem aspas de CSV). Uma planilha salva com "delimitador de texto" volta com aspas: _conferir acusa."""
    texto = open(arq, encoding="utf-8").read().lstrip("\ufeff")
    return list(csv.DictReader(texto.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))


def exportar():
    """Índice consolidado: todas as unidades sem PT no arquivo de cena, com o estado e a PT provisória da revisão."""
    nomes, reserv, linhas = construir.load_names(disco="2"), _reservadas(), []
    for f in sorted(CENAS.glob("*.txt")):
        _s, ents = tradfile.parse(f)
        rev = {}
        if (REVISAO / f"{f.stem}.tsv").exists():
            rev = {int(r["idx"]): r for r in _ler(REVISAO / f"{f.stem}.tsv")}
        for i, e in enumerate(ents):
            if e.pt:
                continue
            r = rev.get(e.idx, {})
            linhas.append(linha(f.stem, ents, i, nomes, reserv, r.get("pt", ""), r.get("estado") or None,
                                _notas_humanas(r)))
    _gravar(SAIDA, linhas)
    c = collections.Counter(x["estado"] for x in linhas)
    print(f"{len(linhas)} unidades sem PT nas cenas, em {len({x['cena'] for x in linhas})} cenas -> {SAIDA}: {dict(c)}")


def revisao(cena, lote=None, tirar_da_cena=False):
    """Gera/atualiza revisao_humana/<CENA>.tsv. Linhas APROVADAS não são tocadas; PT provisória vem do lote, do TSV
    anterior ou (--tirar-da-cena) do arquivo de cena. Não grava PT no arquivo de cena."""
    import runpy
    nomes, reserv = construir.load_names(disco="2"), _reservadas()
    prov, notas = {}, {}
    if lote:
        d = runpy.run_path(lote)["T"].get(cena, {})
        prov = {int(k): v for k, v in d.get("pt", {}).items()}
        notas = {int(k): v for k, v in d.get("nt", {}).items()}
    p = CENAS / f"{cena}.txt"
    s, ents = tradfile.parse(p)
    arq = REVISAO / f"{cena}.tsv"
    antigas = {int(r["idx"]): r for r in _ler(arq)} if arq.exists() else {}
    linhas, tiradas = [], 0
    for i, e in enumerate(ents):
        if e.pt and not tirar_da_cena:
            continue
        a = antigas.get(e.idx)
        extra = [notas[e.idx]] if e.idx in notas else ([e.nt] if tirar_da_cena and e.nt else [])
        if a and a.get("estado") == APROVADA:
            linhas.append(linha(cena, ents, i, nomes, {}, a["pt"], APROVADA, _notas_humanas(a)))
            continue
        if a and not extra:
            extra = _notas_humanas(a)
        lote_pt = "" if (cena, e.idx) in reserv else prov.get(e.idx)        # reserva: PT de lote do Claude não entra
        pt = lote_pt or (e.pt if tirar_da_cena else "") or (a["pt"] if a else "")
        linhas.append(linha(cena, ents, i, nomes, reserv, pt, None, extra))
        if tirar_da_cena and e.pt:
            e.pt, e.st, e.nt = "", "", ""
            tiradas += 1
    if linhas:
        _gravar(arq, linhas)
    elif arq.exists():
        arq.unlink()                                   # cena sem unidade pendente: a planilha sai do pacote
    if tiradas:
        p.write_text(tradfile.render(s, ents), encoding="utf-8")
    c = collections.Counter(x["estado"] for x in linhas)
    print(f"{arq.name}: {dict(c)}" + (f"; {tiradas} PT tiradas do arquivo de cena" if tiradas else ""))


def _conferir(rows, sobrescrever):
    """→ (por_cena {cena: (s, ents, [(e, r)])}, erros, avisos)."""
    por, erros, avisos = {}, [], []
    for r in rows:
        cena = r.get("cena", "")
        if cena not in por:
            p = CENAS / f"{cena}.txt"
            if not p.exists():
                erros.append((cena, r.get("idx"), "cena inexistente"))
                continue
            s, ents = tradfile.parse(p)
            por[cena] = (s, ents, [])
        s, ents, ok = por[cena]
        try:
            idx = int(r["idx"])
        except (TypeError, ValueError):
            erros.append((cena, r.get("idx"), "idx não numérico"))
            continue
        e = next((x for x in ents if x.idx == idx), None)
        pt = (r.get("pt") or "").strip()
        if e is None:
            erros.append((cena, idx, "unidade inexistente"))
        elif e.jp != r.get("jp"):
            erros.append((cena, idx, "JP diferente do arquivo de cena (não edite a coluna jp)"))
        elif not pt:
            erros.append((cena, idx, "APROVADA com pt vazio"))
        elif len(pt) > 1 and pt[0] == pt[-1] == '"' and '""' in pt:
            erros.append((cena, idx, 'pt com aspas de CSV ("…""…"): salve a planilha sem delimitador de texto'))
        elif "「" in pt or "」" in pt:
            erros.append((cena, idx, "pt com 「」 (escreva só o texto, sem nome e sem 「」)"))
        elif _truncada(e.jp, pt, e.pt):
            # (17/11) causa das 7 falas cortadas do D2 (09/11): uma tabela de aprovação mostrava só o trecho alterado com
            # "..." e esse trecho foi integrado como se fosse a fala inteira. Agora é recusado.
            erros.append((cena, idx, f"PT parece TRECHO de fala (truncado): {_truncada(e.jp, pt, e.pt)}"))
        elif [c for c in re.findall(r"｛\d+：", e.jp) if pt.count(c) < e.jp.count(c)] or \
                [c for c in "①♪" if c in e.jp and c not in pt] or pt.count("｛") != pt.count("｝"):
            falt = [c for c in re.findall(r"｛\d+：", e.jp) if pt.count(c) < e.jp.count(c)] + \
                   [c for c in "①♪" if c in e.jp and c not in pt]
            erros.append((cena, idx, f"códigos do JP ausentes/desbalanceados no PT: {falt or '｛｝'}"))
        elif e.pt and not sobrescrever and e.pt != pt:
            erros.append((cena, idx, "já tem PT diferente no arquivo de cena (use --sobrescrever se for intencional)"))
        else:
            ok.append((e, r))
            if e.type == 100:
                sp = e.speaker_jp is not None
                boxes = construir.layout(pt, sp)
                g = construir._LAYOUT.n_lines(pt.split(), sp) if "¶" not in pt and "＿" not in pt else 0
                sig = quebra.auditar(boxes, g)
                if sig:
                    avisos.append((cena, idx, f"caixas: {'; '.join(sig)} → {' ¶ '.join('＿'.join(b) for b in boxes)}"))
    return por, erros, avisos


_ABRE_JP = ("…", "‥", "・", "―", "─", "ー", "～", "〜", "。", "、", "　", "っ", "ッ", "！", "？", "!", "?")


def _razao(jp, pt):
    j = len(re.sub(r"[…‥・―─　 、。！？!?「」]", "", jp)); p = len(re.sub(r"[.…!? ,]", "", pt))
    return p / max(j, 1)


def _truncada(jp, pt, pt_atual=""):
    """motivo (str) se o PT parece um TRECHO cortado de fala. Assinatura das 7 falas cortadas do D2 (09/11): começa com
    reticências, o JP não começa com pausa/reticência/ofego, e o PT é curto para o JP (< 1,4 × os caracteres do JP; as
    traduções completas ficam acima disso). Calibrada em 17/11: pega 7/7 truncadas, 0 das 7 completas e 0 das 18.986
    unidades traduzidas da F14. Também: pedaço estrito (< 70 %) do PT que a unidade já tem."""
    p = pt.lstrip()
    if (p.startswith("...") or p.startswith("…")) and not jp.lstrip("「『（(").startswith(_ABRE_JP) and _razao(jp, pt) < 1.4:
        return f"começa com reticências, o JP não, e o PT é curto para o JP (razão {_razao(jp, pt):.2f})"
    if pt_atual and pt != pt_atual and pt.strip(" .…") and pt.strip(" .…") in pt_atual and len(pt) < 0.7 * len(pt_atual):
        return "é pedaço do PT atual"
    return ""


def _aprovadas(arq):
    return [r for r in _ler(arq) if (r.get("estado") or "").strip().upper() == APROVADA]


def validar(arq, provisorias=False):
    rows = _aprovadas(arq) if not provisorias else \
        [r for r in _ler(arq) if (r.get("estado") or "").strip().upper() in (APROVADA, AGUARDANDO)]
    _por, erros, avisos = _conferir(rows, False)
    print(f"{arq}: {len(rows)} {'com PT (aprovadas + aguardando)' if provisorias else 'APROVADAS'}; erros: {len(erros)}; "
          f"avisos de caixa: {len(avisos)}")
    for x in erros + avisos:
        print("  ", *x)
    return 1 if erros else 0


def importar(arq, simular=False, sobrescrever=False, parcial=False):
    g0 = _guarda("importar")
    rows = _aprovadas(arq)
    por, erros, avisos = _conferir(rows, sobrescrever)
    hoje = datetime.date.today().isoformat()
    gravar = not simular and (parcial or not erros)
    n = 0
    for cena, (s, ents, ok) in por.items():
        for e, r in ok:
            if e.pt == r["pt"].strip():
                continue
            e.pt, e.st = r["pt"].strip(), "rev1"
            obs = [x for x in (r.get("observacoes") or "").split("; ") if x and not x.startswith("depende de")]
            e.nt = (e.nt + " | " if e.nt else "") + f"tradução humana (importada em {hoje})" + \
                   (f"; {'; '.join(obs)}" if obs else "")
            n += 1
        if gravar and ok:
            (CENAS / f"{cena}.txt").write_text(tradfile.render(s, ents), encoding="utf-8")
    _guarda_depois("importar", g0)
    motivo = " (simulação: nada gravado)" if simular else ("" if gravar else " (há erros: nada gravado; corrija ou use --parcial)")
    print(f"APROVADAS: {len(rows)}; prontas: {n}; erros: {len(erros)}; avisos de caixa: {len(avisos)}{motivo}")
    for x in erros + avisos:
        print("  ", *x)
    return 1 if erros else 0


def glossario():
    """humana/glossario_consolidado.tsv: nomes (comuns e do Disco 2), as tabelas de termos do GLOSSARIO.md (todas as
    seções, Disco 1 e Disco 2) e os nomes de Record do Disco 2 (envpsp.tsv). Só termos — nenhuma fala do Disco 1."""
    linhas = []
    for arq, origem in ((ROOT / "traducao" / "nomes.tsv", "nomes (comum aos 2 discos)"),
                        (ROOT / "traducao" / "disco2" / "nomes.tsv", "nomes do Disco 2")):
        for r in csv.DictReader(open(arq, encoding="utf-8"), delimiter="\t"):
            linhas.append(dict(jp=r["jp"], pt=r["pt"], origem=origem, nota=r.get("nota", "")))
    secao = ""
    for ln in (ROOT / "GLOSSARIO.md").read_text(encoding="utf-8").splitlines():
        if ln.startswith("## "):
            secao = ln[3:].strip()
        elif ln.startswith("| ") and not ln.startswith("|---"):
            cel = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cel) >= 2 and cel[0] not in ("JP", "termo", "Termo", "Personagem", "Elemento") and not set(cel[0]) <= set("-: "):
                linhas.append(dict(jp=cel[0], pt=cel[1], origem=f"GLOSSARIO.md — {secao}", nota=" | ".join(cel[2:])))
    for r in csv.DictReader(open(ROOT / "traducao" / "disco2" / "sistema" / "envpsp.tsv", encoding="utf-8"), delimiter="\t"):
        if r["pt"] and "Records" in r.get("nt", ""):
            linhas.append(dict(jp=r["jp"], pt=r["pt"], origem=f"interface do Disco 2 (envpsp token {r['token']})", nota=r["nt"]))
    out = HUMANA / "glossario_consolidado.tsv"
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["jp", "pt", "origem", "nota"], delimiter="\t", lineterminator="\n",
                           quoting=csv.QUOTE_NONE, quotechar=None, escapechar="\\")
        w.writeheader()
        w.writerows({k: (v or "").replace("\t", " ") for k, v in x.items()} for x in linhas)
    print(f"{len(linhas)} termos -> {out}")


def _carregar_lote(lote):
    import runpy
    d = runpy.run_path(lote)
    res = d.get("RESERVADAS", {})
    T = d["T"]
    if isinstance(res, list):                      # formato antigo (lista de idx de uma cena só)
        res = {next(iter(T)): {i: d.get("MOTIVO", "romance envolvendo personagem menor de idade e/ou entre irmãos")
                               for i in res}}
    return T, res


def integrar(lote, simular=False, sobrescrever=False):
    """Fluxo do Disco 1 para as traduções do PRÓPRIO Claude: valida e grava o PT do lote direto nos arquivos de cena
    (ST rev1, NT "<nota> | Claude: revisada e integrada AAAA-MM-DD"). Mesmas conferências do importador (JP, códigos,
    「」, aspas, não sobrescreve outro PT) + nenhuma unidade reservada; com qualquer erro, nada é gravado. As reservas do
    lote (RESERVADAS = {cena: {idx: motivo}}) vão para humana/reservadas.tsv. Depois regera revisao_humana/<CENA>.tsv:
    as integradas saem da planilha; as reservadas ficam PENDENTE DE TRADUÇÃO EXTERNA. Não vale para tradução externa
    (essa só entra por `importar`, com APROVADA)."""
    import re as _re
    T, res = _carregar_lote(lote)
    reserv = _reservadas()
    for cena, d in res.items():
        for i, m in d.items():
            reserv[(cena, int(i))] = m
    hoje = datetime.date.today().isoformat()
    rows = []
    for cena, d in T.items():
        p = CENAS / f"{cena}.txt"
        ents = {e.idx: e for e in tradfile.parse(p)[1]} if p.exists() else {}
        for k, pt in d.get("pt", {}).items():
            e = ents.get(int(k))
            if e is not None and _re.fullmatch(r"…+", e.jp) and _re.fullmatch(r"\.+", pt):
                pt = "." * (3 * len(e.jp))
            rows.append({"cena": cena, "idx": str(k), "jp": e.jp if e else "", "pt": pt,
                         "observacoes": d.get("nt", {}).get(k, d.get("nt", {}).get(int(k), "")) if isinstance(k, int) else ""})
    por, erros, avisos = _conferir(rows, sobrescrever)
    for r in rows:
        if (r["cena"], int(r["idx"])) in reserv:
            erros.append((r["cena"], r["idx"], "unidade reservada no lote/reservadas.tsv e com PT"))
    if sobrescrever:        # só corrige tradução do próprio Claude; PT humano (importado) nunca é tocado
        for cena, (s, ents, ok) in por.items():
            for e, r in ok:
                if e.pt and e.pt != r["pt"].strip() and "tradução humana (importada" in e.nt:
                    erros.append((cena, e.idx, "PT existente é tradução humana importada: não sobrescrevo"))
    graves = [a for a in avisos if any(s in a[2] for s in ("CURTA", "PREP", "EXPR"))]
    erros += [(a[0], a[1], "caixa ruim (reformule): " + a[2]) for a in graves]
    n = 0
    if not erros and not simular:
        for cena, (s, ents, ok) in por.items():
            for e, r in ok:
                if e.pt == r["pt"].strip():
                    continue
                e.pt, e.st = r["pt"].strip(), "rev1"
                nota = r.get("observacoes") or ""
                if sobrescrever and not nota:          # correção: mantém a nota anterior (sem a marca antiga)
                    nota = e.nt.split(MARCA_CLAUDE)[0].strip(" |")
                e.nt = (nota + " | " if nota else "") + f"{MARCA_CLAUDE} {hoje}"
                n += 1
            (CENAS / f"{cena}.txt").write_text(tradfile.render(s, ents), encoding="utf-8")
        if res:
            linhas = [r for r in _ler_reservadas()
                      if (r["cena"], int(r["idx"])) not in {(c, int(i)) for c, dd in res.items() for i in dd}]
            linhas += [dict(cena=c, idx=i) for c, dd in res.items() for i in dd]
            _gravar_reservadas(linhas)
            # (17/11) ANTES: "motivo fica só no lote" (perdia-se). Agora vai para o arquivo de motivos (só acréscimo).
            if MOTIVOS.exists():
                ja = _ler_motivos()
                with open(MOTIVOS, "a", encoding="utf-8", newline="") as fh:
                    for c, dd in res.items():
                        for i, m in dd.items():
                            if (c, int(i)) not in ja:
                                fh.write(f"{c}\t{int(i)}\t{(m or 'reservada pelo lote ' + Path(lote).name).replace(chr(9), ' ')}\n")
            enriquecer_reservadas(set(res))
        for cena in sorted(set(T) | set(res)):
            if (CENAS / f"{cena}.txt").exists():
                revisao(cena)
    print(f"lote {Path(lote).name}: {len(rows)} PT; integradas: {n}; erros: {len(erros)}; avisos de caixa: {len(avisos)} "
          f"(graves CURTA/PREP/EXPR: {len(graves)}); reservadas no lote: {sum(len(v) for v in res.values())}"
          + (" (simulação)" if simular else "") + (" — NADA GRAVADO" if erros else ""))
    for x in erros + avisos:
        print("  ", *x)
    return 1 if erros else 0


def situacao():
    cen = collections.Counter()
    cenas_pt = 0
    for f in sorted(CENAS.glob("*.txt")):
        _s, ents = tradfile.parse(f)
        cenas_pt += any(e.pt for e in ents)
        for e in ents:
            if not e.pt:
                cen["sem PT na cena"] += 1
            elif "tradução humana (importada" in e.nt:
                cen["PT humano aprovado (importado)"] += 1
            else:
                cen["PT do Claude (rev1, revisada e integrada)"] += 1
    cen["cenas com algum PT"] = cenas_pt
    rev = collections.Counter()
    for f in sorted(REVISAO.glob("*.tsv")):
        for r in _ler(f):
            rev[r["estado"]] += 1
    print("arquivos de cena:", dict(cen))
    print("revisao_humana:", dict(rev))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("acao", choices=["exportar", "importar", "revisao", "validar", "situacao", "glossario", "integrar",
                                            "reservadas"])
    ap.add_argument("arquivo", nargs="?")
    ap.add_argument("--lote", help="revisao: lote Python T = {CENA: {pt: {idx: texto}, nt: {...}}} com as provisórias")
    ap.add_argument("--tirar-da-cena", action="store_true", help="revisao: move para a revisão o PT já gravado na cena")
    ap.add_argument("--todas", action="store_true", help="revisao: (re)gera o TSV de todas as cenas com unidades sem PT")
    ap.add_argument("--simular", action="store_true")
    ap.add_argument("--sobrescrever", action="store_true")
    ap.add_argument("--parcial", action="store_true", help="importar: grava as linhas sem erro mesmo havendo erros")
    ap.add_argument("--provisorias", action="store_true", help="validar: confere também as linhas AGUARDANDO REVISÃO")
    a = ap.parse_args()
    # (17/11) toda ação que grava é conferida antes/depois (reservas e motivos sem perda); importar tem a própria conferência
    G = _guarda(a.acao) if a.acao in ("exportar", "reservadas", "integrar", "revisao") else None
    if a.acao == "exportar":
        exportar()
    elif a.acao == "situacao":
        situacao()
    elif a.acao == "glossario":
        glossario()
    elif a.acao == "reservadas":
        print(f"reservadas.tsv: {enriquecer_reservadas()} unidades com JP/EN/ES/FALANTE/OUVINTE/CONTEXTO"
              + (f"; campos já preenchidos mantidos (o recálculo divergia): {DIVERG_RES}" if DIVERG_RES else ""))
    elif a.acao == "integrar":
        rc = integrar(a.arquivo, a.simular, a.sobrescrever)
        _guarda_depois("integrar", G, novas=True)
        sys.exit(rc)
    elif a.acao == "revisao":
        if a.todas:
            for f in sorted(CENAS.glob("*.txt")):
                if any(not e.pt for e in tradfile.parse(f)[1]):
                    revisao(f.stem)
        else:
            revisao(a.arquivo, a.lote, a.tirar_da_cena)
    if G is not None:
        _guarda_depois(a.acao, G)
    if a.acao == "validar":
        alvos = sorted(REVISAO.glob("*.tsv")) if a.arquivo in (None, "todas") else [Path(a.arquivo)]
        sys.exit(max([validar(x, a.provisorias) for x in alvos] or [0]))
    elif a.acao == "importar":
        sys.exit(importar(a.arquivo, a.simular, a.sobrescrever, a.parcial))
