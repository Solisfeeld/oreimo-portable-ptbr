#!/usr/bin/env python3
"""Fase 10: hashes dos arquivos protegidos/compartilhados, antes e depois do trabalho (somente leitura).

  python3 protegidos.py antes     -> grava antes.sha256
  python3 protegidos.py depois    -> grava depois.sha256 e compara com antes.sha256 (sai 1 se algo mudou)

Ficam de fora, de propósito: traducao/disco2/auditoria_pre_integracao/ (inclui AUDITORIA_LINGUISTICA_09NOV, da outra sessão,
e esta própria pasta) e build/ (exceto as entradas do pipeline, as ISOs de referência e o SAVEDATA do projeto).
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AQUI = Path(__file__).resolve().parent


def arquivos():
    g = []
    g += sorted(ROOT.glob("Ore no Imouto*/*.iso"))
    g += sorted((ROOT / "entrega").glob("*.iso"))
    g += [ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"]
    g += sorted(ROOT.glob("*.csv")) + sorted(ROOT.glob("*.zip")) + [ROOT / "extrair_oreimo_gpda.py"]
    g += sorted(p for p in (ROOT / "oreimo-es-main").rglob("*") if p.is_file())
    for d in ("traducao/disco1/cenas", "traducao/disco2/cenas", "traducao/disco2/humana",
              "traducao/disco1/sistema", "traducao/disco2/sistema"):
        g += sorted(p for p in (ROOT / d).rglob("*") if p.is_file())
    g += sorted(ROOT.glob("traducao/*.tsv")) + sorted(ROOT.glob("traducao/disco*/*.tsv")) + sorted(ROOT.glob("traducao/disco*/*.csv"))
    g += sorted(p for p in (ROOT / "ferramentas").rglob("*")
                if p.is_file() and p.suffix in (".py", ".sh", ".ini", ".tsv", ".json") and "__pycache__" not in p.parts)
    g += sorted((ROOT / "testes").glob("*.py"))
    for d in ("disco1_jp", "disco1_en", "disco2_jp", "disco2_en"):
        g += sorted((ROOT / "build/extraido" / d).glob("*"))
    g += sorted(p for p in (ROOT / "build/ppsspp/config/ppsspp/PSP/SAVEDATA").rglob("*") if p.is_file())
    AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
    for d in ("FASE9_PATCH_RECORD_EXPERIMENTAL/patch", "PATCH_RESTAURACAO_7_09NOV"):
        g += sorted(p for p in (AP / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    vistos, out = set(), []
    for p in g:
        if p.is_file() and p not in vistos:
            vistos.add(p)
            out.append(p)
    return out


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 22), b""):
            h.update(bloco)
    return h.hexdigest()


def main():
    modo = sys.argv[1]
    linhas = [f"{sha(p)}  {p.relative_to(ROOT)}" for p in arquivos()]
    (AQUI / f"{modo}.sha256").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"{modo}: {len(linhas)} arquivos")
    if modo == "depois":
        a = dict(reversed(l.split("  ", 1)) for l in (AQUI / "antes.sha256").read_text(encoding="utf-8").splitlines())
        d = dict(reversed(l.split("  ", 1)) for l in linhas)
        mud = sorted(k for k in a.keys() & d.keys() if a[k] != d[k])
        sumiu, novo = sorted(a.keys() - d.keys()), sorted(d.keys() - a.keys())
        rel = [f"arquivos conferidos: {len(a)}", f"alterados: {len(mud)}", *mud, f"removidos: {len(sumiu)}", *sumiu,
               f"novos: {len(novo)}", *novo, "RESULTADO: " + ("INTACTOS" if not (mud or sumiu or novo) else "DIVERGÊNCIA")]
        (AQUI / "conferencia.txt").write_text("\n".join(rel) + "\n", encoding="utf-8")
        print("\n".join(rel))
        sys.exit(0 if not (mud or sumiu or novo) else 1)


if __name__ == "__main__":
    main()
