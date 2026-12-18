#!/usr/bin/env python3
"""Fase 10: registra o conjunto EXATO de entradas do build da ISO conjunta (somente leitura).

Para cada arquivo da raiz isolada build/fase10/raiz (exceto build/iso_teste, build/saida, gerados pelo build, e build/venv,
ambiente Python de imagens, só contado), grava SHA-256 e o estado em relação ao arquivo correspondente do projeto oficial:
IGUAL_AO_OFICIAL, DIFERENTE (esperado só nas 6 cenas e em ferramentas/oreimo_script.py) ou SEM_CORRESPONDENTE.
Saída: evidencias/entradas_build.tsv e o resumo em evidencias/entradas_build_resumo.txt.
"""
import hashlib
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
SB = ROOT / "build/fase10/raiz"
F10 = Path(__file__).resolve().parents[1]
FORA = ("build/iso_teste/", "build/saida/", "build/venv/")
ISO_JP_SB = "Ore no Imouto (Japan) Disc 2"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def oficial(rel):
    if rel.startswith(ISO_JP_SB + "/"):          # a ISO JP foi copiada da raiz do projeto, mesmo nome
        return ROOT / rel
    return ROOT / rel


def main():
    linhas, cont, dif, venv = [], {}, [], 0
    for p in sorted(SB.rglob("*")):
        if not p.is_file() or "__pycache__" in p.parts:
            continue
        rel = p.relative_to(SB).as_posix()
        if rel.startswith("build/venv/"):
            venv += 1
            continue
        if rel.startswith(FORA):
            continue
        s = sha(p)
        o = oficial(rel)
        est = "SEM_CORRESPONDENTE" if not o.exists() else ("IGUAL_AO_OFICIAL" if sha(o) == s else "DIFERENTE")
        cont[est] = cont.get(est, 0) + 1
        if est != "IGUAL_AO_OFICIAL":
            dif.append((rel, est))
        linhas.append(f"{rel}\t{p.stat().st_size}\t{s}\t{est}")
    (F10 / "evidencias" / "entradas_build.tsv").write_text("caminho_na_raiz_isolada\tbytes\tsha256\testado\n" + "\n".join(linhas) + "\n",
                                                           encoding="utf-8")
    res = [f"raiz isolada: {SB}", f"arquivos registrados: {len(linhas)}; por estado: {cont}",
           f"build/venv: {venv} arquivos (ambiente Python, não registrado arquivo a arquivo)",
           "diferentes do oficial / sem correspondente:"] + [f"  {r}\t{e}" for r, e in dif]
    (F10 / "evidencias" / "entradas_build_resumo.txt").write_text("\n".join(res) + "\n", encoding="utf-8")
    print("\n".join(res))


if __name__ == "__main__":
    main()
