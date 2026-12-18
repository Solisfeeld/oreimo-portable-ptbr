"""Diagnóstico (somente leitura do projeto) das 2 falhas de testes/teste_humana_disco2.py: repete exportar e
revisao --todas numa cópia isolada e lista os campos que divergem."""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(ROOT / "ferramentas"))
import humana_disco2 as h
INV = ("cena", "idx", "tipo", "jp", "codigos", "pt", "estado")
mot_of = h._motivos_historicos()
motivo_de = lambda r: next((o.split(": ", 1)[1] for o in (r.get("observacoes") or "").split("; ") if o.startswith(h.PREFIXO_MOTIVO + ": ")), "")
REV = ROOT / "traducao" / "disco2" / "revisao_humana"
with tempfile.TemporaryDirectory(dir=".") as d3:
    P = Path(d3)
    for x in ("ferramentas", "traducao"):
        shutil.copytree(ROOT / x, P / x, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(ROOT / "GLOSSARIO.md", P / "GLOSSARIO.md")
    D2 = P / "traducao" / "disco2"
    env3 = {k: v for k, v in os.environ.items() if k != "OREIMO_CENAS_D2"}
    ferr = lambda a: subprocess.run([sys.executable, str(P / "ferramentas" / "humana_disco2.py")] + a, capture_output=True, text=True, env=env3, cwd=P)
    pend_of = h._ler(ROOT / "traducao" / "disco2" / "humana" / "pendentes.tsv")
    r = ferr(["exportar"]); print("exportar rc", r.returncode, r.stdout[-300:], r.stderr[-300:])
    pend_n = h._ler(D2 / "humana" / "pendentes.tsv")
    print("linhas oficial", len(pend_of), "regenerado", len(pend_n))
    dif = {}
    for x, y in zip(pend_n, pend_of):
        for c in INV:
            if x[c] != y[c]:
                dif.setdefault(c, []).append((y["cena"], y["idx"], y[c][:60], x[c][:60]))
    for c, v in dif.items(): print(f"  campo {c}: {len(v)} divergências; ex.: {v[:3]}")
    mot = [(x["cena"], x["idx"], motivo_de(x)[:50], mot_of.get((x["cena"], int(x["idx"])), "<sem histórico>")[:50]) for x in pend_n if motivo_de(x) != mot_of.get((x["cena"], int(x["idx"])))]
    print("  motivo histórico divergente:", len(mot), mot[:3])
    r = ferr(["revisao", "--todas"]); print("revisao rc", r.returncode, r.stderr[-300:])
    n_of = sorted(x.name for x in REV.glob("*.tsv")); n_n = sorted(x.name for x in (D2 / "revisao_humana").glob("*.tsv"))
    print("planilhas: oficial", len(n_of), "regenerado", len(n_n), "só oficial", sorted(set(n_of) - set(n_n))[:5], "só regenerado", sorted(set(n_n) - set(n_of))[:5])
    tot = {}
    for nm in sorted(set(n_of) & set(n_n)):
        a_, b_ = h._ler(REV / nm), h._ler(D2 / "revisao_humana" / nm)
        if len(a_) != len(b_): tot.setdefault("nº de linhas", []).append((nm, len(a_), len(b_)))
        for u, v in zip(a_, b_):
            for c in INV:
                if u[c] != v[c]: tot.setdefault(c, []).append((nm, u["cena"], u["idx"], u[c][:50], v[c][:50]))
            if motivo_de(v) != mot_of.get((v["cena"], int(v["idx"])), motivo_de(v)): tot.setdefault("motivo", []).append((nm, v["cena"], v["idx"]))
    for c, v in tot.items(): print(f"  revisao campo {c}: {len(v)}; ex.: {v[:3]}")
