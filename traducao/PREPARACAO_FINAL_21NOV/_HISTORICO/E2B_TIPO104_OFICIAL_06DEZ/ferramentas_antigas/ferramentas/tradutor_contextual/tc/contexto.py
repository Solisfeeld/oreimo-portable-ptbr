"""Preparador de contexto: transforma cada linha da planilha numa Unidade com tudo o que o provedor pode usar.

Distingue referência AUSENTE (campo vazio ou "—") de referência presente. Nada é inventado: se o falante
não está determinado, a unidade diz isso explicitamente ao provedor.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from . import codigos as cod
from .perfis import NAO_DETERMINADO, NAO_SE_APLICA, Perfil, Pessoa, pessoas
from .planilha import Planilha, sha

AUSENTE_V1 = re.compile(r"^\s*(|—|-|–|n/?a|\(sem [^)]*\)|sem (en|es|referência))\s*$", re.I)
AUSENTE = re.compile(r"^\s*(|—|-|–|n/?a|\(sem [^)]*\)|sem (en|es|referência)|n[ãa]o\s+dispon[íi]vel|"
                     r"n[ãa]o\s+determinad[oa])\s*$", re.I)
# trechos de nota que são só controle interno (não informam nada sobre a fala)
_RUIDO = re.compile(r"n[ãa]o\s+determinad|ainda n[ãa]o lida|s[óo] quem fala|ver contexto|pelo texto EN|"
                    r"id de voz|alinhad|mudos|\(\{|locutores nas falas", re.I)
# colunas de controle interno de humana_disco2: não vão para os pedidos novos (a receita v1 ainda as envia)
COLUNAS_CONTROLE = {"personagens_cena", "evidencia_destinatario", "forma_enunciado", "alinhamento_en", "alinhamento_es"}


def ref(valor: str) -> str | None:
    return None if AUSENTE.match(valor or "") else valor.strip()


def ref_v1(valor: str) -> str | None:
    return None if AUSENTE_V1.match(valor or "") else valor.strip()


def nota_limpa(txt: str) -> str:
    partes = [x.strip() for x in re.split(r";\s*", txt) if x.strip()]
    return "; ".join(x for x in partes if not _RUIDO.search(x))


def vizinhos_coluna(txt: str) -> list[dict]:
    """'@12 京介: 本文 → PT ‖ @13 narracao: …' (formato de humana_disco2) → falas vizinhas, SEM o PT."""
    out = []
    for item in (txt or "").split("‖"):
        m = re.match(r"\s*@(\d+)\s+([^:：]+)[:：]\s*(.*?)(?:\s+→\s+.*)?\s*$", item)
        if m and m.group(3):
            fal = m.group(2).strip()
            out.append({"idx": m.group(1), "falante": "(narração)" if fal in ("narracao", "narração") else fal,
                        "jp": m.group(3).strip(), "pt": None, "origem": "cena"})
    return out


# ---------------------------------------------------------------- glossário / personagens / relações
_JA = re.compile(r"[\u3040-\u30ff\u3400-\u9fff々〆ｦ-ﾟ]")


def normalizar_termo(jp: str, pt: str, nota: str = "") -> list[tuple[str, str, str]]:
    """Lê uma linha do glossário como ele está escrito (com anotações) e devolve [(jp, pt, nota)] utilizáveis.
    O arquivo NÃO é alterado. Regras (medidas em 06/11: 118 de 323 linhas tinham anotação no jp):
      * linha sem japonês no jp (regra de estilo, ex. "Ordem dos nomes") ou com referência de cena (@) → ignorada;
      * "(...)"/"（...）" no jp → vai para a nota; "**", "`", "*" saem do jp e do pt;
      * "[provisório]" no pt → sai do pt e fica "provisório" na nota;
      * "A / B" no jp: com o mesmo número de alternativas no pt, pareia; senão todas recebem o pt inteiro;
      * "〜"/"～" no jp = trecho variável."""
    if "@" in jp or not _JA.search(jp):
        return []
    notas = [nota] if nota else []
    for m in re.findall(r"[（(]([^)）]*)[)）]", jp):
        notas.append(m)
    j = re.sub(r"\s*[（(][^)）]*[)）]", "", jp)
    j = j.replace("**", "").replace("`", "").replace("～", "〜").strip()
    m = re.search(r"\s+[A-Za-zÀ-ú\"“]", j)
    if m:                                   # "兄貴 como tratamento/chamado" → chave 兄貴, resto vai para a nota
        notas.append(j[m.start():].strip())
        j = j[:m.start()].strip()
    t = pt
    if re.search(r"\[provis[óo]rio\]", t, re.I):
        notas.append("provisório")
        t = re.sub(r"\s*\*{0,2}\[provis[óo]rio\]\*{0,2}", "", t, flags=re.I)
    t = t.replace("**", "").replace("`", "").strip().strip("*").strip()
    alt_j = [x.strip() for x in j.split(" / ") if x.strip()]
    alt_p = [x.strip() for x in t.split(" / ") if x.strip()]
    pares = list(zip(alt_j, alt_p)) if len(alt_j) == len(alt_p) > 1 else [(a, t) for a in alt_j]
    nota_f = "; ".join(dict.fromkeys(x for x in notas if x))
    return [(a, b, nota_f) for a, b in pares if a and b and _JA.search(a) and len(a.replace("〜", "")) >= 1]

@dataclass
class Termo:
    jp: str
    pt: str
    nota: str = ""
    genero: str = ""
    origem: str = ""


class Glossario:
    def __init__(self):
        self.termos: dict[str, Termo] = {}
        self.estilos: dict[str, str] = {}          # nome PT do personagem -> como fala
        self.relacoes: dict[frozenset, str] = {}    # {jp_a, jp_b} -> relação
        self.arquivos: list[str] = []
        self.apelidos: dict[str, str] = {}          # ex.: Kiririn -> Kirino (persona da mesma personagem)

    def estilo_de(self, nome: str | None) -> str | None:
        if not nome:
            return None
        return self.estilos.get(nome) or self.estilos.get(self.apelidos.get(nome, ""))

    def carregar_tsv(self, caminho: str | Path) -> int:
        p = Planilha.ler(caminho)
        if p.tem("a") and p.tem("b") and p.tem("relacao"):
            return self._carregar_relacoes(p)
        if not (p.tem("jp") and p.tem("pt")):
            raise ValueError(f"{caminho}: glossário precisa das colunas jp e pt (ou a, b, relacao)")
        n = 0
        for i in range(len(p.linhas)):
            jp0, pt0 = p.valor(i, "jp").strip(), p.valor(i, "pt").strip()
            if not jp0 or not pt0:
                continue
            nota0 = (p.valor(i, "nota") or p.valor(i, "descricao")).strip()
            for jp, pt, nota in normalizar_termo(jp0, pt0, nota0):
                n += self._acrescentar(jp, pt, nota, p.valor(i, "genero").strip(), Path(caminho).name,
                                       p.valor(i, "descricao").strip())
        self.arquivos.append(str(caminho))
        return n

    def _acrescentar(self, jp, pt, nota, genero, origem, descricao) -> int:
        if True:
            if jp in self.termos:   # o primeiro arquivo tem prioridade no PT; só completa gênero/descrição
                t = self.termos[jp]
                if not t.genero and genero and t.pt == pt:
                    t.genero = genero
                    t.nota = t.nota or descricao
                elif t.pt != pt and not genero and pt not in t.nota:
                    # mesmo termo com outro sentido no glossário: vira alternativa (o contexto decide)
                    t.nota = "; ".join(x for x in (t.nota, f"outro sentido: {pt}" + (f" ({nota})" if nota else "")) if x)
                return 0
            self.termos[jp] = Termo(jp, pt, nota, genero, origem)
            return 1

    def _carregar_relacoes(self, p: Planilha) -> int:
        for i in range(len(p.linhas)):
            a, b, r = p.valor(i, "a").strip(), p.valor(i, "b").strip(), p.valor(i, "relacao").strip()
            if a and b and r:
                self.relacoes[frozenset((a, b))] = r
        self.arquivos.append(p.origem)
        return len(self.relacoes)

    def carregar_estilos_md(self, caminho: str | Path) -> int:
        """Lê tabelas Markdown cuja 1ª célula é o nome PT de um personagem do glossário (ex.: GLOSSARIO.md §4)."""
        nomes = {t.pt for t in self.termos.values() if t.genero}
        n = 0
        for lin in Path(caminho).read_text(encoding="utf-8").splitlines():
            cel = [c.strip() for c in lin.strip().strip("|").split("|")]
            if len(cel) >= 3 and lin.lstrip().startswith("|"):
                chave = re.sub(r"\s*\(.*$", "", cel[0])
                if chave in nomes and chave not in self.estilos:
                    self.estilos[chave] = f"JP: {cel[1]} — PT: {cel[2]}"
                    n += 1
        return n

    def jp_de(self, nome_pt: str | None) -> str | None:
        if not nome_pt:
            return None
        for t in self.termos.values():
            if t.pt == nome_pt and t.genero:
                return t.jp
        return None

    def relacao(self, a_pt: str | None, b_pt: str | None) -> str | None:
        a, b = self.jp_de(a_pt), self.jp_de(b_pt)
        return self.relacoes.get(frozenset((a, b))) if a and b and a != b else None

    def ocorrencias(self, jp: str, limite: int = 20) -> list[Termo]:
        """Termos cujo JP aparece no texto, do mais longo ao mais curto, sem repetir subtermos já cobertos."""
        texto = cod.RX_FONTE.sub(lambda m: m.group(2), jp).replace("＿", "")
        achados, cobertos = [], []
        for t in sorted(self.termos.values(), key=lambda x: -len(x.jp)):
            rx = re.escape(t.jp).replace("〜", ".{1,40}?") if "〜" in t.jp else re.escape(t.jp)
            ms = [(m.start(), m.end()) for m in re.finditer(rx, texto)]
            livres = [(a, b) for a, b in ms if not any(x <= a < y for x, y in cobertos)]
            if livres:
                achados.append(t)
                cobertos += livres
            if len(achados) >= limite:
                break
        return achados


# ---------------------------------------------------------------- vizinhos reais (arquivos de cena do projeto)
class CenasOreimo:
    """Falas vizinhas a partir de traducao/discoN/cenas/<CENA>.txt (somente leitura, via tradfile do projeto)."""

    def __init__(self, pasta: str | Path):
        self.pasta = Path(pasta)
        raiz = self.pasta.resolve()
        while raiz != raiz.parent and not (raiz / "ferramentas" / "tradfile.py").exists():
            raiz = raiz.parent
        if not (raiz / "ferramentas" / "tradfile.py").exists():
            raise FileNotFoundError("ferramentas/tradfile.py do projeto não encontrado acima de " + str(pasta))
        sys.path.insert(0, str(raiz / "ferramentas"))
        import tradfile  # noqa: E402
        self._tf = tradfile
        self._cache: dict[str, list] = {}

    def entradas(self, cena: str):
        if cena not in self._cache:
            arq = self.pasta / f"{cena}.txt"
            if not arq.exists():
                arq = self.pasta / f"_{cena.lstrip('_')}.txt"
            self._cache[cena] = self._tf.parse(arq)[1] if arq.exists() else []
        return self._cache[cena]

    def vizinhos(self, cena: str, idx: str, n: int) -> tuple[list[dict], list[dict]]:
        ents = [e for e in self.entradas(cena) if e.type == 100]
        try:
            k = next(i for i, e in enumerate(ents) if str(e.idx) == str(idx))
        except StopIteration:
            return [], []
        def d(e):
            return {"idx": e.idx, "falante": e.speaker_jp or "(narração)", "jp": e.jp, "pt": e.pt or None, "origem": "cena"}
        return [d(e) for e in ents[max(0, k - n):k]], [d(e) for e in ents[k + 1:k + 1 + n]]


# ---------------------------------------------------------------- unidade
@dataclass
class Unidade:
    linha: int                    # índice da linha de dados (0 = primeira após o cabeçalho)
    chave: str                    # identificadores unidos por "|"
    ids: dict[str, str]
    jp: str
    jp_sha: str
    fonte_modelo: str             # JP com códigos protegidos (para o provedor)
    codigos: cod.Codigos
    en: str | None
    es: str | None
    falantes: list[Pessoa]
    ouvintes: list[Pessoa]
    narracao: bool
    tipo: str | None
    contexto: list[tuple[str, str]]          # (rótulo, texto), só os não vazios
    glossario: list[Termo]
    relacao: str | None
    estilo_falante: str | None
    antes: list[dict] = field(default_factory=list)
    depois: list[dict] = field(default_factory=list)
    pt_atual: str | None = None   # modo revisão
    segmento_com_linha: bool = True   # ao traduzir um segmento de bloco, mostrar a linha inteira como contexto
    pt_existente: str = ""        # PT já presente na planilha (a unidade é pulada)
    codigos_coluna: str = ""      # o que a planilha declara em `codigos` (conferido contra o JP)
    # representação da 1ª versão (receita "v1", só para o benchmark comparativo)
    fonte_v1: str = ""
    en_v1: str | None = None
    es_v1: str | None = None
    contexto_v1: list = field(default_factory=list)
    antes_v1: list = field(default_factory=list)
    depois_v1: list = field(default_factory=list)

    @property
    def ausentes(self) -> list[str]:
        a = []
        if self.en is None:
            a.append("EN")
        if self.es is None:
            a.append("ES")
        return a


def preparar(p: Planilha, perfil: Perfil, gloss: Glossario | None = None, cenas: CenasOreimo | None = None,
             vizinhos: int = 2) -> list[Unidade]:
    gloss = gloss or Glossario()
    uns = []
    for i in range(len(p.linhas)):
        ids = {c: p.valor(i, c) for c in perfil.id}
        jp = p.valor(i, perfil.jp)
        c = cod.analisar(jp)
        fal, narr1 = pessoas(p.valor(i, perfil.falante), p.valor(i, perfil.genero_falante))
        ouv, narr2 = pessoas(p.valor(i, perfil.ouvinte), p.valor(i, perfil.genero_ouvinte))
        ctx_v1 = [(col, p.valor(i, col).strip()) for col in perfil.contexto if ref_v1(p.valor(i, col))]
        ctx = [(col, nota_limpa(p.valor(i, col))) for col in perfil.contexto
               if col not in (perfil.antes_col, perfil.depois_col) and col not in COLUNAS_CONTROLE
               and ref(p.valor(i, col))]
        ctx = [(c, t) for c, t in ctx if t]
        nome_f = fal[0].nome if len(fal) == 1 else None
        nome_o = ouv[0].nome if len(ouv) == 1 else None
        u = Unidade(
            linha=i, chave="|".join(ids.values()) if ids else str(i + 2), ids=ids, jp=jp, jp_sha=sha(jp),
            fonte_modelo=cod.para_modelo_unidade(jp, c), codigos=c,
            en=ref(p.valor(i, perfil.en)), es=ref(p.valor(i, perfil.es)),
            falantes=fal, ouvintes=ouv, narracao=narr1, tipo=ref(p.valor(i, perfil.tipo)), contexto=ctx,
            glossario=gloss.ocorrencias(jp), relacao=gloss.relacao(nome_f, nome_o),
            estilo_falante=gloss.estilo_de(nome_f),
            pt_atual=ref(p.valor(i, perfil.pt_atual)) if perfil.pt_atual else None,
            pt_existente=p.valor(i, perfil.pt).strip(), codigos_coluna=p.valor(i, perfil.codigos),
            fonte_v1=cod.para_modelo_unidade(jp, c, simplificar_rubi=False),
            en_v1=ref_v1(p.valor(i, perfil.en)), es_v1=ref_v1(p.valor(i, perfil.es)), contexto_v1=ctx_v1)
        uns.append(u)
    # vizinhos: arquivos de cena (se fornecidos) ou linhas próximas da mesma cena na própria planilha
    grupo = perfil.agrupar_por
    for k, u in enumerate(uns):
        if cenas and grupo and len(perfil.id) >= 2:
            u.antes, u.depois = cenas.vizinhos(u.ids[perfil.id[0]], u.ids[perfil.id[1]], vizinhos)
            u.antes_v1, u.depois_v1 = u.antes, u.depois
            if u.antes or u.depois:
                continue
        if vizinhos <= 0:
            continue
        col_a = vizinhos_coluna(p.valor(u.linha, perfil.antes_col)) if perfil.antes_col else []
        col_d = vizinhos_coluna(p.valor(u.linha, perfil.depois_col)) if perfil.depois_col else []
        g = p.valor(u.linha, grupo) if grupo else None
        mesmos = [x for x in uns if (p.valor(x.linha, grupo) if grupo else None) == g]
        j = mesmos.index(u)
        def d(x):
            return {"idx": x.chave, "falante": "; ".join(f.nome or "?" for f in x.falantes) or "?", "jp": x.jp,
                    "pt": x.pt_existente or None, "origem": "planilha"}
        u.antes_v1 = [d(x) for x in mesmos[max(0, j - vizinhos):j]]
        u.depois_v1 = [d(x) for x in mesmos[j + 1:j + 1 + vizinhos]]
        u.antes = col_a[-vizinhos:] if (col_a or col_d) else u.antes_v1
        u.depois = col_d[:vizinhos] if (col_a or col_d) else u.depois_v1
    return uns
