"""Verificação LINGUÍSTICA (separada da validação estrutural).

Não corrige nada e não reprova a tradução: produz SINAIS para a revisão humana, gravados no checkpoint em
`verificacao` (os avisos estruturais ficam em `avisos`). Uma unidade sem sinais NÃO é "fiel"; só não disparou
nenhuma das checagens abaixo. A eficácia de cada sinal foi medida no benchmark (README §Benchmark).

Heurísticas (sem custo):
  pergunta    JP pergunta (？) e o PT não tem "?"
  negacao     JP com negação verbal e o PT sem nenhuma palavra negativa
  exclamacao  JP com ！ e o PT sem ! nem ?
  registro    JP com marcas de fala casual/rude e o PT sem nenhuma marca coloquial
Checagens com o modelo (custam chamadas extras; opcionais):
  bloco       cada bloco de fonte no meio da frase é traduzido sozinho; se o trecho dentro do bloco no PT não
              compartilha nenhuma palavra com essa tradução isolada, o bloco pode estar na palavra errada
"""
from __future__ import annotations

import re
import unicodedata

from . import codigos as cod

_NEG_JP = re.compile(r"(ない|ねえ|ねー|ねぇ|ません|なかった|ず[、。！？\s]|ぬ[、。！？\s]|じゃない|じゃねえ|無理|いらない|"
                     r"できない|だめ|ダメ|違う|ちがう|もんか|わけがない|はずがない|はずもね)")
# construções com ない que não são negação do conteúdo
_NEG_FALSO = re.compile(r"(ないと|なきゃ|なくちゃ|なければ|じゃない[かの？?]|じゃん|しかない|かもしれない|"
                        r"ないか[？?]|ないの[？?]|んじゃない|ないでしょ|じゃないですか|じゃないの|ないかしら|"
                        r"ないかな|ないで[、。！]|なさい|くんない|くれない[？?か])")
_NEG_PT = re.compile(r"\b(não|nao|nunca|nem|nada|ninguém|nenhum|nenhuma|jamais|tampouco|sem|impossível|"
                     r"errad[oa]|nope|negativo)\b", re.I)
_CASUAL_JP = re.compile(r"(っつーの|つーの|つーか|っつーか|じゃん|っしょ|だろ[！？。\s]|だろ$|じゃねえ|じゃねー|ねえよ|"
                        r"てめ|あんた|うっせ|うるせ|キモ|だぜ|ってば|んだよ|すんな|しろよ|くんない|ぞ[！。\s]|ぞ$|"
                        r"かよ|だっつの|マジ|チッ)")
_CASUAL_PT = re.compile(r"\b(tá|tô|tava|tamo|pra|pro|pros|pras|né|cê|a gente|aí|tipo|pô|viu|hein|ué|cara|"
                        r"porra|caramba|droga|saco|qual é|vai logo|dá pra|olha só|pera|sacou|ó|tsc|tch|"
                        r"idiota|imbecil|nojent[oa]|cala a boca|some|morre)\b", re.I)


def _sem_codigos(t: str) -> str:
    return cod.RX_FONTE.sub(lambda m: m.group(2), t).replace("＿", "")


def heuristicas(jp: str, pt: str) -> list[str]:
    j, p = _sem_codigos(jp), _sem_codigos(pt)
    sinais = []
    if ("？" in j or "?" in j) and "?" not in p:
        sinais.append("pergunta: o JP pergunta e o PT não tem '?'")
    neg = [m.group(0) for m in _NEG_JP.finditer(j) if not _NEG_FALSO.search(j[max(0, m.start() - 3):m.end() + 4])]
    if neg and not _NEG_PT.search(p):
        sinais.append(f"negação: o JP nega ({neg[0]}) e o PT não tem palavra negativa")
    if ("！" in j or "!" in j) and not re.search(r"[!?]", p):
        sinais.append("exclamação: o JP exclama e o PT não")
    if _CASUAL_JP.search(j) and not _CASUAL_PT.search(p):
        sinais.append(f"registro: fala casual/rude no JP ({_CASUAL_JP.search(j).group(0)}) sem marca coloquial no PT")
    return sinais


def _palavras(t: str) -> set[str]:
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return {w for w in re.findall(r"[a-z]{3,}", t)}


def checar_blocos(u, pt: str, prov, estilo: str = "", receita: str | None = None) -> list[str]:
    """Para cada bloco de fonte da fala (fora do caso 'fala inteira num bloco'), traduz só o interior e compara."""
    if not u.codigos.fonte or u.codigos.bloco_unico:
        return []
    blocos_jp = cod.RX_FONTE.findall(u.jp)
    blocos_pt = cod.RX_FONTE.findall(pt)
    if len(blocos_jp) != len(blocos_pt):
        return []                      # já reprovado pela validação estrutural
    sinais, cache = [], {}
    for (n, jp_in), (_n2, pt_in) in zip(blocos_jp, blocos_pt):
        if cod.so_pontuacao(jp_in):
            continue
        if jp_in not in cache:
            try:
                r = prov.traduzir(u, estilo, None, receita, cod.para_modelo(jp_in))
                cache[jp_in] = r.texto
            except Exception as e:  # noqa: BLE001
                return [f"bloco: verificação não executada ({e})"]
        isolado = cache[jp_in]
        a, b = _palavras(isolado), _palavras(pt_in)
        if a and b and not (a & b):
            sinais.append(f"bloco ｛{n}：{jp_in}｝: no PT envolve '{pt_in}', mas sozinho o trecho dá '{isolado.strip()}'")
    return sinais
