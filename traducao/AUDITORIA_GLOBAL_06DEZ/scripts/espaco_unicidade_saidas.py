#!/usr/bin/env python3
"""Camada 1 (07/12): as pastas build/saida_* têm conteúdo que não existe em nenhum outro lugar? SÓ LEITURA.

Para cada RES.DAT/first.dat das 15 pastas candidatas, lista as folhas GPDA (como ferramentas/comparar_isos.py; folhas .gz comparadas
pelo conteúdo descompactado, porque o gzip muda bytes sem mudar o conteúdo) e procura cada folha no conjunto de folhas das fontes que
FICAM: os RES.DAT/first.dat de todas as ISOs do projeto e de todos os RES.DAT/first.dat em disco fora das 15 pastas.
envpsp.dat: comparado inteiro com os envpsp.dat das ISOs e dos outros builds.
Saída: ESPACO_06DEZ/EXECUCAO_07DEZ/UNICIDADE_SAIDAS.tsv (+ _FOLHAS_UNICAS.tsv com as folhas sem cópia).
"""
import gzip
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
from oreimo_core import gpda  # noqa: E402

SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/EXECUCAO_07DEZ"
CAND = ["saida21", "saida20", "saida_exp", "saida_img", "saida_semnum", "saida_sem_en", "saida_G_x60_520", "saida_F_078_520",
        "saida_E_largura520", "saida_D_escala075", "saida_inspecao", "saida_inspecao_d2", "saida_inspecao_f7", "saida_d2",
        "saida_base_jp"]


def folhas(blob, path="", d=0, out=None):
    out = {} if out is None else out
    try:
        es = gpda.parse_gpda(blob) if d < 6 and blob[:4] == b"GPDA" else []
    except Exception:
        es = []
    if not es:
        dado = blob
        if path.endswith(".gz") or blob[:2] == b"\x1f\x8b":
            try:
                dado = gzip.decompress(blob)
            except Exception:
                pass
        out[path] = hashlib.sha256(dado).hexdigest()
        return out
    for e in es:
        folhas(blob[e.data_offset:e.data_offset + e.data_size], f"{path}/{e.name.strip()}", d + 1, out)
    return out


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    cand_dirs = [ROOT / "build" / c for c in CAND]
    conhecidos, env_conhecidos = set(), {}
    isos = [l.split("\t")[0] for l in (ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ/ISOS.tsv").read_text(
        encoding="utf-8").splitlines()[1:]]
    for iso in isos:
        for p in ("/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat"):
            conhecidos |= set(folhas(isofs.read_file(str(ROOT / iso), p)).values())
        env_conhecidos[hashlib.sha256(isofs.read_file(str(ROOT / iso), "/PSP_GAME/USRDIR/envpsp.dat")).hexdigest()] = iso
        print("iso", iso, len(conhecidos), flush=True)
    for nome in ("RES.DAT", "first.dat", "envpsp.dat"):
        for f in ROOT.joinpath("build").rglob(nome):
            if any(c == f.parent for c in cand_dirs) or f.is_symlink() or "/venv/" in str(f):
                continue
            b = f.read_bytes()
            if nome == "envpsp.dat":
                env_conhecidos.setdefault(hashlib.sha256(b).hexdigest(), str(f.relative_to(ROOT)))
            else:
                conhecidos |= set(folhas(b).values())
            print("disco", f.relative_to(ROOT), len(conhecidos), flush=True)
    with open(SAI / "UNICIDADE_SAIDAS.tsv", "w", encoding="utf-8") as fo, \
            open(SAI / "UNICIDADE_SAIDAS_FOLHAS_UNICAS.tsv", "w", encoding="utf-8") as fu:
        fo.write("pasta\tarquivo\tfolhas\tfolhas_sem_copia\tenvpsp_igual_a\n")
        fu.write("pasta\tarquivo\tfolha\tsha256_conteudo\n")
        for c in cand_dirs:
            for nome in ("RES.DAT", "first.dat"):
                fl = folhas((c / nome).read_bytes())
                unic = [(k, h) for k, h in fl.items() if h not in conhecidos]
                fo.write(f"{c.name}\t{nome}\t{len(fl)}\t{len(unic)}\t\n")
                for k, h in unic:
                    fu.write(f"{c.name}\t{nome}\t{k}\t{h}\n")
            h = hashlib.sha256((c / "envpsp.dat").read_bytes()).hexdigest()
            fo.write(f"{c.name}\tenvpsp.dat\t1\t{0 if h in env_conhecidos else 1}\t{env_conhecidos.get(h, '(sem cópia)')}\n")
            print("cand", c.name, flush=True)


if __name__ == "__main__":
    main()
