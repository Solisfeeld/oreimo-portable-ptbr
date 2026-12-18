"""Montagem do pedido de tradução a partir de uma Unidade.

Formatos:
* "translategemma": contexto + o modelo de prompt oficial do TranslateGemma (ollama.com/library/translategemma);
* "chat": modelo genérico de instrução (Gemma/Qwen/Llama etc.), mesmo conteúdo, com papel de sistema.

RECEITAS: quais informações entram no pedido. Medidas no benchmark (README §Benchmark):
  v1          comportamento da 1ª versão (tudo, EN/ES antes do JP, regras longas) — base de comparação
  jp          só o JP + regras de formatação dos códigos
  pers        JP + falante/ouvinte/gênero/estilo do personagem + vizinhas (JP) + nota de cena
  pers_glos   pers + terminologia pertinente
  completo    pers_glos + EN/ES como versões secundárias, separadas e rotuladas como não confiáveis
  completo_sem_estilo  completo sem a nota de estilo do personagem
`campos_enviados` lista o que de fato foi incluído (vai para o checkpoint).
"""
from __future__ import annotations

import re
from pathlib import Path

from .contexto import Unidade
from .perfis import NAO_DETERMINADO, NAO_SE_APLICA

_GEN_EN = {"masculino": "male", "feminino": "female", "misto": "mixed group (male and female)",
           NAO_DETERMINADO: "NOT DETERMINED", NAO_SE_APLICA: "not applicable"}

TG_MODELO = ("You are a professional Japanese (ja) to Portuguese (pt-BR) translator. Your goal is to accurately convey "
             "the meaning and nuances of the original Japanese text while adhering to Portuguese grammar, vocabulary, "
             "and cultural sensitivities.\nProduce only the Portuguese translation, without any additional explanations "
             "or commentary. Please translate the following Japanese text into Portuguese:\n\n\n")

FIDELIDADE_V1 = (
    "Translation rules: translate the Japanese text completely and faithfully into Brazilian Portuguese. Do not omit, "
    "add, summarize, soften or reinterpret anything; keep the register, humor, irony and the character's way of speaking. "
    "The Japanese text is the only source; the English and Spanish references are auxiliary translations that may be "
    "misaligned or wrong. Japanese often omits subjects and pronouns: when the context does not establish who does "
    "something, keep the subject implicit in Portuguese instead of guessing a pronoun.")

FIDELIDADE = (
    "Rules: translate exactly what the Japanese says — no additions, no omissions, no softening. Keep the speaker's "
    "register: if the Japanese is blunt, rude, slangy or teasing, the Portuguese must be equally blunt, rude, slangy or "
    "teasing (use colloquial Brazilian forms such as tá, pra, né, a gente when the Japanese is casual). Keep questions as "
    "questions and negations as negations. If the Japanese does not say who does something, do not add a subject or object.")

FORMATACAO = (
    "Output one single line with only the Portuguese text, without the speaker's name, without 「」 and without notes. "
    "{extra}")

RECEITAS = {
    "v1": dict(personagens=True, estilo=True, nota=True, vizinhos=True, glossario=True, refs=True, refs_antes=True,
               estilo_projeto=True, regras="v1", limpar=False),
    "jp": dict(personagens=False, estilo=False, nota=False, vizinhos=False, glossario=False, refs=False,
               estilo_projeto=False, regras=None, limpar=True),
    "pers": dict(personagens=True, estilo=True, nota=True, vizinhos=True, glossario=False, refs=False,
                 estilo_projeto=True, regras="v2", limpar=True),
    "pers_glos": dict(personagens=True, estilo=True, nota=True, vizinhos=True, glossario=True, refs=False,
                      estilo_projeto=True, regras="v2", limpar=True),
    "completo": dict(personagens=True, estilo=True, nota=True, vizinhos=True, glossario=True, refs=True,
                     refs_antes=False, estilo_projeto=True, regras="v2", limpar=True),
    # sem a nota "como o personagem fala": no benchmark ela levou o modelo a inserir bordões que não estão no JP
    "completo_sem_estilo": dict(personagens=True, estilo=False, nota=True, vizinhos=True, glossario=True, refs=True,
                                refs_antes=False, estilo_projeto=True, regras="v2", limpar=True),
}
RECEITA_PADRAO = "completo_sem_estilo"   # melhor resultado no benchmark de 06/11/2026 (README §Benchmark)


def _fmt_regras(u: Unidade, fonte: str | None = None) -> str:
    fonte = u.fonte_modelo if fonte is None else fonte
    extra = []
    n = len(re.findall(r"<f\d+>", fonte))
    if n:
        extra.append("Keep every tag <fN>…</fN> exactly as in the source, wrapping the Portuguese words that "
                     f"translate the tagged Japanese words ({n} tag(s), same order).")
    sims = [s for s in ("①", "♪") if s in fonte]
    if sims:
        extra.append("Copy the symbol(s) " + " ".join(f"{s}×{fonte.count(s)}" for s in sims)
                     + " exactly, in the corresponding position.")
    if "【" in fonte:
        extra.append("Keep the brackets 【 】 around the corresponding Portuguese words.")
    if "（" in fonte and u.codigos.rubis:
        extra.append("A word followed by a reading in （ ） is a ruby annotation: translate the intended meaning once, "
                     "without parentheses for the reading.")
    return FORMATACAO.format(extra=" ".join(extra)).strip()


def _pessoa(ps, papel: str, narracao: bool) -> str:
    if not ps:
        return f"- {papel}: not informed."
    if len(ps) == 1 and ps[0].genero == NAO_SE_APLICA:
        return f"- {papel}: not applicable (narration/inner thoughts)." if papel == "Listener" else f"- {papel}: not applicable."
    partes = []
    for p in ps:
        nome = p.nome or "unidentified"
        partes.append(f"{nome} ({_GEN_EN.get(p.genero, p.genero)})")
    s = f"- {papel}: " + "; ".join(partes)
    if papel == "Speaker" and narracao:
        s += " — narration / inner monologue"
    gens = {p.genero for p in ps}
    if len(ps) > 1:
        s += ". Several people: address/describe them in the plural" + (
            " (masculine plural, since the group is mixed)." if "misto" in gens or {"masculino", "feminino"} <= gens
            else ".")
    elif gens <= {"masculino", "feminino"}:
        g = "masculine" if "masculino" in gens else "feminine"
        quem = "the speaker alone (I/me)" if papel == "Speaker" else "the listener alone (you, singular)"
        s += f". Words that refer to {quem} take {g} forms."
    elif NAO_DETERMINADO in gens:
        s += (". Gender unknown: do not identify this person and avoid gendered words about them; use a natural "
              "neutral phrasing (e.g. 'Muito prazer', 'É um prazer'), never forms like 'o(a)'.")
    return s


def _limpar_ref(t: str) -> str:
    """'Nome「texto」' -> 'texto'; '＿' (quebra do jogo) -> espaço."""
    t = t.replace("＿", " ")
    m = re.match(r"^[^「」]{1,30}「(.*)」\s*$", t)
    if m:
        t = m.group(1)
    elif t.startswith("「") and t.endswith("」"):
        t = t[1:-1]
    return " ".join(t.split())


def contexto_texto(u: Unidade, estilo_geral: str = "", receita: str = "v1", max_ctx: int = 600) -> tuple[str, list[str]]:
    """→ (bloco de contexto em inglês, nomes dos campos enviados)."""
    r = RECEITAS[receita]
    linhas, campos = [], []
    if receita == "v1":
        en0, es0, notas, antes, depois = u.en_v1, u.es_v1, u.contexto_v1, u.antes_v1, u.depois_v1
        ausentes = [a for a, v in (("EN", en0), ("ES", es0)) if v is None]
    else:
        en0, es0, notas, antes, depois, ausentes = u.en, u.es, u.contexto, u.antes, u.depois, u.ausentes
    if r["personagens"]:
        tipo = "narration / inner monologue." if u.narracao else (f"of type '{u.tipo}'." if u.tipo else "a game text line.")
        linhas.append("- Work: Japanese visual novel; the line is " + tipo)
        if u.ids and receita == "v1":
            linhas.append("- Unit: " + ", ".join(f"{k}={v}" for k, v in u.ids.items()))
        linhas.append(_pessoa(u.falantes, "Speaker", u.narracao)); campos.append("falante")
        linhas.append(_pessoa(u.ouvintes, "Listener", u.narracao)); campos.append("ouvinte")
        if u.falantes or u.ouvintes:
            linhas.append("- Words that refer to a group (we/us, you plural, they) follow the gender of the whole group; "
                          "a mixed group of male and female takes the masculine plural.")
        if u.relacao:
            linhas.append(f"- Relationship between speaker and listener: {u.relacao}"); campos.append("relacao")
    if r["estilo"] and u.estilo_falante:
        linhas.append(f"- How the speaker talks (keep this voice): {u.estilo_falante}"); campos.append("estilo_falante")
    if r["nota"]:
        for rot, txt in notas:
            linhas.append(f"- Note ({rot}): {txt[:max_ctx]}"); campos.append(f"contexto:{rot}")
    if r["vizinhos"]:
        for nome, lst in (("Previous", antes), ("Following", depois)):
            if lst:
                orig = "consecutive lines of the scene" if lst[0].get("origem") == "cena" else \
                    "nearby lines from the same scene in this sheet (may not be consecutive)"
                linhas.append(f"- {nome} {orig}:")
                for v in lst:
                    pt = f"  [existing PT: {v['pt']}]" if v.get("pt") else ""
                    linhas.append(f"    {v['falante']}: {v['jp']}{pt}")
                campos.append("vizinhos_" + ("antes" if nome == "Previous" else "depois"))
    refs = []
    if r["refs"]:
        en = _limpar_ref(en0) if (en0 and r["limpar"]) else en0
        es = _limpar_ref(es0) if (es0 and r["limpar"]) else es0
        if receita == "v1":
            if en:
                refs.append(f"- English reference (auxiliary; may be misaligned or inaccurate): {en}"); campos.append("en")
            if es:
                refs.append(f"- Spanish reference (auxiliary, made from the English): {es}"); campos.append("es")
            if ausentes:
                refs.append("- Not available for this line: " + ", ".join(f"{a} reference" for a in ausentes) + ".")
        else:
            if en:
                refs.append(f"    English: {en}"); campos.append("en")
            if es:
                refs.append(f"    Spanish: {es}"); campos.append("es")
            if refs:
                refs.insert(0, "- Other translators' versions, ONLY to check your reading of the Japanese. They often "
                               "contain errors and paraphrases: where they differ from the Japanese, follow the Japanese "
                               "and do not copy their wording:")
    if r["refs"] and r.get("refs_antes", True):
        linhas += refs
    if u.pt_atual:
        linhas.append(f"- Current Portuguese translation under review (fix it only where it is not faithful to the "
                      f"Japanese): {u.pt_atual}"); campos.append("pt_atual")
    if r["glossario"] and u.glossario:
        linhas.append("- Mandatory terminology (Japanese → Portuguese): " + "; ".join(
            f"{t.jp} → {t.pt}" + (f" ({t.nota[:80]})" if t.nota and not t.genero else "") for t in u.glossario))
        campos.append("glossario")
    if r["estilo_projeto"] and estilo_geral:
        linhas.append("- Project style: " + " ".join(estilo_geral.split()))
        campos.append("estilo_projeto")
    if r["refs"] and not r.get("refs_antes", True):
        linhas += refs
    if not linhas:
        return "", campos
    cab = ("Context for this line (do not translate it; use it only to resolve pronouns, gender agreement, register "
           "and terminology):")
    return "\n".join([cab] + linhas), campos


def montar(u: Unidade, formato: str = "translategemma", estilo_geral: str = "", correcao: str | None = None,
           receita: str = "v1", fonte: str | None = None) -> tuple[list[dict], list[str]]:
    """→ (mensagens para /api/chat, campos enviados). `correcao`: aviso sobre a tentativa anterior.
    `fonte`: texto JP a traduzir (padrão: a unidade inteira; um segmento quando o bloco de fonte é traduzido à parte)."""
    if receita not in RECEITAS:
        raise ValueError(f"receita desconhecida: {receita} (disponíveis: {', '.join(RECEITAS)})")
    r = RECEITAS[receita]
    texto = (u.fonte_v1 or u.fonte_modelo if receita == "v1" else u.fonte_modelo) if fonte is None else fonte
    ctx, campos = contexto_texto(u, estilo_geral, receita)
    if fonte is not None and fonte != u.fonte_modelo and u.segmento_com_linha:
        ctx += ("\n" if ctx else "") + (f"- The text to translate is only a FRAGMENT of this line (context only, do not "
                                        f"translate the rest): {u.fonte_modelo}")
        campos.append("linha_completa")
    fmt = _fmt_regras(u, texto)
    if fonte is not None and fonte != u.fonte_modelo:
        fmt += " Translate ONLY the fragment below, nothing from the rest of the line."
    if correcao:
        fmt += "\nIMPORTANT: a previous answer was rejected because " + correcao + ". Fix this."
    regras = {"v1": FIDELIDADE_V1, "v2": FIDELIDADE, None: ""}[r["regras"]]
    if formato == "translategemma":
        partes = [p for p in (ctx, regras, fmt) if p]
        if receita == "v1":
            msg = f"{ctx}\n\n{regras}\n\n{fmt}\n{TG_MODELO}{texto}"
        else:
            msg = "\n\n".join(partes) + "\n" + TG_MODELO + texto
        return [{"role": "user", "content": msg}], campos + ["jp"]
    sistema = ("You are a professional game localizer translating a Japanese visual novel into Brazilian Portuguese "
               "(pt-BR). " + regras + "\n" + fmt)
    usuario = (ctx + "\n\n" if ctx else "") + f"Japanese text to translate:\n{texto}"
    return [{"role": "system", "content": sistema}, {"role": "user", "content": usuario}], campos + ["jp"]


def ler_estilo(caminho: str | None) -> str:
    return Path(caminho).read_text(encoding="utf-8").strip() if caminho else ""
