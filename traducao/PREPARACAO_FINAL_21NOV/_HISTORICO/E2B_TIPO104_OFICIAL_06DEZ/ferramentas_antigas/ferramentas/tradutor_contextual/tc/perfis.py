"""Perfis de colunas: como cada formato de planilha se mapeia para os campos canônicos do tradutor.

Campos canônicos: id (lista de colunas), jp, en, es, falante, genero_falante, ouvinte, genero_ouvinte,
contexto (lista de colunas, rotuladas), tipo, codigos, pt, pt_atual, estado, observacoes.
Só `pt`, `estado` e `observacoes` são editáveis; todo o resto é conferido byte a byte na validação.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Perfil:
    nome: str
    id: list[str]
    jp: str
    pt: str
    en: str | None = None
    es: str | None = None
    falante: str | None = None
    genero_falante: str | None = None
    ouvinte: str | None = None
    genero_ouvinte: str | None = None
    contexto: list[str] = field(default_factory=list)
    tipo: str | None = None
    codigos: str | None = None
    pt_atual: str | None = None
    estado: str | None = None
    observacoes: str | None = None
    agrupar_por: str | None = None   # coluna que define a "cena" para as falas vizinhas
    antes_col: str | None = None     # colunas com as falas vizinhas no formato de humana_disco2 ("@idx fal: jp → pt ‖ …")
    depois_col: str | None = None

    @property
    def editaveis(self) -> list[str]:
        return [c for c in (self.pt, self.estado, self.observacoes) if c]

    def colunas_usadas(self) -> list[str]:
        cs = list(self.id) + [self.jp, self.pt] + list(self.contexto)
        cs += [c for c in (self.en, self.es, self.falante, self.genero_falante, self.ouvinte, self.genero_ouvinte,
                           self.tipo, self.codigos, self.pt_atual, self.estado, self.observacoes, self.agrupar_por,
                           self.antes_col, self.depois_col) if c]
        return cs

    def conferir(self, cabecalho: list[str]) -> list[str]:
        return [c for c in self.colunas_usadas() if c not in cabecalho]

    @classmethod
    def de_json(cls, caminho: str | Path) -> "Perfil":
        d = json.loads(Path(caminho).read_text(encoding="utf-8"))
        return cls(**d)


# Perfis embutidos (cabeçalhos reais do projeto Oreimo; ver README §Integração)
EMBUTIDOS = {
    # traducao/disco2/humana/devolucoes_codex/TRADUCAO_FINAL_PENDENTE.tsv
    "final_pendente": Perfil(
        nome="final_pendente", id=["cena", "idx"], jp="jp", en="en", es="es", falante="falante", ouvinte="ouvinte",
        contexto=["contexto"], codigos="codigos", pt="pt", estado="estado", observacoes="observacoes",
        agrupar_por="cena"),
    # traducao/disco2/humana/pendentes.tsv (e os lotes no mesmo formato)
    "humana_d2": Perfil(
        nome="humana_d2", id=["cena", "idx"], jp="jp", en="en", es="es", falante="locutor_pt",
        genero_falante="genero_locutor", ouvinte="destinatario", genero_ouvinte="genero_destinatario",
        contexto=["situacao_cena", "personagens_cena", "relacao", "evidencia_destinatario", "forma_enunciado",
                  "notas_linguisticas", "alinhamento_en", "alinhamento_es", "contexto_antes", "contexto_depois"],
        tipo="tipo", codigos="codigos", pt="pt", estado="estado", observacoes="observacoes", agrupar_por="cena",
        antes_col="contexto_antes", depois_col="contexto_depois"),
    # traducao/disco2/humana/auditoria_fidelidade_revisao.tsv (propostas de revisão: pt_atual -> pt)
    "revisao_d2": Perfil(
        nome="revisao_d2", id=["cena", "idx"], jp="jp", en="en", es="es", falante="locutor_pt",
        genero_falante="genero_locutor", ouvinte="destinatario", genero_ouvinte="genero_destinatario",
        contexto=["situacao_cena", "personagens_cena", "relacao", "evidencia_destinatario", "forma_enunciado",
                  "notas_linguisticas", "alinhamento_en", "alinhamento_es", "contexto_antes", "contexto_depois"],
        tipo="tipo", codigos="codigos", pt="pt", pt_atual="pt_atual", estado="estado", observacoes="observacoes",
        agrupar_por="cena", antes_col="contexto_antes", depois_col="contexto_depois"),
    # traducao/disco1/auditoria_fidelidade/ocorrencias.tsv (propostas de revisão: PT_ATUAL -> PT_CORRIGIDO).
    # Não tem coluna de observações: a origem automática fica registrada só no checkpoint.
    "auditoria_d1": Perfil(
        nome="auditoria_d1", id=["CENA", "IDX"], jp="JP", en="EN", es="ES", falante="FALANTE", ouvinte="OUVINTE",
        contexto=["CONTEXTO", "MOTIVO", "ALINHAMENTO_EN", "ALINHAMENTO_ES"], pt="PT_CORRIGIDO", pt_atual="PT_ATUAL",
        estado="ESTADO", agrupar_por="CENA"),
}


def detectar(cabecalho: list[str]) -> Perfil | None:
    """Escolhe o perfil embutido mais específico cujas colunas existem todas no cabeçalho."""
    candidatos = [p for p in EMBUTIDOS.values() if not p.conferir(cabecalho)]
    if not candidatos:
        return None
    return max(candidatos, key=lambda p: len(p.colunas_usadas()))


def obter(nome_ou_arquivo: str | None, cabecalho: list[str]) -> Perfil:
    if nome_ou_arquivo:
        p = EMBUTIDOS.get(nome_ou_arquivo) or Perfil.de_json(nome_ou_arquivo)
    else:
        p = detectar(cabecalho)
        if p is None:
            raise ValueError(f"nenhum perfil reconhece as colunas {cabecalho}; use --perfil ARQ.json "
                             "(ver config/perfil_exemplo.json)")
    falta = p.conferir(cabecalho)
    if falta:
        raise ValueError(f"perfil {p.nome}: colunas ausentes na planilha: {falta}")
    return p


# ---------------------------------------------------------------- pessoas (falante/ouvinte)
NAO_DETERMINADO, NAO_SE_APLICA = "nao_determinado", "nao_se_aplica"
_GEN = [(re.compile(r"\bmasculin[oa]\b|\bmale\b|\bhomem\b", re.I), "masculino"),
        (re.compile(r"\bfeminin[oa]\b|\bfemale\b|\bmulher\b", re.I), "feminino")]
_ND = re.compile(r"n[ãa]o\s+determinad|indeterminad|desconhecid|unknown", re.I)
_NA = re.compile(r"n[ãa]o\s+se\s+aplica|^\s*[—-]\s*$", re.I)
_NARR = re.compile(r"narra[çc][ãa]o|pensamento|narrador", re.I)


@dataclass
class Pessoa:
    nome: str | None
    genero: str              # masculino | feminino | misto | nao_determinado | nao_se_aplica
    detalhe: str = ""        # texto original do campo, sem alteração


def _genero_de(texto: str) -> str | None:
    achados = {g for rx, g in _GEN if rx.search(texto)}
    if len(achados) == 2:
        return "misto"
    return achados.pop() if achados else None


def pessoas(campo: str, genero_col: str = "") -> tuple[list[Pessoa], bool]:
    """→ (pessoas, é_narração). Aceita "Nome (FEMININO) — fala", "A (MASCULINO), B (FEMININO)",
    "NÃO DETERMINADO", "NÃO SE APLICA (narração)", "—" e coluna de gênero separada ("masculino (narrador: X)")."""
    campo = (campo or "").strip()
    genero_col = (genero_col or "").strip()
    narracao = bool(_NARR.search(campo) or _NARR.search(genero_col))
    detalhe = " / ".join(x for x in (campo, genero_col) if x)
    if not campo and not genero_col:
        return [], narracao
    if _NA.search(campo) and not _genero_de(genero_col):
        return [Pessoa(None, NAO_SE_APLICA, detalhe)], narracao
    if re.match(r"\s*n[ãa]o\s+determinad", campo, re.I) or (not campo and _ND.search(genero_col)):
        return [Pessoa(None, _genero_de(genero_col) or NAO_DETERMINADO, detalhe)], narracao
    itens = [(n.strip(" —-"), g) for n, g in re.findall(r"([^,;/+()]+?)\s*\(([^)]*)\)", campo) if _genero_de(g)]
    if itens:
        ps = [Pessoa(re.sub(r"^(e|and)\s+", "", n, flags=re.I) or None, _genero_de(g), detalhe) for n, g in itens]
        return ps, narracao
    nome = re.sub(r"\s*[—-]\s*(fala|narra|pensamento).*$", "", campo, flags=re.I).strip() or None
    if nome in ("—", "-"):
        nome = None
    g = _genero_de(genero_col) or _genero_de(campo) or NAO_DETERMINADO
    return [Pessoa(nome, g, detalhe)], narracao
