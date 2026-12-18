# Retomada 13/11: cópia do protegidos.py da auditoria final do Disco 1 (10/11) + a pasta auditoria_final_integridade inteira
# e a raiz isolada da candidata do Disco 1 (build/d1final/raiz_candidata: traducao, ferramentas, testes, ISO).
#!/usr/bin/env python3
# Auditoria final do Disco 1 (10/11): cópia do protegidos.py da Fase 14 + pasta FASE14 inteira, raiz isolada da Fase 14
# (cenas, sistema, ferramentas, ISO candidata), backups/ e testes/inspecao_f13–f14.
# Fase 14: cópia do protegidos.py da Fase 13 + pasta FASE13 inteira e cenas/sistema/construtor/ISO da raiz isolada da Fase 13.
# Fase 13 (original): cópia do protegidos.py; antes.sha256 = depois.sha256 de DECISOES_CONSOLIDADAS_10NOV (estado em 10/11).
"""Fase 12 (cópia adaptada do protegidos.py da Fase 11, inalterado): hashes dos arquivos protegidos/compartilhados, antes e depois do trabalho (somente leitura).

  python3 protegidos.py antes     -> grava antes.sha256
  python3 protegidos.py depois    -> grava depois.sha256 e compara com antes.sha256 (sai 1 se algo mudou)

Além da lista da Fase 10: as pastas de auditoria lidas como fonte nesta fase (Fase 10, recuperação, auditoria linguística,
decisões editoriais, importação preparada, integração V4), os TSV/MD/JSON da raiz de auditoria_pre_integracao, as planilhas
oficiais revisao_humana/ e a base da Fase 10 (cenas e construtor da raiz isolada, ISO conjunta). Esta pasta fica de fora.
Fase 12: acrescenta a pasta FASE11_ENSAIO_IMPORTACAO, as cenas/construtor/planilhas da raiz isolada da Fase 11 e a ISO de ensaio
(build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso).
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
    for d in ("FASE9_PATCH_RECORD_EXPERIMENTAL/patch", "PATCH_RESTAURACAO_7_09NOV", "FASE10_TESTE_CONJUNTO",
              "RECUPERACAO_INTEGRIDADE_09NOV", "AUDITORIA_LINGUISTICA_09NOV", "DECISOES_EDITORIAIS_09NOV",
              "importacao_preparada", "INTEGRACAO_V4", "REVISAO_FINAL_303_07NOV"):
        g += sorted(p for p in (AP / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts and "hashes" not in p.parts)
    g += sorted(AP.glob("*.tsv")) + sorted(AP.glob("*.md")) + sorted(AP.glob("*.json"))
    g += sorted(p for p in (ROOT / "traducao/disco2/revisao_humana").rglob("*") if p.is_file())
    g += sorted(p for p in (ROOT / "build/fase10/raiz/traducao/disco2/cenas").glob("*.txt"))
    g += [ROOT / "build/fase10/raiz/ferramentas/oreimo_script.py", ROOT / "build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso"]
    g += sorted(p for p in (AP / "FASE11_ENSAIO_IMPORTACAO").rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    R11 = ROOT / "build/fase11/raiz"
    for d in ("traducao", "ferramentas"):
        g += sorted(p for p in (R11 / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts
                    and (d == "traducao" or p.suffix in (".py", ".sh", ".ini", ".tsv", ".json")))
    g += [R11 / "build/iso_teste/F11_ensaio_importacao.iso"]
    g += sorted(p for p in (AP / "FASE12_VALIDACAO_ISO_COMPLETA").rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    g += sorted(p for p in (AP / "FASE13_REVISAO_EDITORIAL_AUTONOMA").rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    R13 = ROOT / "build/fase13/raiz"
    for d in ("traducao", "ferramentas"):
        g += sorted(p for p in (R13 / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts
                    and (d == "traducao" or p.suffix in (".py", ".sh", ".ini", ".tsv", ".json")))
    g += [R13 / "build/iso_teste/F13_candidata_editorial.iso"]
    g += sorted(p for p in (AP / "FASE14_RECURSOS_RESTANTES").rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    R14 = ROOT / "build/fase14/raiz"
    for d in ("traducao", "ferramentas"):
        g += sorted(p for p in (R14 / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts
                    and (d == "traducao" or p.suffix in (".py", ".sh", ".ini", ".tsv", ".json")))
    g += sorted((R14 / "build/imagens/disco2/pt_ui").glob("*.png"))
    g += [R14 / "build/iso_teste/F14_candidata_recursos.iso"]
    g += sorted(p for p in (ROOT / "backups").rglob("*") if p.is_file())
    g += sorted(p for p in (ROOT / "traducao/disco1").rglob("*") if p.is_file() and "auditoria_final_integridade" not in p.parts)
    g += sorted(p for p in (ROOT / "build/imagens/pt_ui").glob("*.png")) + sorted((ROOT / "build/imagens/tukkomi/pt").glob("*.png"))
    for d in ("inspecao_f13", "inspecao_f14"):
        g += sorted(p for p in (ROOT / "testes" / d).rglob("*") if p.is_file() and "execucoes" not in p.parts)
    g += sorted(p for p in (ROOT / "traducao/disco1/auditoria_final_integridade").rglob("*") if p.is_file() and "__pycache__" not in p.parts)
    RD1 = ROOT / "build/d1final/raiz_candidata"
    for d in ("traducao", "ferramentas", "testes"):
        g += sorted(p for p in (RD1 / d).rglob("*") if p.is_file() and "__pycache__" not in p.parts
                    and (d != "ferramentas" or p.suffix in (".py", ".sh", ".ini", ".tsv", ".json")))
    g += [RD1 / "build/iso_teste/D1_candidata_final.iso"]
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
