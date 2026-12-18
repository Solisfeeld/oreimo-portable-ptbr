#!/usr/bin/env python3
"""Execução das camadas 1 e 2 do plano de espaço — AUTORIZADA pelo Mike em 07/12 (PROMPT_MIKE_07DEZ_OTIMIZACAO_E5_E13.txt).

    python3 espaco_executar_camadas12_07dez.py --simular     # só confere e mostra o que faria (padrão)
    python3 espaco_executar_camadas12_07dez.py --executar    # executa, item a item, registrando

Regras: nada de hardlinks; o caminho que alguma ferramenta usa continua válido (link simbólico de PASTA para a cópia preservada,
como as raízes d1final/d1retomada já faziam com as ISOs originais); antes de cada remoção, a cópia preservada é conferida byte a byte
(sha256 de cada arquivo); cada ação vai para ESPACO_06DEZ/EXECUCAO_07DEZ/REGISTRO.tsv com caminho, tamanho, hash e cópia preservada;
os manifestos (sha256 por arquivo) das pastas substituídas ficam em EXECUCAO_07DEZ/manifestos/.
Protegidos (nunca tocados): ISOs originais, entrega, 22NOV_ap, F14, D1_candidata_retomada, V4_INTEG_TESTE, traducao/, ferramentas/,
backups/, oreimo-es-main/, build/checkpoints/, manifestos, A3.
"""
import argparse
import datetime
import hashlib
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EXE = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_07DEZ"
REG = EXE / "REGISTRO.tsv"
RAIZES_D2 = ["build/fase10/raiz", "build/fase11/raiz", "build/fase13/raiz", "build/fase14/raiz"]
RAIZES_D1 = ["build/d1final/raiz_candidata", "build/d1final/raiz_oficial", "build/d1retomada/raiz"]
ORIG_JP2 = ROOT / "Ore no Imouto (Japan) Disc 2"
PROTEGIDOS = ["Ore no Imouto (", "entrega/", "traducao/", "ferramentas/", "backups/", "oreimo-es-main/", "build/checkpoints/",
              "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap", "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso",
              "build/d1retomada/raiz/build/iso_teste/D1_candidata_retomada.iso", "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"]


def sha(p, b=1 << 22):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while (x := f.read(b)):
            h.update(x)
    return h.hexdigest()


def arvore(d):
    """{relpath: Path} dos arquivos regulares (sem __pycache__), seguindo a pasta raiz mas não links internos."""
    out = {}
    for dp, dn, fn in os.walk(d):
        dn[:] = [x for x in dn if x != "__pycache__"]
        for f in fn:
            p = Path(dp) / f
            out[str(p.relative_to(d))] = p
    return out


def tamanho(d):
    t = n = 0
    for dp, dn, fn in os.walk(d):
        for f in fn:
            p = Path(dp) / f
            if not p.is_symlink():
                st = p.lstat()
                t += st.st_blocks * 512
                n += 1
    return t, n


def protegido(rel):
    return any(rel.startswith(p) for p in PROTEGIDOS)


def registrar(camada, acao, caminho, tam, n, hashinfo, preservado, verif):
    novo = not REG.exists()
    with open(REG, "a", encoding="utf-8") as f:
        if novo:
            f.write("data\tcamada\tacao\tcaminho\talocado_bytes\tarquivos\thash\tcopia_preservada\tverificacao\n")
        f.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{camada}\t{acao}\t{caminho}\t{tam}\t{n}\t{hashinfo}"
                f"\t{preservado}\t{verif}\n")


def conferir_pasta_identica(copia, preservada):
    """Todos os arquivos de `copia` (sem __pycache__) existem em `preservada` com o mesmo conteúdo, e vice-versa; links internos iguais."""
    a, b = arvore(copia), arvore(preservada)
    if set(a) != set(b):
        return False, f"conjuntos diferentes ({len(set(a) ^ set(b))})", None
    linhas = []
    for r in sorted(a):
        pa, pb = a[r], b[r]
        if pa.is_symlink() or pb.is_symlink():
            if not (pa.is_symlink() and pb.is_symlink() and os.readlink(pa) == os.readlink(pb)):
                return False, f"link diferente: {r}", None
            linhas.append(f"link:{os.readlink(pa)}  {r}")
            continue
        ha, hb = sha(pa), sha(pb)
        if ha != hb:
            return False, f"conteúdo diferente: {r}", None
        linhas.append(f"{ha}  {r}")
    return True, f"{len(a)} arquivos idênticos (sha256)", "\n".join(linhas) + "\n"


def substituir_por_link(camada, copia_rel, preservada, executar):
    copia = ROOT / copia_rel
    if copia.is_symlink():
        print("  já é link:", copia_rel)
        return 0
    if protegido(copia_rel):
        sys.exit(f"recusado (protegido): {copia_rel}")
    ok, msg, manifesto = conferir_pasta_identica(copia, preservada)
    tam, n = tamanho(copia)
    print(f"  {'OK' if ok else 'FALHA'} {copia_rel} -> {preservada.relative_to(ROOT)}: {msg}; {tam / 2**30:.2f} GiB")
    if not ok or not executar:
        return tam if ok else 0
    mf = EXE / "manifestos" / (copia_rel.replace("/", "__") + ".sha256")
    mf.parent.mkdir(parents=True, exist_ok=True)
    mf.write_text(manifesto, encoding="utf-8")
    hman = hashlib.sha256(manifesto.encode()).hexdigest()
    shutil.rmtree(copia)
    os.symlink(str(preservada), str(copia))
    # verificação depois: o caminho antigo resolve para a cópia preservada e o conteúdo bate com o manifesto
    ok2, msg2, man2 = conferir_pasta_identica(copia, preservada)
    assert ok2 and hashlib.sha256(man2.encode()).hexdigest() == hman, copia_rel
    registrar(camada, "pasta substituída por link simbólico", copia_rel, tam, n, f"manifesto sha256 {hman[:16]} ({mf.name})",
              str(preservada.relative_to(ROOT)), "conteúdo idêntico antes; link resolve e manifesto confere depois")
    return tam


def remover_arquivo_duplicado(camada, rel, preservada_rel, executar):
    p, q = ROOT / rel, ROOT / preservada_rel
    if protegido(rel):
        sys.exit(f"recusado (protegido): {rel}")
    if not p.exists():
        print("  já removido:", rel)
        return 0
    hp, hq = sha(p), sha(q)
    tam = p.lstat().st_blocks * 512
    print(f"  {'OK' if hp == hq else 'FALHA'} {rel} = {preservada_rel}: {hp[:16]}; {tam / 2**30:.2f} GiB")
    if hp != hq or not executar:
        return tam if hp == hq else 0
    p.unlink()
    registrar(camada, "arquivo duplicado removido", rel, tam, 1, f"sha256 {hp}", preservada_rel, "sha256 igual ao preservado")
    return tam


def remover_pasta(camada, rel, motivo, executar):
    p = ROOT / rel
    if protegido(rel):
        sys.exit(f"recusado (protegido): {rel}")
    if not p.exists():
        print("  já removida:", rel)
        return 0
    tam, n = tamanho(p)
    hs = {str(x.relative_to(p)): sha(x) for x in p.rglob("*") if x.is_file() and not x.is_symlink()}
    hinfo = "; ".join(f"{k} {v}" for k, v in sorted(hs.items())) if len(hs) <= 8 else f"{len(hs)} arquivos"
    print(f"  {rel}: {n} arquivos, {tam / 2**30:.3f} GiB — {motivo}")
    if not executar:
        return tam
    shutil.rmtree(p)
    registrar(camada, "pasta removida", rel, tam, n, hinfo, motivo, "conferida antes (ver UNICIDADE_SAIDAS.tsv / análise)")
    return tam


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--simular", action="store_true")
    g.add_argument("--executar", action="store_true")
    ap.add_argument("--camada", choices=["1", "2", "todas"], default="todas")
    ap.add_argument("--saidas", nargs="*", default=[], help="pastas build/saida_* aprovadas pela conferência de unicidade")
    a = ap.parse_args()
    ex = a.executar
    EXE.mkdir(parents=True, exist_ok=True)
    total = 0
    if a.camada in ("1", "todas"):
        print("CAMADA 1")
        for s in a.saidas:
            total += remover_pasta("1", f"build/{s}", "saída de build sem conteúdo único (UNICIDADE_SAIDAS.tsv)", ex)
        # __pycache__ fora dos protegidos (oreimo-es-main, traducao, ferramentas, backups ficam)
        for dp, dn, fn in os.walk(ROOT / "build"):
            if "__pycache__" in dn:
                d = Path(dp) / "__pycache__"
                rel = str(d.relative_to(ROOT))
                if not protegido(rel) and not d.is_symlink():
                    total += remover_pasta("1", rel, "cache de bytecode do Python (regenerado automaticamente)", ex)
                dn.remove("__pycache__")
            dn[:] = [x for x in dn if not (Path(dp) / x).is_symlink()]
    if a.camada in ("2", "todas"):
        print("CAMADA 2")
        total += remover_arquivo_duplicado("2", "build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso",
                                           "entrega/Oreimo_Disco1_PTBR.iso", ex)
        total += remover_arquivo_duplicado("2", "build/ppsspp/config/ppsspp/PSP/AUDIO/NPJH50568_2026-10-26_00-59-41.wav",
                                           "testes/gravacao/v52_BKIR_0103T_auto/NPJH50568_2026-10-26_00-59-41.wav", ex)
        for r in RAIZES_D2 + RAIZES_D1:
            total += substituir_por_link("2", f"{r}/build/venv", ROOT / "build/venv", ex)
            for sub in sorted((ROOT / r / "build/extraido").iterdir()) if not (ROOT / r / "build/extraido").is_symlink() else []:
                total += substituir_por_link("2", f"{r}/build/extraido/{sub.name}", ROOT / "build/extraido" / sub.name, ex)
        # cópias da ISO JP D2: a pasta da raiz só tem a ISO; o original tem também Replayers.url (112 bytes), por isso a conferência
        # é do arquivo .iso, e o link é de pasta (mesmo padrão das raízes do D1)
        for r in RAIZES_D2:
            rel = f"{r}/Ore no Imouto (Japan) Disc 2"
            d = ROOT / rel
            if d.is_symlink():
                print("  já é link:", rel)
                continue
            conteudo = sorted(x.name for x in d.iterdir())
            iso = d / "Ore no Imouto (Japan) Disc 2.iso"
            orig = ORIG_JP2 / "Ore no Imouto (Japan) Disc 2.iso"
            hi, ho = sha(iso), sha(orig)
            tam = iso.lstat().st_blocks * 512
            ok = conteudo == ["Ore no Imouto (Japan) Disc 2.iso"] and hi == ho
            print(f"  {'OK' if ok else 'FALHA'} {rel}: {conteudo}; sha256 {hi[:16]} {'=' if hi == ho else '≠'} original; {tam / 2**30:.2f} GiB")
            if not ok:
                continue
            total += tam
            if ex:
                shutil.rmtree(d)
                os.symlink(str(ORIG_JP2), str(d))
                assert sha(d / "Ore no Imouto (Japan) Disc 2.iso") == ho
                registrar("2", "pasta substituída por link simbólico", rel, tam, 1, f"sha256 {hi}",
                          "Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso (original, regra 1, só leitura)",
                          "sha256 igual ao original; link resolve e o sha256 confere depois")
    print(f"{'LIBERADO' if ex else 'LIBERARIA'}: {total / 2**30:.2f} GiB")


if __name__ == "__main__":
    main()
