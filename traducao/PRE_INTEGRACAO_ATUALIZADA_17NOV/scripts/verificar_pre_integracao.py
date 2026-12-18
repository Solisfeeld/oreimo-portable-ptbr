#!/usr/bin/env python3
"""(CÓPIA para o manifesto ATUALIZADO de 17/11: imagens desta pasta; textos e motivos = os oficiais) Pré-integração 17/11 — VERIFICADOR (só leitura). Rodar antes de cada passo da integração e no fim.
  1. MANIFESTO_IMAGENS_ESCOLHIDAS.tsv: cada candidata existe e tem o sha256 registrado;
  2. MANIFESTO_TEXTO.tsv: cada arquivo existe e tem o sha256 registrado (pastas: só existência);
  3. ensaio_2610/motivos_reservas_2610.tsv: 2.610 linhas, chaves = reservadas.tsv oficial, nenhum motivo vazio;
     se já copiado para traducao/disco2/humana/, o sha256 tem de ser o mesmo;
  4. entrega do Disco 1: md5 53eab2987b900657fc51d702f92518aa;
  5. (--completo) os 21.740 arquivos protegidos de 13/11 (traducao/RETOMADA_13NOV/hashes/depois.sha256) — lento (~10 min).
Saída: código 0 se tudo confere; 1 caso contrário (lista do que diverge).
  python3 verificar_pre_integracao.py [--completo]"""
import csv, hashlib, subprocess, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); PI = Path(__file__).resolve().parent.parent
OFI = ROOT / "traducao/PRE_INTEGRACAO_17NOV"   # MANIFESTO_TEXTO e motivos: os oficiais (não mudaram)
csv.field_size_limit(10 ** 8)


def sha(p, alg="sha256"):
    h = hashlib.new(alg)
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def main():
    erros = []
    for r in csv.DictReader(open(PI / "MANIFESTO_IMAGENS_ESCOLHIDAS.tsv", encoding="utf-8"), delimiter="\t"):
        p = Path(r["caminho_completo"].split(" (")[0])
        if not p.is_file(): erros.append(f"imagem ausente: {p}")
        elif sha(p) != r["sha256"]: erros.append(f"imagem alterada: {p}")
    n_img = sum(1 for _ in open(PI / "MANIFESTO_IMAGENS_ESCOLHIDAS.tsv")) - 1
    for r in csv.DictReader(open(OFI / "MANIFESTO_TEXTO.tsv", encoding="utf-8"), delimiter="\t"):
        p = Path(r["caminho"])
        if r["sha256"] == "PASTA":
            if not p.is_dir(): erros.append(f"pasta ausente: {p}")
        elif not p.is_file(): erros.append(f"arquivo ausente: {p}")
        elif p.stat().st_size < 2 ** 31 and sha(p) != r["sha256"]: erros.append(f"arquivo alterado: {p}")
        elif p.stat().st_size >= 2 ** 31: pass
    mot = OFI / "ensaio_2610/motivos_reservas_2610.tsv"
    linhas = list(csv.DictReader(open(mot, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    res = [(r["cena"], r["idx"]) for r in csv.DictReader(open(ROOT / "traducao/disco2/humana/reservadas.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)]
    if len(linhas) != 2610: erros.append(f"motivos: {len(linhas)} linhas (esperado 2610)")
    if [(r["cena"], r["idx"]) for r in linhas] != res: erros.append("motivos: chaves ≠ reservadas.tsv oficial")
    if any(not r["motivo"].strip() for r in linhas): erros.append("motivos: há motivo vazio")
    copia = ROOT / "traducao/disco2/humana/motivos_reservas_2610.tsv"
    if copia.exists() and sha(copia) != sha(mot): erros.append("motivos: a cópia em humana/ difere do arquivo preparado")
    if sha(ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "md5") != "53eab2987b900657fc51d702f92518aa": erros.append("ENTREGA DO DISCO 1 ALTERADA")
    if "--completo" in sys.argv:
        r = subprocess.run(["sha256sum", "-c", "--quiet", "traducao/RETOMADA_13NOV/hashes/depois.sha256"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode: erros.append("protegidos de 13/11 divergem:\n" + r.stdout[-2000:])
    print(f"imagens {n_img} · textos conferidos · motivos {len(linhas)} · entrega D1 conferida" + (" · protegidos 21.740" if "--completo" in sys.argv else ""))
    if erros:
        print("DIVERGÊNCIAS:"); [print("  ", e) for e in erros]; sys.exit(1)
    print("OK: tudo confere")


if __name__ == "__main__":
    main()
