#!/usr/bin/env python3
"""Auditoria da pasta pública: nada do jogo, de terceiros ou pessoal pode sair por engano.

    python3 ferramentas/publicacao/auditar.py <pasta_publica>

Bloqueia (código 1): extensão fora da lista; binário; assinatura de arquivo de jogo; arquivo grande; arquivo fora de
lista_inclusao.txt/docs_publicos; credencial, e-mail ou caminho pessoal; trecho igual a fala, interface ou balão do jogo
(JP, EN, ES, HB ou PT): 24+ letras seguidas (cerca de 5 palavras) ou 6+ caracteres japoneses; código de terceiros.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402
import preparar  # noqa: E402

EXT_OK = {".py", ".sh", ".md", ".ini", ".txt", ""}
NOMES_OK = {".gitignore", "CHANGELOG.md", "README.md", "LICENSE", "LICENSE-DOCS", ".nojekyll"}
EXT_SITE = {".html", ".css", ".js", ".svg", ".xml", ".txt", ".yml", ".titulo"}       # só em site/, docs/imagens/ e .github/
LOCAIS_SITE = ("site/", "docs/imagens/", ".github/")
PROIBIDO_NOME = re.compile(r"\.(iso|cso|pbp|bin|dat|prx|pgf|awb|hca|pmf|at3|gim|png|jpe?g|gz|zip|7z|rar|xdelta|ppf|csv|tsv|ttf|otf|elf|sfo|sav)$", re.I)
ASSINATURAS = (b"GPDA", b"MIG.", b"HCA\0", b"\x7fELF", b"~PSP", b"\0PBP", b"\x89PNG", b"\x1f\x8b", b"PK\x03\x04", b"PSMF", b"AFS2", b"CD001")
SEGREDOS = re.compile(r"gh[opsu]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|BEGIN [A-Z ]*PRIVATE KEY|AKIA[0-9A-Z]{16}|(?:password|passwd|api[_-]?key|secret[_-]?key)\s*[=:]\s*\S+", re.I)
PESSOAL = re.compile(r"/home/\w+|lucas\.luk|mikesolisfeeld|misticoon|[\w.+-]+@(?:gmail|hotmail|outlook|yahoo)\.\w+|\bMike\b", re.I)
JANELA = 24
JANELA_JP = 6
JP = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]+")
NAO_E_TEXTO = re.compile(r"[\s\W_]+")
# título do jogo e uma coincidência num comentário técnico (posição na tela): conferidos à mão
PERMITIDO = re.compile(r"Ore no Imouto ga Konna ni Kawaii Wake ga Nai( Portable ga Tsuzuku Wake ga Nai)?|俺の妹がこんなに可愛いわけがない|ポータブルが続くわけがない|canto superior esquerdo")


def corpus():
    """Toda string do jogo e de referência, normalizada; devolve o conjunto de janelas de JANELA caracteres."""
    textos = []
    for f in sorted((ROOT / "traducao" / "disco1" / "cenas").glob("*.txt")):
        _c, ents = tradfile.parse(f)
        for e in ents:
            textos.append(e.pt or "")
            textos.append(e.jp or "")
            for campo in ("en", "hb", "es"):
                v = getattr(e, campo, None)
                textos += list(v) if isinstance(v, (list, tuple)) else [v or ""]
    for tsv in ("envpsp.tsv", "tukkomi.tsv", "album.tsv", "videos.tsv"):
        p = ROOT / "traducao" / "disco1" / "sistema" / tsv
        for ln in p.read_text(encoding="utf-8").splitlines()[1:]:
            textos += ln.split("\t")
    janelas = {}
    for t in textos:
        for j in trechos(NAO_E_TEXTO.sub("", t).lower()):
            janelas[j] = t
    return janelas


def trechos(n):
    """Janelas de 6 caracteres nos trechos japoneses e de 24 no resto."""
    for run in JP.findall(n):
        for i in range(len(run) - JANELA_JP + 1):
            yield run[i:i + JANELA_JP]
    resto = JP.sub("", n)
    for i in range(len(resto) - JANELA + 1):
        yield resto[i:i + JANELA]


def main():
    pasta = Path(sys.argv[1]).resolve()
    previstos = set(preparar.publicos())
    janelas = corpus()
    print(f"corpus: {len(janelas):,} trechos do jogo e das referências")
    erros, avisos, total, n = [], [], 0, 0
    for p in sorted(pasta.rglob("*")):
        rel = p.relative_to(pasta).as_posix()
        if not p.is_file() or rel.startswith(".git/"):
            continue
        n += 1
        b = p.read_bytes()
        total += len(b)
        if rel not in previstos:
            erros.append(f"{rel}: fora da lista de inclusão")
        if rel in preparar.BINARIOS:                      # arte original: só tipo e tamanho são conferidos; o conteúdo foi revisto à mão
            if len(b) > 300_000 or b[:4] not in (b"\x89PNG", b"\xff\xd8\xff\xe0"):
                erros.append(f"{rel}: imagem inesperada")
            continue
        if PROIBIDO_NOME.search(rel) and not rel.endswith("lista_inclusao.txt"):
            erros.append(f"{rel}: extensão proibida")
        if p.suffix not in EXT_OK and p.name not in NOMES_OK and not (p.suffix in EXT_SITE and rel.startswith(LOCAIS_SITE)):
            erros.append(f"{rel}: extensão fora da lista")
        if b[:4] in ASSINATURAS or b[:2] == b"\x1f\x8b" or b"\0" in b:
            erros.append(f"{rel}: binário ou assinatura de arquivo do jogo")
            continue
        if len(b) > 200_000:
            erros.append(f"{rel}: {len(b):,} bytes, grande demais para este repositório")
        if ("oreimo_core/" in rel or "vendor_gim" in rel or "fontes/" in rel) and not rel.endswith(".md"):
            erros.append(f"{rel}: componente de terceiros")
        t = b.decode("utf-8")
        for m in SEGREDOS.finditer(t):
            erros.append(f"{rel}: possível credencial: {m.group(0)[:24]}…")
        for m in PESSOAL.finditer(t):
            erros.append(f"{rel}: dado pessoal: {m.group(0)}")
        vistos = set()
        for num, ln in enumerate(t.splitlines(), 1):
            norm = NAO_E_TEXTO.sub("", PERMITIDO.sub(" ", ln)).lower()
            for j in trechos(norm):
                if j in janelas and janelas[j] not in vistos:
                    vistos.add(janelas[j])
                    avisos.append(f"{rel}:{num}: «{ln.strip()[:90]}» ≈ «{janelas[j][:70]}»")
                    break
        cjk = len(re.findall(r"[぀-ヿ一-鿿]", t))
        if cjk > 80:
            erros.append(f"{rel}: {cjk} caracteres japoneses")
    if (pasta / ".git").exists():
        r = subprocess.run(["git", "-C", str(pasta), "ls-files"], capture_output=True, text=True)
        rastreados = set(r.stdout.split())
        fora = rastreados - previstos
        if fora:
            erros.append(f"git rastreia arquivo fora da lista: {sorted(fora)[:5]}")
    print(f"{n} arquivos, {total:,} bytes")
    print(f"coincidências com texto do jogo/referências: {len(avisos)}")
    for a in avisos:
        print("  ", a)
    print(f"bloqueios: {len(erros)}")
    for e in erros:
        print("  ", e)
    return 1 if erros or avisos else 0


if __name__ == "__main__":
    sys.exit(main())
