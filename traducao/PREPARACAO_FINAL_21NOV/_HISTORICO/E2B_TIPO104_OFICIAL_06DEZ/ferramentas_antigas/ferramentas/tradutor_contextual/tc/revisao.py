"""Estratégia "en_pt_revisao_jp": rascunho EN→PT, conferência pelo JP, correção pontual.

  Etapa A (rascunho)  tradutor (TranslateGemma) traduz o EN para PT-BR, com falante/ouvinte/gênero e termos.
                      Sem EN válido: fallback = JP→PT com a receita direta (registrado como "base": "jp").
  Etapa B (revisão)   revisor (modelo de instrução, ex. qwen3:8b) recebe JP (códigos já protegidos uma vez, <fN>),
                      rascunho, EN, ES, pessoas, contexto e termos; devolve JSON:
                      {"problemas": [{"tipo", "trecho_jp", "trecho_pt", "correcao"}], "refazer": bool, "pt_final"}
  Etapa C (ES)        o ES vai ao revisor como apoio para ambiguidades, rotulado como possivelmente errado.
  Etapa D (final)     o pt_final só é aceito se cada mudança tiver justificativa VERIFICÁVEL (trecho_jp existe no JP
                      e trecho_pt existe no rascunho); sem isso a mudança é descartada e fica o rascunho.
                      Depois passa pela mesma validação estrutural da estratégia direta.
O TranslateGemma foi testado como revisor (06/11/2026) e não serve: manteve 我が→"nosso", piorou 稀人 e
não corrigiu o registro. Por isso o revisor é outro modelo (configurável).
"""
from __future__ import annotations

import difflib
import json
import re

from . import codigos as cod
from . import prompt as pr
from .perfis import NAO_DETERMINADO, NAO_SE_APLICA

TG_EN = ("You are a professional English (en) to Portuguese (pt-BR) translator. Your goal is to accurately convey the "
         "meaning and nuances of the original English text while adhering to Portuguese grammar, vocabulary, and "
         "cultural sensitivities.\nProduce only the Portuguese translation, without any additional explanations or "
         "commentary. Please translate the following English text into Portuguese:\n\n\n")

ESQUEMA = {
    "type": "object",
    "properties": {
        "problemas": {"type": "array", "items": {
            "type": "object",
            "properties": {"tipo": {"type": "string", "enum": ["possessivo", "pronome", "sujeito", "objeto", "numero",
                                                                 "tempo", "negacao", "pergunta", "acrescimo", "omissao",
                                                                 "termo", "registro"]},
                           "trecho_jp": {"type": "string"},
                           "trecho_pt": {"type": "string"}, "correcao": {"type": "string"}},
            "required": ["tipo", "trecho_jp", "trecho_pt", "correcao"]}},
        "refazer": {"type": "boolean"},
        "pt_final": {"type": "string"},
    },
    "required": ["problemas", "refazer", "pt_final"],
}

SISTEMA = """You review Brazilian Portuguese (pt-BR) translations of a Japanese visual novel.
The Portuguese DRAFT was translated from an English version that may contain errors. The JAPANESE line is the only authority on meaning.
Find ONLY concrete, verifiable meaning or register errors in the draft:
- possessives and pronouns (e.g. 我が = my, not our), who speaks, who is addressed, subject and object;
- singular/plural, tense and mood (imperative vs past), negation, question vs statement;
- information added that is not in the Japanese, or Japanese content that is missing;
- special terms and names (use the project terminology given);
- register: casual, rude or teasing Japanese (っつーの, じゃん, だろ, あんた, くんない…) rendered politely, or the reverse.
NOT problems: different but correct wording, style preferences, word order, punctuation. A correct draft must get an empty list.
Gender information below is ONLY about the speaker and the listener. Other people mentioned or described in the line may have another gender: never change their gender.
When the listener's gender is unknown, a gendered form about them is a problem: replace it with a natural neutral phrasing (e.g. "Prazer em te conhecer", "É um prazer"), never "o(a)".
The Spanish version is another translation of the English: use it only to resolve ambiguity; it can be wrong too. Never decide by majority.
For each problem give:
- trecho_jp: the SHORTEST Japanese fragment that proves the problem (a word or a few characters), copied exactly;
- trecho_pt: the exact wrong words of the draft (as few as possible), copied exactly;
- correcao: the Portuguese words that replace trecho_pt (natural, same register, nothing added).
The program applies your replacements to the draft itself; pt_final must be the draft with exactly those replacements.
- {codigos}
Set refazer=true only if the draft is wrong in most of its meaning (it will be sent to human review)."""


def _codigos_instr(u) -> str:
    partes = []
    n = len(re.findall(r"<f\d+>", u.fonte_modelo))
    if n:
        partes.append(f"pt_final must contain the same {n} tag(s) <fN>…</fN> as the Japanese, in the same order, each "
                      "wrapping the Portuguese words that translate the tagged Japanese words")
    for s in ("①", "♪"):
        if s in u.fonte_modelo:
            partes.append(f"keep the symbol {s} ({u.fonte_modelo.count(s)}×) where it belongs")
    if "【" in u.fonte_modelo:
        partes.append("keep 【 】 around the corresponding Portuguese words")
    partes.append("no speaker name, no 「」, one single line")
    return "; ".join(partes) + "."


def _pessoas(u) -> list[str]:
    linhas = [pr._pessoa(u.falantes, "Speaker", u.narracao), pr._pessoa(u.ouvintes, "Listener", u.narracao)]
    if u.relacao:
        linhas.append(f"- Relationship: {u.relacao}")
    return linhas


def _termos(u) -> str:
    if not u.glossario:
        return ""
    itens = []
    for t in u.glossario:
        nota = " (PROVISIONAL — do not force)" if "provisório" in (t.nota or "") else ""
        itens.append(f"{t.jp} → {t.pt}{nota}")
    return "- Project terminology for words in this line (Japanese → Portuguese): " + "; ".join(itens)


def en_valido(u) -> str | None:
    if not u.en:
        return None
    t = pr._limpar_ref(u.en)
    if len(re.sub(r"[\W_]", "", t)) < 1 or cod.RX_FONTE.search(t):
        return None
    return t


def montar_rascunho(u, estilo: str = "") -> tuple[list[dict], list[str]] | None:
    """Pedido da etapa A (TranslateGemma, EN→PT). None = sem EN válido (usar o fallback JP→PT)."""
    en = en_valido(u)
    if not en:
        return None
    linhas = ["Context for this line (do not translate it; use it only for pronouns, gender agreement and terms):"]
    linhas += _pessoas(u)
    if u.falantes or u.ouvintes:
        linhas.append("- Words that refer to a group follow the gender of the whole group; a mixed group takes the "
                      "masculine plural.")
    for rot, txt in u.contexto:
        linhas.append(f"- Note ({rot}): {txt[:400]}")
    t = _termos(u)
    if t:
        linhas.append(t)
    if estilo:
        linhas.append("- Project style: " + " ".join(estilo.split()))
    regras = ("Rules: natural Brazilian Portuguese dialogue, same register as the English (casual stays casual); no "
              "additions, no omissions. Output one single line, without the speaker's name and without quotes around it.")
    msg = "\n".join(linhas) + "\n\n" + regras + "\n" + TG_EN + en
    campos = ["en", "falante", "ouvinte"] + (["relacao"] if u.relacao else []) + (["glossario"] if t else []) + \
        [f"contexto:{r}" for r, _ in u.contexto]
    return [{"role": "user", "content": msg}], campos


def montar_revisao(u, rascunho: str, estilo: str = "") -> tuple[list[dict], list[str]]:
    linhas = ["Line information:"] + _pessoas(u)
    for rot, txt in u.contexto:
        linhas.append(f"- Note ({rot}): {txt[:400]}")
    for nome, lst in (("Previous", u.antes), ("Following", u.depois)):
        if lst:
            linhas.append(f"- {nome} lines (Japanese): " + " | ".join(f"{v['falante']}: {v['jp']}" for v in lst))
    t = _termos(u)
    if t:
        linhas.append(t)
    if estilo:
        linhas.append("- Project style: " + " ".join(estilo.split()))
    en = en_valido(u)
    es = pr._limpar_ref(u.es) if u.es else None
    usuario = "\n".join(linhas) + f"\n\nJAPANESE (authority): {u.fonte_modelo}\n"
    usuario += f"English version (may be wrong): {en}\n" if en else "English version: not available\n"
    usuario += f"Spanish version (made from the English, may be wrong): {es}\n" if es else "Spanish version: not available\n"
    usuario += f"Portuguese DRAFT: {rascunho}"
    campos = ["jp", "rascunho", "falante", "ouvinte"] + (["en"] if en else []) + (["es"] if es else []) + \
        (["glossario"] if t else []) + (["vizinhos"] if (u.antes or u.depois) else [])
    sistema = SISTEMA.replace("{codigos}", _codigos_instr(u))
    return [{"role": "system", "content": sistema}, {"role": "user", "content": usuario}], campos


def _norm(t: str) -> str:
    """Para conferir citações: sem códigos, sem rubi, sem espaços e sem pontuação/aspas (『』 × “” não importa)."""
    t = cod.RX_FONTE.sub(lambda m: m.group(2), t)
    t = cod.RX_RUBI.sub(lambda m: m.group(1), t)
    t = re.sub(r"</?f\d+>|（[^）]*）", "", t)
    return "".join(c for c in t if c.isalnum()).lower()


_PARES_GENERO = {("ela", "ele"), ("dela", "dele"), ("nela", "nele"), ("esta", "este"), ("essa", "esse"),
                 ("aquela", "aquele"), ("garota", "garoto"), ("menina", "menino"), ("moça", "rapaz"), ("senhora", "senhor"),
                 ("uma", "um"), ("a", "o"), ("as", "os"), ("garota", "cara"), ("mulher", "homem"), ("irmã", "irmão")}
_TERCEIRA = {"ela", "ele", "dela", "dele", "nela", "nele", "garota", "garoto", "menina", "menino", "moça", "rapaz",
             "senhora", "senhor", "cara", "mulher", "homem", "sujeito", "eles", "elas", "deles", "delas"}


def _troca_genero(a: str, b: str) -> tuple[bool, bool]:
    """→ (é só troca de gênero, envolve 3ª pessoa). Compara palavra a palavra."""
    wa, wb = re.findall(r"[\wÀ-ú]+", a.lower()), re.findall(r"[\wÀ-ú]+", b.lower())
    if len(wa) != len(wb) or wa == wb:
        return False, False
    terceira = False
    for x, y in zip(wa, wb):
        if x == y:
            continue
        par = (x, y) if (x, y) in _PARES_GENERO else (y, x)
        morf = len(x) == len(y) and x[:-1] == y[:-1] and {x[-1], y[-1]} == {"a", "o"} or \
            (x[:-2] == y[:-2] and {x[-2:], y[-2:]} == {"as", "os"})
        if par in _PARES_GENERO or morf:
            terceira |= x in _TERCEIRA or y in _TERCEIRA
            continue
        return False, False
    return True, terceira


def _palavra_inteira(t: str) -> str:
    """Casa o trecho só em fronteira de palavra ('ele' não casa dentro de 'dele')."""
    return rf"(?<![\wÀ-ú]){re.escape(t)}(?![\wÀ-ú])"


_HONOR = re.compile(r"-(san|shi|chan|kun|sama|senpai|dono|nee|nii)\b", re.I)


def _remove_termo(u, tp: str, co: str) -> bool:
    for t in u.glossario:
        if t.pt and t.pt.lower() in tp.lower() and t.pt.lower() not in co.lower():
            return True
    return set(m.lower() for m in _HONOR.findall(tp)) - set(m.lower() for m in _HONOR.findall(co)) != set()


def _mais_coloquial(jp: str, tp: str, co: str) -> bool:
    from .verificador import _CASUAL_JP, _CASUAL_PT
    if not _CASUAL_JP.search(jp):
        return False
    return len(_CASUAL_PT.findall(co)) > len(_CASUAL_PT.findall(tp))


def interpretar(u, rascunho: str, bruto: str) -> dict:
    """Valida a resposta do revisor e aplica as correções AO RASCUNHO (o texto do revisor não é usado diretamente).
    Uma correção só é aplicada se: trecho_jp existe no JP e é curto; trecho_pt aparece exatamente uma vez no rascunho;
    correcao é curta; e não é troca de gênero de 3ª pessoa (sem gênero confirmado). → dicionário de diagnóstico;
    pt_final pode ter tags <fN> (vindas do revisor) quando o texto bate com o rascunho corrigido."""
    try:
        d = json.loads(bruto)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", bruto or "", re.S)
        if not m:
            raise ValueError("revisão sem JSON")
        d = json.loads(m.group(0))
    refazer = bool(d.get("refazer"))
    jp_n = _norm(u.fonte_modelo + u.jp)
    validos, invalidos, sinais = [], [], []
    candidato = rascunho
    gens_conf = {p.genero for p in (u.falantes + u.ouvintes) if p.genero in ("masculino", "feminino")}
    for p in d.get("problemas") or []:
        tj, tp, co = (p.get("trecho_jp") or "").strip(), (p.get("trecho_pt") or "").strip(), (p.get("correcao") or "").strip()
        item = {"tipo": p.get("tipo", ""), "trecho_jp": tj, "trecho_pt": tp, "correcao": co}
        falha = ""
        if not tj or _norm(tj) not in jp_n:
            falha = "trecho_jp não existe no JP"
        elif len(_norm(tj)) > max(16, len(_norm(u.jp)) * 0.6):
            falha = "trecho_jp longo demais (não aponta o problema)"
        elif not tp or len(re.findall(_palavra_inteira(tp), candidato)) != 1:
            falha = "trecho_pt não aparece exatamente uma vez (palavra inteira) no rascunho"
        elif not co or co == tp:
            falha = "correção vazia ou igual ao trecho"
        elif len(co) > max(40, 2.5 * len(tp)):
            falha = "correção longa demais (reescrita, não correção pontual)"
        elif _remove_termo(u, tp, co):
            falha = "a correção remove um termo do glossário ou honorífico"
        elif item["tipo"] == "registro" and not _mais_coloquial(u.jp, tp, co):
            falha = "correção de registro que não aproxima o PT do registro casual do JP"
        else:
            so_gen, terceira = _troca_genero(tp, re.sub(r"</?f\d+>", "", co))
            if so_gen and (terceira or not gens_conf):
                falha = "troca de gênero sem gênero confirmado da pessoa (3ª pessoa ou desconhecido)"
                sinais.append(f"revisor sugeriu trocar «{tp}» por «{co}» (gênero): conferir")
        item["verificavel"] = not falha
        item["falha"] = falha
        if falha:
            invalidos.append(item)
            continue
        novo = re.sub(r"</?f\d+>", "", co)
        candidato = re.sub(_palavra_inteira(tp), lambda _m: novo, candidato, count=1)
        validos.append(item)
    if refazer:
        sinais.append("revisor indicou que o rascunho está errado na maior parte do sentido: revisão humana")
    pt_rev = (d.get("pt_final") or "").strip()
    usa_tags = bool(re.search(r"<f\d+>", pt_rev)) and _norm(re.sub(r"</?f\d+>", "", pt_rev)) == _norm(candidato)
    pt_final = pt_rev if usa_tags else candidato
    mudou = _norm(candidato) != _norm(rascunho)
    sim = round(difflib.SequenceMatcher(None, rascunho, candidato).ratio(), 3)
    motivo = ("correções pontuais aplicadas: " + "; ".join(f"«{x['trecho_pt']}»→«{x['correcao']}»" for x in validos)
              if mudou else ("rascunho mantido" + (f" ({len(invalidos)} sugestão(ões) descartada(s))" if invalidos else "")))
    return {"pt_final": pt_final, "aceita_mudanca": mudou, "mudou": mudou, "similaridade": sim, "refazer": refazer,
            "problemas_validos": validos, "problemas_invalidos": invalidos, "sinais": sinais, "motivo": motivo,
            "tags_do_revisor": usa_tags}


def precisa_codigos(u) -> bool:
    """O rascunho (do EN) não tem os códigos do JP; quando só a revisão pode colocá-los."""
    return bool(re.search(r"<f\d+>", u.fonte_modelo)) or any(s in u.fonte_modelo for s in ("①", "♪", "【"))
