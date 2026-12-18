"""Provedor SIMULADO — só para testes automatizados do programa. Não traduz nada.

Devolve respostas tiradas de um dicionário {jp: resposta} fornecido pelo teste e pode simular falhas.
Toda saída é marcada pelo processador como `provedor=simulado`; o CLI exige --permitir-simulado.
"""
from __future__ import annotations

import re

from .. import prompt
from .base import Capacidades, ErroProvedor, Provedor, Resposta


class Simulado(Provedor):
    nome = "simulado"
    capacidades = Capacidades(local=True, contexto="completo", glossario="prompt", custo="—", testado=True)

    def __init__(self, modelo=None, respostas: dict | None = None, falhar: set | None = None,
                 falhar_vezes: int = 0, interromper_apos: int | None = None, **opcoes):
        super().__init__(modelo or "teste", **opcoes)
        self.respostas = respostas or {}
        self.falhar = falhar or set()          # JPs que sempre falham (erro não transitório)
        self.falhar_vezes = falhar_vezes       # primeiras N chamadas falham com erro transitório
        self.interromper_apos = interromper_apos
        self.chamadas = 0
        self.pedidos: list[tuple[list[dict], list[str]]] = []

    def disponivel(self):
        return True, "provedor simulado (testes)"

    def traduzir(self, unidade, estilo: str = "", correcao: str | None = None, receita: str | None = None,
                 fonte: str | None = None) -> Resposta:
        self.chamadas += 1
        if self.interromper_apos is not None and self.chamadas > self.interromper_apos:
            raise KeyboardInterrupt("interrupção simulada")
        msgs, campos = prompt.montar(unidade, "chat", estilo, correcao, receita or "completo", fonte)
        self.pedidos.append((msgs, campos))
        if self.chamadas <= self.falhar_vezes:
            raise ErroProvedor("falha de rede simulada", transitoria=True)
        if unidade.jp in self.falhar:
            raise ErroProvedor("falha permanente simulada", transitoria=False)
        r = self.respostas.get(fonte if fonte is not None else unidade.jp)
        if isinstance(r, list):          # sequência de respostas por tentativa
            r = r.pop(0) if len(r) > 1 else r[0]
        if r is None:
            raise ErroProvedor("sem resposta simulada para esta unidade", transitoria=False)
        return Resposta(r, campos, {"segundos": 0})


class SimuladoConversa(Simulado):
    """Simulado para a estratégia em etapas: `conversar` devolve respostas por papel.
    rascunhos = {EN: rascunho}; revisoes = {JP: json_str ou [json_str, ...] por tentativa}."""

    def __init__(self, modelo=None, rascunhos: dict | None = None, revisoes: dict | None = None,
                 falhar_conversa: set | None = None, **kw):
        super().__init__(modelo, **kw)
        self.rascunhos = rascunhos or {}
        self.revisoes = revisoes or {}
        self.falhar_conversa = falhar_conversa or set()
        self.conversas: list[tuple[list[dict], dict | None]] = []

    def conversar(self, msgs, esquema=None):
        self.chamadas += 1
        if self.interromper_apos is not None and self.chamadas > self.interromper_apos:
            raise KeyboardInterrupt("interrupção simulada")
        self.conversas.append((msgs, esquema))
        txt = msgs[-1]["content"]
        if esquema is None:
            en = txt.rsplit("\n\n\n", 1)[-1].strip()
            if en in self.falhar_conversa:
                raise ErroProvedor("falha simulada no rascunho", transitoria=False)
            r = self.rascunhos.get(en)
        else:
            todo = "\n".join(m["content"] for m in msgs)
            jp = re.search(r"JAPANESE \(authority\): (.*)", todo).group(1).strip()
            if jp in self.falhar_conversa:
                raise ErroProvedor("falha simulada na revisão", transitoria=False)
            r = self.revisoes.get(jp)
            if isinstance(r, list):
                r = r.pop(0) if len(r) > 1 else r[0]
        if r is None:
            raise ErroProvedor("sem resposta simulada", transitoria=False)
        return Resposta(r, [], {"segundos": 0})
