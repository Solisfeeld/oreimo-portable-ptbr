"""Códigos especiais do roteiro: proteção antes do envio ao modelo, restauração e conferência estrita.

| JP                 | enviado ao modelo     | regra no PT                                               |
|--------------------|-----------------------|-----------------------------------------------------------|
| ｛N：texto｝        | <fN>texto</fN>        | mesma sequência de N, na mesma ordem, balanceada          |
| ① ♪                | literal               | mesma quantidade                                          |
| 【 】               | literal               | mesma quantidade de 【 e de 】                             |
| 《base：leitura》    | base（leitura）        | sem 《》 no PT (traduz-se o sentido)                       |
| ＿ (quebra do JP)   | removido              | opcional no PT; o programa não insere ＿ nem ¶            |

Nada é "consertado" por aproximação: se a sequência de blocos de fonte não bater, a unidade fica pendente.
A única restauração automática é a de ♪/① que fecham o texto no JP (ex.: "…ね♪") e que o modelo omitiu no
fim da frase; isso é registrado como aviso na unidade.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

RX_FONTE = re.compile(r"｛(\d+)：(.*?)｝", re.S)
RX_RUBI = re.compile(r"《([^《》：]*)：([^《》]*)》")
RX_TAG = re.compile(r"<f(\d+)>(.*?)</f\1>", re.S)
SIMBOLOS = ("①", "♪", "【", "】")
_FINAL_JP = "。．！？!?…‥ー〜～）)」』　 ＿"


@dataclass
class Codigos:
    fonte: list[str] = field(default_factory=list)          # valores N, em ordem
    simbolos: dict[str, int] = field(default_factory=dict)  # contagem de ① ♪ 【 】
    rubis: list[tuple[str, str]] = field(default_factory=list)
    quebras: int = 0
    finais: dict[str, int] = field(default_factory=dict)    # ♪/① que fecham o texto JP
    destaques: list[str] = field(default_factory=list)      # textos JP dentro de 【】
    bloco_unico: tuple[str, str] | None = None              # (N, interior) se o texto inteiro é ｛N：…｝

    @property
    def vazio(self) -> bool:
        return not (self.fonte or any(self.simbolos.values()) or self.rubis)

    def descricao(self) -> str:
        partes = [f"｛{n}：" for n in self.fonte] + [s for s in SIMBOLOS for _ in range(self.simbolos.get(s, 0))]
        if self.rubis:
            partes.append("《rubi》")
        if self.quebras:
            partes.append("＿")
        return " ".join(partes)


def analisar(jp: str) -> Codigos:
    c = Codigos()
    c.fonte = [n for n, _ in RX_FONTE.findall(jp)]
    c.simbolos = {s: jp.count(s) for s in SIMBOLOS if s in jp}
    c.rubis = RX_RUBI.findall(jp)
    c.quebras = jp.count("＿")
    c.destaques = re.findall(r"【([^【】]*)】", jp)
    m = RX_FONTE.fullmatch(jp.strip())
    if m and "｛" not in m.group(2):
        c.bloco_unico = (m.group(1), m.group(2))
    resto = RX_FONTE.sub(lambda m: m.group(2), jp)
    fim = resto.rstrip(_FINAL_JP)
    for s in ("♪", "①"):
        k = 0
        while fim.endswith(s):
            k += 1
            fim = fim[:-1].rstrip(_FINAL_JP)
        if k:
            c.finais[s] = k
    return c


_HIRA = re.compile(r"^[\u3041-\u309fー]+$")


def _rubi(m, simplificar: bool) -> str:
    base, leitura = m.group(1), m.group(2).replace("\u3000", "").strip()
    if not simplificar:
        return f"{base}（{m.group(2)}）"
    if not leitura or _HIRA.match(leitura):
        return base                 # furigana (só pronúncia): o sentido está na base
    return f"{base}（{leitura}）"    # leitura em katakana/outra palavra = glosa com sentido próprio


def para_modelo(jp: str, simplificar_rubi: bool = True) -> str:
    """Texto JP com os códigos em forma que os modelos preservam melhor."""
    t = jp.replace("＿", "")
    t = RX_RUBI.sub(lambda m: _rubi(m, simplificar_rubi), t)
    t = RX_FONTE.sub(lambda m: f"<f{m.group(1)}>{m.group(2)}</f{m.group(1)}>", t)
    return t


def _limpar(t: str) -> str:
    return re.sub(r"[ 　]{2,}", " ", t).strip()


def para_modelo_unidade(jp: str, cod: Codigos, simplificar_rubi: bool = True) -> str:
    """Se o texto inteiro está num só bloco de fonte, o modelo recebe só o interior (o bloco é reposto depois)."""
    if cod.bloco_unico:
        return para_modelo(cod.bloco_unico[1], simplificar_rubi)
    return para_modelo(jp, simplificar_rubi)


_LIMITE_INI = set("。！？!?…‥、　 」』）)")
_LIMITE_FIM = set("。！？!?…‥　 「『（(")
_FIM_FRASE = re.compile(r"[。！？!?…‥―ー～っッ]$")
_SO_PONTUACAO = re.compile(r"^[\s　！？!?…‥。、―ー～・]*$")


def segmentos(jp: str) -> list[tuple[str | None, str]] | None:
    """Divide a fala em segmentos [(N ou None, texto)] quando TODO bloco de fonte coincide com limites de frase
    (início/fim da fala, espaço, ＿, pontuação, outro bloco). Assim cada bloco é traduzido sozinho e a associação
    bloco ↔ palavras fica garantida. → None se algum bloco está no meio de uma frase (fica a tradução com tags)."""
    t = jp
    ms = list(RX_FONTE.finditer(t))
    if not ms or (len(ms) == 1 and RX_FONTE.fullmatch(t.strip())):
        return None
    for m in ms:
        a, b = m.start(), m.end()
        ok_ini = a == 0 or t[a - 1] in _LIMITE_INI or t[a - 1] in "＿｝"
        ok_fim = b == len(t) or t[b] in _LIMITE_FIM or t[b] in "＿｛" or bool(_FIM_FRASE.search(m.group(2)))
        if not (ok_ini and ok_fim):
            return None
    seg, pos = [], 0
    for m in ms:
        if m.start() > pos:
            seg.append((None, t[pos:m.start()]))
        seg.append((m.group(1), m.group(2)))
        pos = m.end()
    if pos < len(t):
        seg.append((None, t[pos:]))
    return seg


def so_pontuacao(texto: str) -> bool:
    return bool(_SO_PONTUACAO.match(texto.replace("＿", "")))


def pontuacao_pt(texto: str) -> str:
    """Segmento só de pontuação/espaço: conversão tipográfica direta (não há o que traduzir)."""
    t = texto.replace("＿", " ").replace("　", " ").replace("！", "!").replace("？", "?").replace("。", ".")
    t = t.replace("、", ",").replace("―", "—").replace("ー", "—").replace("～", "~").replace("‥", "..")
    return t


def restaurar(resposta: str, cod: Codigos, termos: dict[str, str] | None = None) -> tuple[str, list[str]]:
    """Resposta do modelo → PT no formato do projeto. → (pt, avisos).
    termos = {jp: pt} do glossário, usado só para repor 【】 em volta de um termo inequívoco."""
    avisos = []
    t = resposta.replace("\r", "").replace("\t", " ")
    if "\n" in t.strip():
        t = " ".join(x.strip() for x in t.split("\n") if x.strip())
    if "＿" in t or "¶" in t:
        t = t.replace("＿", " ").replace("¶", " ")
        avisos.append("o modelo inseriu ＿/¶; removidos (a quebra é automática)")
    # espaços colados por dentro das tags passam para fora: "<f150> Nossa! </f150>" -> " <f150>Nossa!</f150> "
    t = re.sub(r"<f(\d+)>\s+", r" <f\1>", t)
    t = re.sub(r"\s+</f(\d+)>", r"</f\1> ", t)
    t = RX_TAG.sub(lambda m: f"｛{m.group(1)}：{m.group(2)}｝", t)
    t = re.sub(r"\s+([,.;:!?])(?=\s|$|｝)", r"\1", t)   # só o espaço deixado pela movimentação das tags
    t = _limpar(t)
    if cod.bloco_unico and "｛" not in t:
        t = f"｛{cod.bloco_unico[0]}：{t}｝"
        avisos.append(f"bloco ｛{cod.bloco_unico[0]}：｝ que envolve a fala inteira reposto pelo programa")
    if cod.destaques and t.count("【") == 0 and t.count("】") == 0 and termos:
        for dj in cod.destaques:
            alvo = termos.get(dj)
            if alvo and len(re.findall(re.escape(alvo), t)) == 1:
                t = t.replace(alvo, f"【{alvo}】")
                avisos.append(f"【】 reposto em volta de '{alvo}' (termo do glossário para 【{dj}】)")
    for s, k in cod.finais.items():
        if t.count(s) == 0 and cod.simbolos.get(s, 0) == k:
            t = t.rstrip() + s * k
            avisos.append(f"{s} final do JP reposto no fim do PT (o modelo o omitiu)")
    return t, avisos


def conferir(pt: str, cod: Codigos) -> list[str]:
    """Erros estruturais (qualquer um invalida a tradução)."""
    erros = []
    n_pt = [n for n, _ in RX_FONTE.findall(pt)]
    if n_pt != cod.fonte:
        erros.append(f"blocos de fonte: JP {['｛%s：' % n for n in cod.fonte]} ≠ PT {['｛%s：' % n for n in n_pt]}")
    if pt.count("｛") != pt.count("｝") or pt.count("｛") != len(n_pt):
        erros.append("chaves ｛｝ desbalanceadas ou malformadas no PT")
    if re.search(r"</?f\d*>?|<f\d+", pt):
        erros.append("tag de fonte não restaurada (<fN>…</fN> sem par)")
    for blk in RX_FONTE.findall(pt):
        if not blk[1].strip():
            erros.append(f"bloco ｛{blk[0]}：｝ vazio no PT")
    for s in SIMBOLOS:
        a, b = cod.simbolos.get(s, 0), pt.count(s)
        if a != b:
            erros.append(f"símbolo {s}: JP tem {a}, PT tem {b}")
    if "《" in pt or "》" in pt:
        erros.append("rubi 《》 no PT (traduza o sentido, sem rubi)")
    if "「" in pt or "」" in pt:
        erros.append("「」 no PT (o texto vai sem nome e sem 「」)")
    if "\t" in pt or "\n" in pt:
        erros.append("TAB/quebra de linha real no PT")
    return erros
