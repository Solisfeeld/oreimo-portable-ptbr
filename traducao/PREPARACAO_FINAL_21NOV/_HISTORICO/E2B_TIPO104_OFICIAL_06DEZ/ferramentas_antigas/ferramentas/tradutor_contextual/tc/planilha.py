"""Leitura e gravação de planilhas TSV (formato principal) com ida e volta byte a byte.

Não usa o módulo csv: o projeto grava TSV "sem delimitador de texto" (aspas são texto comum), então a
divisão é literal por TAB e por quebra de linha. Linhas não alteradas são regravadas exatamente como lidas
(mesmo BOM, mesmo fim de linha, mesma presença de quebra final).
"""
from __future__ import annotations

import hashlib
import os
import shutil
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path


class ErroPlanilha(Exception):
    pass


@dataclass
class Planilha:
    cabecalho: list[str]
    linhas: list[list[str]]
    fim_linha: str = "\n"
    bom: bool = False
    quebra_final: bool = True
    origem: str = ""
    _indice: dict = field(default_factory=dict, repr=False)

    # ---------- leitura ----------
    @classmethod
    def de_texto(cls, texto: str, origem: str = "") -> "Planilha":
        bom = texto.startswith("﻿")
        if bom:
            texto = texto[1:]
        fim = "\r\n" if "\r\n" in texto.split("\n", 1)[0] + "\n" else "\n"
        quebra_final = texto.endswith("\n")
        corpo = texto[:-len(fim)] if texto.endswith(fim) else (texto[:-1] if quebra_final else texto)
        brutas = corpo.split(fim) if corpo else []
        if fim == "\n" and any("\r" in b for b in brutas):
            raise ErroPlanilha(f"{origem}: mistura de fins de linha CRLF/LF")
        if not brutas:
            raise ErroPlanilha(f"{origem}: arquivo vazio (sem cabeçalho)")
        cab = brutas[0].split("\t")
        if len(set(cab)) != len(cab):
            raise ErroPlanilha(f"{origem}: cabeçalho com colunas repetidas: {cab}")
        linhas = []
        for n, b in enumerate(brutas[1:], start=2):
            campos = b.split("\t")
            if len(campos) != len(cab):
                raise ErroPlanilha(f"{origem}:{n}: {len(campos)} campos, cabeçalho tem {len(cab)} "
                                   "(TAB ou quebra de linha dentro de um campo?)")
            linhas.append(campos)
        return cls(cab, linhas, fim, bom, quebra_final, origem)

    @classmethod
    def ler(cls, caminho: str | os.PathLike) -> "Planilha":
        p = Path(caminho)
        if p.suffix.lower() == ".xlsx":
            from . import xlsx
            cab, linhas = xlsx.ler(p)
            return cls(cab, linhas, "\n", False, True, str(p))
        dados = p.read_bytes()
        try:
            texto = dados.decode("utf-8")
        except UnicodeDecodeError as e:
            raise ErroPlanilha(f"{p}: não é UTF-8 ({e})") from None
        return cls.de_texto(texto, str(p))

    # ---------- acesso ----------
    def col(self, nome: str) -> int:
        try:
            return self.cabecalho.index(nome)
        except ValueError:
            raise ErroPlanilha(f"coluna inexistente: {nome!r} (colunas: {self.cabecalho})") from None

    def tem(self, nome: str | None) -> bool:
        return bool(nome) and nome in self.cabecalho

    def valor(self, i: int, nome: str | None) -> str:
        if not self.tem(nome):
            return ""
        return self.linhas[i][self.col(nome)]

    def definir(self, i: int, nome: str, valor: str) -> None:
        if "\t" in valor or "\n" in valor or "\r" in valor:
            raise ErroPlanilha(f"linha {i + 2}, coluna {nome}: valor com TAB/quebra de linha")
        self.linhas[i][self.col(nome)] = valor

    def copia(self) -> "Planilha":
        return Planilha(list(self.cabecalho), [list(x) for x in self.linhas], self.fim_linha, self.bom,
                        self.quebra_final, self.origem)

    # ---------- gravação ----------
    def para_texto(self) -> str:
        brutas = ["\t".join(self.cabecalho)] + ["\t".join(x) for x in self.linhas]
        for n, b in enumerate(brutas, start=1):
            if "\n" in b or "\r" in b:
                raise ErroPlanilha(f"linha {n}: quebra de linha dentro de um campo")
        texto = self.fim_linha.join(brutas) + (self.fim_linha if self.quebra_final else "")
        return ("﻿" if self.bom else "") + texto

    def salvar(self, caminho: str | os.PathLike, backups: int = 5) -> Path:
        """Gravação atômica; a versão anterior (se houver e for diferente) vai para <arq>.backups/."""
        texto = self.para_texto()
        Planilha.de_texto(texto, "(verificação antes de gravar)")  # garante que é relido igual
        return gravar_atomico(caminho, texto.encode("utf-8"), backups=backups)


def sha(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()[:16]


def gravar_atomico(caminho: str | os.PathLike, dados: bytes, backups: int = 0) -> Path:
    p = Path(caminho)
    p.parent.mkdir(parents=True, exist_ok=True)
    if backups and p.exists():
        antigo = p.read_bytes()
        if antigo != dados:
            bdir = p.parent / (p.name + ".backups")
            bdir.mkdir(exist_ok=True)
            carimbo = time.strftime("%Y%m%d-%H%M%S")
            destino = bdir / f"{carimbo}-{p.name}"
            k = 1
            while destino.exists():
                destino = bdir / f"{carimbo}-{k}-{p.name}"
                k += 1
            shutil.copy2(p, destino)
            antigos = sorted(bdir.glob(f"*-{p.name}"))
            for velho in antigos[:-backups]:
                velho.unlink()
    fd, tmp = tempfile.mkstemp(prefix=f".{p.name}.", suffix=".tmp", dir=p.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(dados)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, p)
        dfd = os.open(p.parent, os.O_RDONLY)
        try:
            os.fsync(dfd)
        finally:
            os.close(dfd)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return p
