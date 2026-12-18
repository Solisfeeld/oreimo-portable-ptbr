#!/usr/bin/env python3
"""Limpeza: capturas `*_b.png` byte a byte iguais à gêmea `*_a.png` da mesma pasta e NÃO citadas (14/12/2026).

Mesmo critério do grupo G13dez (pedido de 11/12, §8): conteúdo não único (a gêmea `_a` idêntica fica), sem uso em código ou
documento vigente, sem pendência. Uma captura conta como citada se o NOME do arquivo aparece em qualquer arquivo de texto
(.md .tsv .txt .py .sh .json .csv) de traducao/, testes/, ferramentas/, docs/ ou da raiz; citada = preservada.
Pastas de lote em curso (prefixos passados em --excluir) não são tocadas.

Uso: limpeza_capturas_b_identicas_14dez.py RAIZ_DAS_CAPTURAS GRUPO [--excluir=pref1,pref2] [--executar]
Sem --executar só lista. Com --executar: apaga, grava a lista em ESPACO_06DEZ/EXECUCAO_11DEZ/<GRUPO>_capturas_b_identicas.tsv
(caminho, bytes, sha256, gêmea preservada) e acrescenta UMA linha-resumo no REGISTRO.tsv.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXEC = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_11DEZ"
TEXTO = {".md", ".tsv", ".txt", ".py", ".sh", ".json", ".csv"}
NOME = re.compile(r"[\w.\-]+_b\.png")


def citados():
    nomes = set()
    alvos = [ROOT / d for d in ("traducao", "testes", "ferramentas", "docs")] + [p for p in ROOT.glob("*.md")]
    for a in alvos:
        arqs = [a] if a.is_file() else (p for p in a.rglob("*") if p.suffix in TEXTO and p.is_file())
        for p in arqs:
            if p.parent == EXEC and p.name.endswith("_capturas_b_identicas.tsv"):
                continue   # listas de exclusões anteriores não são "uso"
            try:
                t = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            if "_b.png" in t:
                nomes.update(NOME.findall(t))
    return nomes


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    raiz, grupo = Path(sys.argv[1]), sys.argv[2]
    excl = next((a.split("=", 1)[1].split(",") for a in sys.argv[3:] if a.startswith("--excluir=")), [])
    executar = "--executar" in sys.argv
    cit = citados()
    rel = raiz.resolve()
    apagar, n_b, n_cit, n_dif, n_sem = [], 0, 0, 0, 0
    for b in sorted(rel.rglob("*_b.png")):
        r = b.relative_to(rel)
        if any(pt.startswith(e) for pt in r.parts[:-1] for e in excl if e):
            continue
        n_b += 1
        a = b.with_name(b.name[:-6] + "_a.png")
        if not a.is_file():
            n_sem += 1
            continue
        if b.name in cit:
            n_cit += 1
            continue
        if a.stat().st_size != b.stat().st_size or a.read_bytes() != b.read_bytes():
            n_dif += 1
            continue
        apagar.append((b, a))
    tot = sum(b.stat().st_size for b, _a in apagar)
    print(f"_b examinadas {n_b}; sem gêmea _a {n_sem}; citadas {n_cit}; diferentes da _a {n_dif}; "
          f"apagáveis {len(apagar)} ({tot / 2**20:.1f} MiB)")
    if not executar:
        return
    lista = EXEC / f"{grupo}_capturas_b_identicas.tsv"
    linhas = ["caminho_apagado\tbytes\tsha256\tgemeo_preservado_identico"]
    for b, a in apagar:
        linhas.append(f"{b.relative_to(ROOT)}\t{b.stat().st_size}\t{sha(b)}\t{a.relative_to(ROOT)}")
    lista.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    for b, a in apagar:
        assert a.is_file()
        b.unlink()
    with open(EXEC / "REGISTRO.tsv", "a", encoding="utf-8") as f:
        f.write(f"{grupo}\t{lista.relative_to(ROOT)} (lista)\t{tot}\tcaptura _b idêntica à _a\t(por arquivo na lista)\t"
                f"buffer _b byte a byte igual ao _a; nome não citado em texto do projeto; gêmea _a preservada\n")
    print(f"apagadas {len(apagar)}; lista {lista.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
