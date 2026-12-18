#!/usr/bin/env python3
"""Regressão da correção de humana_disco2.py (17/11) — só em raízes descartáveis; nada oficial é tocado (sha256 antes/depois).
Duas raízes idênticas (cópia de ferramentas/ + traducao/disco2/ sem a auditoria), uma com a ferramenta ANTIGA e outra com a NOVA;
nas duas: estratégia B (arquivo de motivos em humana/) + cenas da F14 (simula a integração). Cenários:
  T1 `reservadas` com o reservadas.tsv atual        → antiga reescreve EN/ES/contexto; nova não muda nada já preenchido
  T2 `reservadas` com uma coluna extra (`motivo`)    → antiga apaga a coluna; nova a preserva célula a célula
  T3 `revisao CENA --tirar-da-cena` em cena com reservas traduzidas → antiga perde o PT (some da cena e da planilha); nova não
  T4 `exportar`, `revisao --todas`, `validar todas`  → reservas/motivos intactos; cenas iguais
  T5 importação das 2.567 (estado APROVADA = autorização do Mike de 17/11, com a marca de revisão) sobre as cenas OFICIAIS
     copiadas → 0 erros (sem falso positivo da guarda de truncamento) e PT = F14 nas 2.567 chaves
  T6 as 7 falas truncadas conhecidas (texto que chegou a ser integrado) → a nova recusa as 7
  T7 `integrar` com lote que reserva 1 unidade nova → o motivo vai para o arquivo de motivos (antiga: perdia)
  python3 regressao_humana.py   → RESULTADO.json
"""
import csv, hashlib, json, shutil, subprocess, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); T = Path(__file__).resolve().parent
NOVO = T.parent / "novo/humana_disco2.py"
F14 = ROOT / "build/fase14/raiz"
MOT = ROOT / "traducao/PRE_INTEGRACAO_17NOV/ensaio_2610/motivos_reservas_2610.tsv"
IMP = ROOT / "traducao/disco2/auditoria_pre_integracao/FASE11_ENSAIO_IMPORTACAO/IMPORTACAO_SEGURA_2567.tsv"
TRUNC = ROOT / "traducao/disco2/auditoria_pre_integracao/RECUPERACAO_INTEGRIDADE_09NOV/TRUNCAMENTOS_CONFIRMADOS.tsv"
BASE = ROOT / "build/correcoes_mecanismos_17nov/raizes"
csv.field_size_limit(10 ** 8)


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def oficiais():
    fs = sorted((ROOT / "traducao/disco2/humana").glob("*.tsv")) + sorted((ROOT / "traducao/disco2/cenas").glob("*.txt")) + \
        [ROOT / "ferramentas/humana_disco2.py", ROOT / "ferramentas/oreimo_script.py", ROOT / "ferramentas/construir.py"]
    return {str(f.relative_to(ROOT)): sha(f) for f in fs}


def montar(nome, ferramenta, cenas_f14=True):
    raiz = BASE / nome
    if raiz.exists(): shutil.rmtree(raiz)
    raiz.mkdir(parents=True)
    shutil.copytree(ROOT / "ferramentas", raiz / "ferramentas", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(ROOT / "traducao/disco2", raiz / "traducao/disco2",
                    ignore=shutil.ignore_patterns("auditoria_pre_integracao", "cenas_backup_candidata", "__pycache__"))
    for extra in ("traducao/nomes.tsv", "GLOSSARIO.md", "FORMATOS.md"):
        if (ROOT / extra).exists():
            (raiz / extra).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(ROOT / extra, raiz / extra)
    if ferramenta == "novo":
        shutil.copy2(NOVO, raiz / "ferramentas/humana_disco2.py")
    shutil.copy2(MOT, raiz / "traducao/disco2/humana/motivos_reservas_2610.tsv")       # estratégia B
    if cenas_f14:
        for f in (F14 / "traducao/disco2/cenas").glob("*.txt"):
            shutil.copy2(f, raiz / "traducao/disco2/cenas" / f.name)
        shutil.copy2(F14 / "ferramentas/oreimo_script.py", raiz / "ferramentas/oreimo_script.py")
    return raiz


def rodar(raiz, *args):
    r = subprocess.run([sys.executable, str(raiz / "ferramentas/humana_disco2.py"), *args], cwd=raiz, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr)[-1500:]


def ler(p):
    return list(csv.DictReader(open(p, encoding="utf-8").read().lstrip("﻿").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE))


def pt_cenas(raiz):
    sys.path.insert(0, str(ROOT / "ferramentas")); import tradfile  # noqa
    out = {}
    for f in (raiz / "traducao/disco2/cenas").glob("*.txt"):
        for e in tradfile.parse(f)[1]:
            out[(f.stem, e.idx)] = e.pt
    return out


def main():
    antes = oficiais(); R = {}
    res_keys = [(r["cena"], int(r["idx"])) for r in ler(MOT)]
    for v in ("antigo", "novo"):
        raiz = montar(v, v); h = raiz / "traducao/disco2/humana"
        # T1
        s0 = sha(h / "reservadas.tsv"); rc, out = rodar(raiz, "reservadas")
        a0 = {(r["cena"], r["idx"]): r for r in ler(ROOT / "traducao/disco2/humana/reservadas.tsv")}
        a1 = {(r["cena"], r["idx"]): r for r in ler(h / "reservadas.tsv")}
        mud = {c: sum(1 for k in a0 if a1.get(k, {}).get(c) != a0[k].get(c)) for c in ("en", "es", "contexto", "falante", "ouvinte")}
        R[f"T1_{v}"] = dict(rc=rc, arquivo_mudou=sha(h / "reservadas.tsv") != s0, celulas_alteradas=mud, saida=out[-300:])
        # T2
        com = [dict(r, motivo=m) for r, m in zip(ler(ROOT / "traducao/disco2/humana/reservadas.tsv"), [x["motivo"] for x in ler(MOT)])]
        cab = ["cena", "idx", "motivo"] + [c for c in com[0] if c not in ("cena", "idx", "motivo")]
        with open(h / "reservadas.tsv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cab, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
            w.writeheader(); w.writerows(com)
        rc, out = rodar(raiz, "reservadas")
        dep = ler(h / "reservadas.tsv")
        R[f"T2_{v}"] = dict(rc=rc, coluna_motivo_presente="motivo" in dep[0], motivos_iguais=sum(1 for a, b in zip(com, dep) if b.get("motivo") == a["motivo"]),
                            linhas=len(dep), saida=out[-300:])
        shutil.copy2(ROOT / "traducao/disco2/humana/reservadas.tsv", h / "reservadas.tsv")
        # T3: cena com mais reservas traduzidas na F14
        pts = pt_cenas(raiz)
        cont = {}
        for k in res_keys:
            if pts.get(k): cont[k[0]] = cont.get(k[0], 0) + 1
        cena = max(cont, key=cont.get)
        rkeys = {k for k in res_keys if k[0] == cena and pts.get(k)}
        rc, out = rodar(raiz, "revisao", cena, "--tirar-da-cena")
        plan = {int(r["idx"]): r for r in ler(raiz / f"traducao/disco2/revisao_humana/{cena}.tsv")}
        perdidas = [i for (_, i) in rkeys if not (plan.get(i, {}).get("pt") or "").strip()]
        R[f"T3_{v}"] = dict(cena=cena, reservas_traduzidas=len(rkeys), pt_perdido=len(perdidas), rc=rc, saida=out[-300:])
        # T4 (raiz nova, para não herdar o T3)
        raiz = montar(v + "_t4", v); h = raiz / "traducao/disco2/humana"
        p0 = pt_cenas(raiz); m0 = sha(h / "motivos_reservas_2610.tsv"); r0 = sha(h / "reservadas.tsv")
        outs = [rodar(raiz, *a) for a in (("exportar",), ("revisao", "--todas"), ("validar", "todas"))]
        p1 = pt_cenas(raiz)
        R[f"T4_{v}"] = dict(rcs=[o[0] for o in outs], cenas_iguais=p0 == p1, motivos_iguais=sha(h / "motivos_reservas_2610.tsv") == m0,
                            reservadas_igual=sha(h / "reservadas.tsv") == r0, saida=" || ".join(o[1][-200:] for o in outs))
    # T5: importação das 2.567 com a ferramenta nova, sobre as cenas OFICIAIS copiadas
    raiz = montar("novo_t5", "novo", cenas_f14=False)
    shutil.copy2(F14 / "ferramentas/oreimo_script.py", raiz / "ferramentas/oreimo_script.py")
    rows = ler(IMP)
    with open(raiz / "imp.tsv", "w", encoding="utf-8", newline="") as fh:
        cab = ["cena", "idx", "jp", "pt", "estado", "observacoes"]
        fh.write("\t".join(cab) + "\n")
        for r in rows:
            obs = "importação autorizada pelo Mike em 17/11 (não é revisão editorial)"
            fh.write("\t".join([r["cena"], r["idx"], r["jp"], r["pt"], "APROVADA", obs]) + "\n")
    rc, out = rodar(raiz, "importar", str(raiz / "imp.tsv"))
    f14 = pt_cenas(montar("f14_ref", "antigo")); dep = pt_cenas(raiz)
    chaves = [(r["cena"], int(r["idx"])) for r in rows]
    iguais = sum(1 for k in chaves if dep.get(k) == f14.get(k))
    R["T5_novo"] = dict(rc=rc, linhas=len(rows), pt_igual_F14=iguais, diferentes=[k for k in chaves if dep.get(k) != f14.get(k)][:10], saida=out[-600:])
    # T6: truncadas
    sys.path.insert(0, str(T.parent / "novo")); import importlib; hd = importlib.import_module("humana_disco2")
    tr = ler(TRUNC)
    R["T6_novo"] = dict(truncadas=len(tr), recusadas=sum(1 for r in tr if hd._truncada(r["jp"], r["texto_na_cena_oficial"])),
                        completas_aceitas=sum(1 for r in tr if not hd._truncada(r["jp"], r["texto_recuperado"] or r["pt_v4_completo (arquivo V4)"])))
    # T7: integrar com reserva nova
    for v in ("antigo", "novo"):
        raiz = montar(v + "_t7", v); h = raiz / "traducao/disco2/humana"
        pts = pt_cenas(raiz)
        rs = set(res_keys); livre = next(k for k in sorted(pts) if k not in rs)
        (raiz / "lote.py").write_text(f"T = {{}}\nRESERVADAS = {{{livre[0]!r}: {{{livre[1]}: 'teste de regressão 17/11'}}}}\n")
        rc, out = rodar(raiz, "integrar", str(raiz / "lote.py"))
        mot = {(r["cena"], int(r["idx"])): r["motivo"] for r in ler(h / "motivos_reservas_2610.tsv")}
        R[f"T7_{v}"] = dict(rc=rc, reserva_nova=list(livre), motivo_registrado=mot.get(livre), total_motivos=len(mot), saida=out[-300:])
    R["oficiais_intactos"] = antes == oficiais()
    json.dump(R, open(T / "RESULTADO.json", "w"), indent=1, ensure_ascii=False, default=str)
    for k, v in R.items():
        print(k, {a: b for a, b in v.items() if a != "saida"} if isinstance(v, dict) else v)


if __name__ == "__main__":
    main()
