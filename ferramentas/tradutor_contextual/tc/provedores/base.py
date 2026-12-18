"""Interface comum dos provedores de tradução."""
from __future__ import annotations

from dataclasses import dataclass, field


class ErroProvedor(Exception):
    """Falha do provedor. `transitoria` = vale tentar de novo (rede, tempo esgotado, servidor ocupado)."""

    def __init__(self, msg: str, transitoria: bool = True):
        super().__init__(msg)
        self.transitoria = transitoria


@dataclass
class Resposta:
    texto: str                                   # saída bruta do provedor (antes da restauração de códigos)
    campos_enviados: list[str] = field(default_factory=list)
    meta: dict = field(default_factory=dict)     # tempo, tokens, motivo de término…


@dataclass
class Capacidades:
    local: bool
    contexto: str          # "completo" (prompt com todos os campos) | "parcial" (campo context) | "nenhum"
    glossario: str         # "prompt" | "nativo" | "nenhum"
    custo: str
    testado: bool          # testado de ponta a ponta com o serviço real nesta máquina


class Provedor:
    nome = "base"
    capacidades = Capacidades(False, "nenhum", "nenhum", "?", False)

    def __init__(self, modelo: str | None = None, **opcoes):
        self.modelo = modelo
        self.opcoes = opcoes

    def disponivel(self) -> tuple[bool, str]:
        raise NotImplementedError

    def traduzir(self, unidade, estilo: str = "", correcao: str | None = None, receita: str | None = None,
                 fonte: str | None = None) -> Resposta:
        raise NotImplementedError

    def identificacao(self) -> str:
        return f"{self.nome}/{self.modelo}" if self.modelo else self.nome
