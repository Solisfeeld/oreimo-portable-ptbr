#!/usr/bin/env python3
"""AG11/A6 — ENSAIO da integração textual pendente do Disco 2 numa raiz ISOLADA (06/12/2026).

Reaproveita o procedimento documentado (FASE13 RELATORIO_FINAL §9 e FASE14 RELATORIO_FINAL §9; regressão T5 de 17/11):
  passo 3  patch das 7 falas truncadas       -> PATCH_RESTAURACAO_7_09NOV/aplicar_patch7.py --destino <cópia> --aplicar
  passo 4  alterações editoriais da F13       -> ALTERACOES_EDITORIAIS.tsv, troca CONDICIONADA (só se o PT atual = texto anterior)
  passo 5  importação das 2.567               -> ferramentas/humana_disco2.py importar (cópia), arquivo gerado do
                                                 CONSOLIDADO_CANDIDATO_2610.tsv (13 alterações já embutidas), só chaves vazias
  depois   sincronizar_envpsp.py --disco 2 (sem --atualizar) e album.tsv da CANDIDATA_RECURSOS da F14
Nada oficial é gravado: sha256 de traducao/disco2/** e ferramentas/** conferidos antes e depois (aborta se mudar).
Marca nas unidades importadas (NT): "A6 ENSAIO 06/12 — importação experimental; NÃO é aprovação editorial; procedência; grupo".

    python3 ag11_ensaio_a6.py            -> build/ag11_a6_ensaio_06dez/raiz + relatório em AG/AG11_A6_reprodutibilidade/
"""
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
SAI = AG / "AG11_A6_reprodutibilidade"
RAIZ = ROOT / "build/ag11_a6_ensaio_06dez/raiz"
API = ROOT / "traducao/disco2/auditoria_pre_integracao"
F13 = API / "FASE13_REVISAO_EDITORIAL_AUTONOMA"
F14 = API / "FASE14_RECURSOS_RESTANTES"
PATCH7 = API / "PATCH_RESTAURACAO_7_09NOV/aplicar_patch7.py"
CONSOL = F13 / "CANDIDATA_EDITORIAL/CONSOLIDADO_CANDIDATO_2610.tsv"
ALTER = F13 / "ALTERACOES_EDITORIAIS.tsv"
INV = ROOT / "traducao/PREPARACAO_FINAL_21NOV/INVENTARIO_A6_2567.tsv"
F14_CENAS = ROOT / "build/fase14/raiz/traducao/disco2/cenas"
csv.field_size_limit(10 ** 8)
sys.path.insert(0, str(ROOT / "ferramentas"))
import tradfile  # noqa: E402


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def oficiais():
    fs = [p for p in (ROOT / "traducao/disco2").rglob("*") if p.is_file() and "auditoria_pre_integracao" not in p.parts]
    fs += [p for p in (ROOT / "ferramentas").rglob("*.py")]
    fs += [ROOT / "traducao/nomes.tsv"]
    return {str(p.relative_to(ROOT)): sha(p) for p in sorted(fs)}


def ler(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def _campo(x):
    """desfaz a aspa de CSV só quando o campo é CSV válido ("…" com todas as aspas internas dobradas); senão, texto bruto.
    O CONSOLIDADO_CANDIDATO_2610.tsv mistura os dois casos (falas que começam/terminam com aspas sem escape)."""
    if len(x) >= 2 and x[0] == x[-1] == '"':
        meio = x[1:-1]
        # o csv.writer só põe aspas num campo que contém aspas: sem '""' interno, as aspas externas são do texto
        if '""' in meio and '"' not in meio.replace('""', ''):
            return meio.replace('""', '"')
    return x


def ler_bruto(p):
    """TSV linha a linha (sem o analisador de CSV); cada campo passa por _campo()."""
    linhas = Path(p).read_text(encoding="utf-8").split("\n")
    cab = linhas[0].split("\t")
    out = []
    for ln in linhas[1:]:
        if not ln:
            continue
        cs = ln.split("\t")
        assert len(cs) == len(cab), (p, ln[:80])
        out.append({k: _campo(v) for k, v in zip(cab, cs)})
    return out


def montar():
    if RAIZ.exists():
        shutil.rmtree(RAIZ)
    RAIZ.mkdir(parents=True)
    shutil.copytree(ROOT / "ferramentas", RAIZ / "ferramentas", ignore=shutil.ignore_patterns("__pycache__", "ppsspp", "publicacao"))
    shutil.copytree(ROOT / "traducao/disco2", RAIZ / "traducao/disco2",
                    ignore=shutil.ignore_patterns("auditoria_pre_integracao", "cenas_backup_candidata", "__pycache__"))
    for extra in ("traducao/nomes.tsv", "GLOSSARIO.md", "FORMATOS.md"):
        (RAIZ / extra).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / extra, RAIZ / extra)
    # o construtor e a sincronização leem build/extraido/disco2_{jp,en}: link simbólico (só leitura; nada é gravado lá)
    (RAIZ / "build").mkdir()
    (RAIZ / "build/extraido").symlink_to(ROOT / "build/extraido")


def rodar(*args, cwd=None):
    r = subprocess.run([sys.executable, *map(str, args)], cwd=cwd or RAIZ, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def pts(d):
    out = {}
    for p in sorted(Path(d).glob("*.txt")):
        for e in tradfile.parse(p)[1]:
            out[(p.stem, e.idx)] = e
    return out


def main():
    rel = {}
    antes = oficiais()
    montar()
    cenas = RAIZ / "traducao/disco2/cenas"
    base = pts(cenas)
    rel["base"] = dict(unidades=len(base), com_pt=sum(1 for e in base.values() if e.pt))

    # passo 3 — patch das 7
    rc, out = rodar(PATCH7, "--destino", cenas, "--aplicar")
    rel["passo3_patch7"] = dict(rc=rc, saida=out.strip().splitlines()[-9:])
    if rc:
        raise SystemExit("passo 3 falhou:\n" + out)

    # passo 4 — alterações editoriais da F13, troca condicionada (só unidades que JÁ têm PT na cena)
    alt = ler(ALTER)
    feitas, ja, puladas, conflito = [], [], [], []
    for r in alt:
        if r["cena"] == "envpsp":
            continue
        c, i = r["cena"], int(r["idx_jp"])
        p = cenas / f"{c}.txt"
        s, ents = tradfile.parse(p)
        e = next(x for x in ents if x.idx == i)
        if not e.pt:
            puladas.append((c, i, "vazia na cena: entra pelo consolidado (passo 5)"))
            continue
        if e.pt == r["texto_escolhido_completo"]:
            ja.append((c, i))
            continue
        if e.pt != r["texto_anterior_completo"]:
            conflito.append((c, i, "PT atual ≠ texto anterior registrado: não troco"))
            continue
        e.pt = r["texto_escolhido_completo"]
        e.nt = (e.nt + " | " if e.nt else "") + f"A6 ENSAIO 06/12: alteração editorial F13 {r['origem_decisao']} (troca condicionada)"
        p.write_text(tradfile.render(s, ents), encoding="utf-8")
        feitas.append((c, i, r["origem_decisao"]))
    rel["passo4_editoriais"] = dict(aplicadas=len(feitas), ja_iguais=len(ja), vazias_vao_pelo_consolidado=len(puladas),
                                    conflitos=conflito, lista=feitas)

    # passo 5 — importação a partir do consolidado da F13, só chaves vazias
    inv = {(r["cena"], int(r["idx"])): r for r in ler(INV)}
    cons = ler_bruto(CONSOL)
    atual = pts(cenas)
    imp, ja_cena, fora_inv, diverg43 = [], 0, [], []
    for r in cons:
        k = (r["cena"], int(r["idx"]))
        e = atual[k]
        if e.pt:
            ja_cena += 1
            if e.pt != r["pt-br"]:
                diverg43.append(k)
            continue
        if k not in inv:
            fora_inv.append(k)
        imp.append(r)
    arq = RAIZ / "importacao_A6_ensaio_06dez.tsv"
    with open(arq, "w", encoding="utf-8", newline="") as f:   # como o T5 de 17/11: TSV cru, sem aspas de CSV
        f.write("\t".join(["cena", "idx", "jp", "pt", "estado", "observacoes"]) + "\n")
        for r in imp:
            campos = [r["cena"], r["idx"], r["jp"], r["pt-br"], "APROVADA",
                      "A6 ENSAIO 06/12 (cópia isolada): APROVADA aqui = só gatilho técnico do importador, NÃO é aprovação editorial"]
            assert not any("\t" in x or "\n" in x for x in campos), (r["cena"], r["idx"])
            f.write("\t".join(campos) + "\n")
    rc, out = rodar(RAIZ / "ferramentas/humana_disco2.py", "importar", arq)
    rel["passo5_importacao"] = dict(rc=rc, linhas=len(imp), ja_com_pt_na_cena=ja_cena, fora_do_inventario=fora_inv,
                                    consolidado_diferente_da_cena_nas_ja_integradas=diverg43, saida=out.strip().splitlines()[-6:])
    if rc:
        raise SystemExit("passo 5 falhou:\n" + out[-3000:])
    # marca correta (o importador escreve "tradução humana (importada em …)", rótulo herdado do fluxo humano: aqui é falso)
    marcadas = 0
    for p in sorted(cenas.glob("*.txt")):
        s, ents = tradfile.parse(p)
        mud = False
        for e in ents:
            k = (p.stem, e.idx)
            if k in inv and "tradução humana (importada em" in e.nt:
                g = inv[k]
                e.nt = (f"A6 ENSAIO 06/12 — importação experimental (NÃO é aprovação editorial); procedência: {g['origem']}; "
                        f"grupo: {g['grupo']}; aprovação humana: {g['aprovacao_humana']}")
                mud = True
                marcadas += 1
        if mud:
            p.write_text(tradfile.render(s, ents), encoding="utf-8")
    rel["passo5_marcas_nt"] = marcadas

    # envpsp e álbum
    rc, out = rodar(RAIZ / "ferramentas/sincronizar_envpsp.py", "--disco", "2")
    env_raiz = RAIZ / "traducao/disco2/sistema/envpsp.tsv"
    # alterações editoriais da F13 no envpsp (L2 ×2 no token 2619, sequenciais; L3 = 6109, preenchido pela sincronização)
    linhas = [l.split("\t") for l in env_raiz.read_text(encoding="utf-8").split("\n")]
    env_alt = []
    for r in alt:
        if r["cena"] != "envpsp":
            continue
        for l in linhas:
            if l and l[0] == r["idx_jp"] and len(l) > 3:
                if l[3] == r["texto_anterior_completo"]:
                    l[3] = r["texto_escolhido_completo"]
                    env_alt.append((r["idx_jp"], r["origem_decisao"], "trocado"))
                elif l[3] == r["texto_escolhido_completo"]:
                    env_alt.append((r["idx_jp"], r["origem_decisao"], "já igual"))
                else:
                    env_alt.append((r["idx_jp"], r["origem_decisao"], "CONFLITO: não troco"))
    env_raiz.write_text("\n".join("\t".join(l) for l in linhas), encoding="utf-8")
    env_f14 = F14 / "CANDIDATA_RECURSOS/envpsp.tsv"
    f14l = {l.split("\t")[0]: l.split("\t") for l in env_f14.read_text(encoding="utf-8").split("\n") if l}
    difs = [(l[0], [i for i, (x, y) in enumerate(zip(l, f14l.get(l[0], []))) if x != y]) for l in linhas if l and l != f14l.get(l[0])]
    rel["envpsp"] = dict(rc=rc, saida=out.strip().splitlines()[-4:], alteracoes_F13=env_alt,
                         igual_candidata_F14=sha(env_raiz) == sha(env_f14), linhas_diferentes_da_F14=difs)
    alb_of = ROOT / "traducao/disco2/sistema/album.tsv"
    alb_f14 = F14 / "CANDIDATA_RECURSOS/album.tsv"
    man = F14 / "CANDIDATA_RECURSOS/MANIFESTO.tsv"
    shutil.copy2(alb_f14, RAIZ / "traducao/disco2/sistema/album.tsv")
    rel["album"] = dict(oficial_sha=sha(alb_of)[:16], candidata_f14_sha=sha(alb_f14)[:16],
                        oficial_citado_no_manifesto=sha(alb_of) in man.read_text(encoding="utf-8") if man.exists() else None)

    # conferência com a F14 (cenas), unidade por unidade
    fim, f14 = pts(cenas), pts(F14_CENAS)
    dif_pt = [k for k in f14 if fim[k].pt != f14[k].pt]
    vazias = [k for k, e in fim.items() if not e.pt]
    inv_ok = sum(1 for k in inv if fim[k].pt and fim[k].pt == f14[k].pt)
    rel["conferencia_F14"] = dict(unidades=len(fim), com_pt=len(fim) - len(vazias), vazias=vazias[:20],
                                  pt_diferente_da_F14=len(dif_pt), lista_dif=dif_pt[:40], inventario_igual_F14=inv_ok)

    depois = oficiais()
    rel["oficiais_intactos"] = antes == depois
    if antes != depois:
        rel["oficiais_alterados"] = [k for k in depois if antes.get(k) != depois[k]]
    SAI.mkdir(parents=True, exist_ok=True)
    (SAI / "ENSAIO_A6_RESULTADO.json").write_text(json.dumps(rel, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps(rel, ensure_ascii=False, indent=1, default=str)[:6000])


if __name__ == "__main__":
    main()
