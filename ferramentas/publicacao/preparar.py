#!/usr/bin/env python3
"""Monta a pasta pública a partir da lista explícita de inclusão (nunca do projeto inteiro).

    python3 ferramentas/publicacao/preparar.py <pasta_publica>

Copia só o que está em lista_inclusao.txt + docs_publicos/, sem tocar nos originais. Nas cópias, tira o nome pessoal dos
comentários e mensagens (SUBSTITUICOES) e, no código funcional, troca oreimo_core pelos módulos próprios públicos.
Apaga da pasta o que a lista deixou de incluir; .git/ não é tocado.
"""
import py_compile
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AQUI = Path(__file__).resolve().parent
SUBSTITUICOES = [
    (re.compile(r"\bpedido do Mike\b"), "pedido do autor"),
    (re.compile(r"\bteclado do Mike\b"), "teclado padrão do projeto"),
    (re.compile(r"\btestes manuais do Mike\b"), "testes manuais"),
    (re.compile(r"\brelatado pelo Mike\b"), "relatado no teste"),
    (re.compile(r"\bautorização explícita do Mike\b"), "autorização explícita do autor"),
    (re.compile(r"\bdo Mike\b"), "do autor"),
    (re.compile(r"\bpelo Mike\b"), "pelo autor"),
    (re.compile(r"\bo Mike\b"), "o autor"),
    (re.compile(r"\bMike\b"), "autor"),
    (re.compile(r" \(CLAUDE\.md regra 4\)"), ""),
]


BINARIOS = {"site/assets/compartilhar.png", "site/assets/capa-oficial.jpg"} | {f"site/assets/capturas/{n}.jpg" for n in ("titulo", "conversa-a-dois", "dialogo", "opcoes", "extras", "album")}   # arte original e capturas conferidas à mão
IMPORTACOES = [("from oreimo_core import gpda  # noqa: E402", "import gpda  # noqa: E402")]


def lista():
    """{caminho público: caminho no projeto}"""
    itens = {}
    for ln in (AQUI / "lista_inclusao.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln and not ln.startswith("#"):
            orig, _, dest = ln.partition(" -> ")
            itens[dest.strip() or orig.strip()] = ROOT / orig.strip()
    return itens


def publicos():
    previstos = lista()
    docs = AQUI / "docs_publicos"
    for p in docs.rglob("*"):
        if p.is_file() and "__pycache__" not in p.parts:
            previstos[p.relative_to(docs).as_posix()] = p
    return previstos


def limpar(texto):
    for rx, novo in SUBSTITUICOES:
        texto = rx.sub(novo, texto)
    return texto


def main():
    destino = Path(sys.argv[1]).resolve()
    if ROOT == destino or ROOT in destino.parents:
        sys.exit("a pasta pública tem de ficar fora da árvore do projeto")
    previstos = publicos()
    # versão anterior desta pasta: o que saiu da lista é removido (só arquivos gerados por este script; .git/ não é tocado)
    if destino.exists():
        for p in sorted(destino.rglob("*"), reverse=True):
            rel = p.relative_to(destino).as_posix()
            if rel == ".git" or rel.startswith(".git/"):
                continue
            if p.is_file() and rel not in previstos:
                p.unlink()
            elif p.is_dir() and not any(p.iterdir()):
                p.rmdir()
    for rel, origem in sorted(previstos.items()):
        alvo = destino / rel
        alvo.parent.mkdir(parents=True, exist_ok=True)
        if rel in BINARIOS:
            shutil.copyfile(origem, alvo)
            continue
        texto = limpar(origem.read_text(encoding="utf-8"))
        if not rel.startswith("referencia/"):
            for de, para in IMPORTACOES:
                texto = texto.replace(de, para)
        alvo.write_text(texto, encoding="utf-8")
        shutil.copymode(origem, alvo)
        if rel.endswith(".py"):
            with tempfile.TemporaryDirectory() as td:
                py_compile.compile(str(alvo), cfile=str(Path(td) / "x.pyc"), doraise=True)
    print(f"{len(previstos)} arquivos em {destino}")


if __name__ == "__main__":
    main()
