#!/usr/bin/env python3
"""Auditoria de armazenamento do projeto (06/12/2026, pedido do Mike "COMPLEMENTO — AUDITORIA E OTIMIZAÇÃO DO ESPAÇO EM DISCO").
SÓ LEITURA: não apaga, não move, não compacta, não cria links. Grava apenas em AG/ESPACO_06DEZ/.

Coleta (sem seguir links simbólicos): caminho, tamanho aparente, espaço alocado (st_blocks×512), inode/nlink (hardlinks contados uma
vez), extensão. Duplicatas: só arquivos com o MESMO tamanho são comparados; depois sha256 do conteúdo inteiro (nome não importa).
ISOs: md5 (convenção do projeto) + onde o caminho/nome é citado (documentos .md/.tsv/.py/.txt/.json fora de build/ e testes/).
Arquivos compactados (.zip/.tar/.tar.gz/.tgz): lista de membros e quantos têm um arquivo de mesmo conteúdo fora do pacote.
Saídas: ARQUIVOS.tsv.gz (todos), DIRETORIOS.tsv, MAIORES_50.tsv, DUPLICATAS.tsv.gz, ISOS.tsv, COMPACTADOS.tsv, CATEGORIAS.tsv,
RESUMO.json.
"""
import collections
import gzip
import hashlib
import json
import os
import re
import sys
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/ESPACO_06DEZ"
IMG = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp", ".gim", ".tga"}
VID = {".avi", ".mp4", ".mkv", ".webm", ".pmf", ".mov"}
ARQ = {".zip", ".tar", ".gz", ".tgz", ".7z", ".xz", ".bz2"}


def sha(p, bloco=1 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(bloco)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def md5(p, bloco=1 << 22):
    h = hashlib.md5()
    with open(p, "rb") as f:
        while True:
            b = f.read(bloco)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def categoria(rel, ext):
    r = rel.lower()
    if r.startswith("build/venv/") or "/__pycache__/" in r or r.startswith("build/ollama/"):
        return "ambiente/cache"
    if ext == ".iso":
        return "ISO"
    if ext in VID:
        return "vídeo"
    if ext in ARQ or r.endswith(".tar.gz"):
        return "compactado"
    if ext in IMG:
        return "imagem"
    if ext in (".dat", ".bin", ".obj", ".prx", ".sfo", ".pgf", ".hca", ".awb"):
        return "binário do jogo/extração"
    if ext in (".md", ".tsv", ".csv", ".txt", ".json", ".log", ".py", ".sh", ".ini"):
        return "texto/código/dados"
    return "outro"


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    arqs, vistos = [], set()
    for dp, dns, fns in os.walk(ROOT, followlinks=False):
        for fn in fns:
            p = Path(dp) / fn
            try:
                st = p.lstat()
            except OSError:
                continue
            if not os.path.isfile(p) or p.is_symlink():
                continue
            rel = str(p.relative_to(ROOT))
            chave = (st.st_dev, st.st_ino)
            hard = chave in vistos
            vistos.add(chave)
            ext = p.suffix.lower()
            arqs.append(dict(rel=rel, ap=st.st_size, aloc=0 if hard else st.st_blocks * 512, nlink=st.st_nlink, ext=ext,
                             cat=categoria(rel, ext), mtime=int(st.st_mtime)))
    total_ap = sum(a["ap"] for a in arqs)
    total_al = sum(a["aloc"] for a in arqs)

    # diretórios (nível 1 e 2) — aparente e alocado
    dirs = collections.defaultdict(lambda: [0, 0, 0])
    for a in arqs:
        partes = a["rel"].split("/")
        for n in (1, 2, 3):
            if len(partes) > n:
                k = "/".join(partes[:n])
                dirs[k][0] += a["ap"]
                dirs[k][1] += a["aloc"]
                dirs[k][2] += 1
    with open(SAI / "DIRETORIOS.tsv", "w", encoding="utf-8") as f:
        f.write("nivel\tdiretorio\taparente_bytes\talocado_bytes\tarquivos\taparente_GB\talocado_GB\n")
        for k, (ap, al, n) in sorted(dirs.items(), key=lambda x: -x[1][1]):
            if al >= 50 * 2 ** 20 or k.count("/") == 0:
                f.write(f"{k.count('/') + 1}\t{k}\t{ap}\t{al}\t{n}\t{ap / 2**30:.2f}\t{al / 2**30:.2f}\n")

    # 50 maiores
    with open(SAI / "MAIORES_50.tsv", "w", encoding="utf-8") as f:
        f.write("arquivo\taparente_bytes\talocado_bytes\tcategoria\n")
        for a in sorted(arqs, key=lambda a: -a["ap"])[:50]:
            f.write(f"{a['rel']}\t{a['ap']}\t{a['aloc']}\t{a['cat']}\n")

    # duplicatas por conteúdo
    por_tam = collections.defaultdict(list)
    for a in arqs:
        if a["ap"] > 0 and a["aloc"] > 0:
            por_tam[a["ap"]].append(a)
    hashes = {}
    for tam, grupo in por_tam.items():
        if len(grupo) < 2:
            continue
        for a in grupo:
            try:
                a["sha"] = sha(ROOT / a["rel"])
            except OSError:
                a["sha"] = None
            hashes[a["rel"]] = a["sha"]
    grupos = collections.defaultdict(list)
    for a in arqs:
        if a.get("sha"):
            grupos[(a["sha"], a["ap"])].append(a)
    dup = [(k, g) for k, g in grupos.items() if len(g) > 1]
    dup.sort(key=lambda x: -(len(x[1]) - 1) * x[0][1])
    desperd = sum((len(g) - 1) * k[1] for k, g in dup)
    with gzip.open(SAI / "DUPLICATAS.tsv.gz", "wt", encoding="utf-8") as f:
        f.write("sha256\ttamanho_bytes\tcopias\tbytes_redundantes\tcategoria\tcaminhos\n")
        for (h, tam), g in dup:
            f.write(f"{h}\t{tam}\t{len(g)}\t{(len(g) - 1) * tam}\t{g[0]['cat']}\t{' | '.join(sorted(a['rel'] for a in g))}\n")
    # redundância por categoria e por par de diretórios de nível 2
    red_cat = collections.Counter()
    red_dir = collections.Counter()
    for (h, tam), g in dup:
        red_cat[g[0]["cat"]] += (len(g) - 1) * tam
        ds = sorted(g, key=lambda a: a["rel"])
        for a in ds[1:]:
            red_dir["/".join(a["rel"].split("/")[:2])] += tam

    # textos de referência (para dependências de ISOs e compactados)
    refs = []
    for a in arqs:
        r = a["rel"]
        if a["ext"] in (".md", ".tsv", ".py", ".txt", ".json", ".sh") and a["ap"] < 8 * 2 ** 20 and not r.startswith(("build/", "testes/")) \
                and "/_historico/" not in r.lower() and "ESPACO_06DEZ" not in r:
            try:
                refs.append((r, (ROOT / r).read_text(encoding="utf-8", errors="ignore")))
            except OSError:
                pass
    # scripts dentro de build/ também podem depender (raízes de fase): incluir só .py e .md pequenos de build/fase*/ e build/*/scripts
    for a in arqs:
        r = a["rel"]
        if r.startswith("build/") and a["ext"] in (".py", ".md", ".sh") and a["ap"] < 2 * 2 ** 20 and "/venv/" not in r \
                and "/ollama/" not in r and re.search(r"build/(fase\d+|grafica|d1final|d1retomada)/", r) and "/ferramentas/" not in r:
            try:
                refs.append((r, (ROOT / r).read_text(encoding="utf-8", errors="ignore")))
            except OSError:
                pass

    # ISOs
    isos = [a for a in arqs if a["ext"] == ".iso"]
    with open(SAI / "ISOS.tsv", "w", encoding="utf-8") as f:
        f.write("caminho\taparente_bytes\talocado_bytes\tmd5\tcitado_em_n\tcitado_em(ate 8)\n")
        for a in sorted(isos, key=lambda a: a["rel"]):
            nome = Path(a["rel"]).name
            cit = [r for r, t in refs if nome in t]
            a["md5"] = md5(ROOT / a["rel"])
            a["cit"] = cit
            f.write(f"{a['rel']}\t{a['ap']}\t{a['aloc']}\t{a['md5']}\t{len(cit)}\t{' | '.join(cit[:8])}\n")

    # compactados: membros que existem como arquivo de mesmo conteúdo no projeto
    por_sha = collections.defaultdict(list)
    for a in arqs:
        if a.get("sha"):
            por_sha[a["sha"]].append(a["rel"])
    tam_set = {a["ap"] for a in arqs}
    # arquivos de tamanho único (sem sha calculado) que coincidem em tamanho com membros de pacotes: hash sob demanda, em cache
    _cache = {}
    _por_tam_todos = collections.defaultdict(list)
    for b in arqs:
        if not b.get("sha") and b["aloc"] > 0:
            _por_tam_todos[b["ap"]].append(b)

    class _Unicos(dict):
        def get(self, tam, default=None):
            if tam not in _cache:
                _cache[tam] = {sha(ROOT / b["rel"]) for b in _por_tam_todos.get(tam, [])}
            return _cache[tam]
    unicos = _Unicos()
    with open(SAI / "COMPACTADOS.tsv", "w", encoding="utf-8") as f:
        f.write("arquivo\taparente_bytes\tmembros\tmembros_bytes\tmembros_com_copia_identica_fora\tbytes_dessas\n")
        for a in sorted((a for a in arqs if a["cat"] == "compactado"), key=lambda a: -a["ap"]):
            p = ROOT / a["rel"]
            membros = []
            try:
                if zipfile.is_zipfile(p):
                    with zipfile.ZipFile(p) as z:
                        for i in z.infolist():
                            if not i.is_dir():
                                membros.append((i.file_size, i.filename))
                elif tarfile.is_tarfile(p):
                    with tarfile.open(p) as t:
                        for m in t.getmembers():
                            if m.isfile():
                                membros.append((m.size, (p, m.name)))
            except Exception:
                pass
            n_dup = b_dup = 0
            if membros and a["ap"] < 4 * 2 ** 30:
                if tarfile.is_tarfile(p) and not zipfile.is_zipfile(p):
                    with tarfile.open(p) as t:
                        for m in t.getmembers():
                            if m.isfile() and m.size in tam_set:
                                h = hashlib.sha256(t.extractfile(m).read()).hexdigest()
                                if h in por_sha or h in unicos.get(m.size, {}):
                                    n_dup += 1
                                    b_dup += m.size
                elif zipfile.is_zipfile(p):
                    with zipfile.ZipFile(p) as z:
                        for i in z.infolist():
                            if not i.is_dir() and i.file_size in tam_set:
                                h = hashlib.sha256(z.read(i)).hexdigest()
                                if h in por_sha or h in unicos.get(i.file_size, {}):
                                    n_dup += 1
                                    b_dup += i.file_size
            f.write(f"{a['rel']}\t{a['ap']}\t{len(membros)}\t{sum(m[0] for m in membros)}\t{n_dup}\t{b_dup}\n")

    # categorias
    cat = collections.defaultdict(lambda: [0, 0, 0])
    for a in arqs:
        cat[a["cat"]][0] += a["ap"]
        cat[a["cat"]][1] += a["aloc"]
        cat[a["cat"]][2] += 1
    with open(SAI / "CATEGORIAS.tsv", "w", encoding="utf-8") as f:
        f.write("categoria\taparente_bytes\talocado_bytes\tarquivos\tredundante_exato_bytes\n")
        for k, (ap, al, n) in sorted(cat.items(), key=lambda x: -x[1][1]):
            f.write(f"{k}\t{ap}\t{al}\t{n}\t{red_cat.get(k, 0)}\n")

    with gzip.open(SAI / "ARQUIVOS.tsv.gz", "wt", encoding="utf-8") as f:
        f.write("arquivo\taparente\talocado\tnlink\tcategoria\tmtime\tsha256(se comparado)\n")
        for a in arqs:
            f.write(f"{a['rel']}\t{a['ap']}\t{a['aloc']}\t{a['nlink']}\t{a['cat']}\t{a['mtime']}\t{a.get('sha') or ''}\n")
    st = os.statvfs(ROOT)
    resumo = dict(arquivos=len(arqs), aparente_bytes=total_ap, alocado_bytes=total_al, livre_bytes=st.f_bavail * st.f_frsize,
                  duplicatas_grupos=len(dup), duplicatas_bytes_redundantes=desperd, redundante_por_categoria=dict(red_cat),
                  redundante_por_diretorio_nivel2=dict(red_dir.most_common(40)), isos=len(isos),
                  hardlinks=sum(1 for a in arqs if a["nlink"] > 1))
    (SAI / "RESUMO.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(resumo, ensure_ascii=False, indent=1)[:4000])


if __name__ == "__main__":
    main()
