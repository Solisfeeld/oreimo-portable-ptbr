#!/usr/bin/env python3
"""AUDITORIA GRÁFICA (21/11) — PASSO 3: cobertura PT conhecida de cada recurso (sem julgamento visual ainda).
Fontes cruzadas: MANIFESTO_IMAGENS_FINAIS_21NOV.tsv (linhas por chave, com estado), imagens que o CONSTRUTOR gera
(build/imagens/tukkomi/pt, build/imagens/pt_ui, build/imagens/disco2/pt_ui), conteúdo das ISOs PT (entrega D1, cand. 13/11, F14)
e a classe da auditoria de 17/11 (só textos que o EN mudou).
Saída: dados/cobertura_d{n}.tsv  e  dados/unicos.tsv (1 linha por CONTEÚDO visual distinto, JP ou EN, nos 2 discos, com os recursos
que o usam) — base das folhas de contato.
"""
import collections, csv, re, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); A = Path(__file__).resolve().parent.parent; D = A / "dados"
sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
MAN = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_21NOV.tsv"


def chaves_manifesto(rec):
    if rec.startswith("ISO:"):
        return [("ISO", "/" + rec[4:])]
    if rec.startswith("first.dat:"):
        return [("first.dat", rec[len("first.dat:"):])]
    if rec.startswith("FONTE.PGF"):
        return []
    return [("RES.DAT", c.strip()) for c in re.split(r"\s+[/+]\s+", rec)]


def casa(arquivo, chave_rec, arq_m, k):
    """mesma semântica de imagens_pt._chave: 'pasta_raiz/nome' (qualificada) ou só o nome; first.dat pelo caminho; ISO pelo caminho"""
    if arquivo != arq_m:
        return False
    if arquivo == "ISO":
        return chave_rec.upper() == k.upper()
    partes = chave_rec.split("/")
    if arquivo == "first.dat":
        return chave_rec == k or f"{partes[0]}/{partes[-1]}" == k
    return k == partes[-1] or k == f"{partes[0]}/{partes[-1]}"


def estado_man(txt):
    import sobrepor_manifesto as S
    return "pendente" if S.TEXTO_PENDENTE.search(txt.split("(registro:")[0]) else "aprovado"


def construtor(d):
    tk = {p.stem + ".gim" for p in (ROOT / "build/imagens/tukkomi/pt").glob("*.png")}
    ui = {p.name[:-4].replace("@", "/") for p in (ROOT / "build/imagens/pt_ui").glob("*.png")}
    if d == "1":
        return tk | ui
    return tk | ui | {p.name[:-4].replace("@", "/") for p in (ROOT / "build/imagens/disco2/pt_ui").glob("*.png")}   # (D2 só usa as do D1 de conteúdo idêntico)


def main():
    import sobrepor_manifesto as S
    man = list(csv.DictReader(open(MAN, encoding="utf-8"), delimiter="\t"))
    pend = S.PENDENTES_LISTA
    aud17 = {}
    for d in "12":
        for r in csv.DictReader(open(ROOT / f"traducao/AUDITORIA_IMAGENS_JP_EN_PT_17NOV/INVENTARIO_D{d}.tsv", encoding="utf-8"), delimiter="\t"):
            aud17[(d, r["arquivo"])] = r["classe"]
    unicos = collections.OrderedDict()
    for d in "12":
        rec = list(csv.DictReader(open(D / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t"))
        cons = construtor(d); out = []
        for r in rec:
            linhas = []
            for i, m in enumerate(man, 2):
                if m["disco"] not in (d, "1 e 2"):
                    continue
                if any(casa(r["arquivo"], r["chave"], a, k) for a, k in chaves_manifesto(m["recurso"])):
                    est = "pendente" if (d, m["recurso"]) in pend else estado_man(m["aprovacao_visual"])
                    linhas.append(f"{i}:{est}")
            partes = r["chave"].split("/")
            no_cons = r["arquivo"] == "RES.DAT" and (partes[-1] in cons or f"{partes[0]}/{partes[-1]}" in cons)
            pt_cols = [c for c in r if c.endswith("_difere_jp")]
            o = dict(r, manifesto=";".join(linhas), construtor=no_cons,
                     pt_build=";".join(c[:-len("_difere_jp")] for c in pt_cols if r[c] == "True"),
                     aud17=aud17.get((d, r["exemplo_caminho"]), ""))
            out.append(o)
            for v in ("jp", "en"):
                for px in filter(None, r[f"px_{v}"].split(";")):
                    u = unicos.setdefault(px, dict(px=px, dim=r["dim"], categorias=set(), recursos=set(), versoes=set(), cobertura=set()))
                    u["categorias"].add(r["categoria"]); u["recursos"].add(f"D{d}:{r['chave']}"); u["versoes"].add(f"D{d}{v}")
                    if o["manifesto"]:
                        u["cobertura"].add("manifesto")
                    if no_cons:
                        u["cobertura"].add("construtor")
                    if o["pt_build"]:
                        u["cobertura"].add("pt_build")
        with open(D / f"cobertura_d{d}.tsv", "w", encoding="utf-8", newline="") as fo:
            w = csv.DictWriter(fo, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
        c = collections.Counter((bool(o["manifesto"]), o["construtor"], bool(o["pt_build"])) for o in out)
        print(f"D{d}", len(out), "recursos; (manifesto, construtor, pt_build):", dict(c))
    with open(D / "unicos.tsv", "w", encoding="utf-8", newline="") as fo:
        w = csv.writer(fo, delimiter="\t", lineterminator="\n"); w.writerow(["uid", "px", "dim", "categorias", "versoes", "cobertura", "n_recursos", "recursos"])
        for i, u in enumerate(unicos.values(), 1):
            w.writerow([f"U{i:04d}", u["px"], u["dim"], ",".join(sorted(u["categorias"])), ",".join(sorted(u["versoes"])), ",".join(sorted(u["cobertura"])),
                        len(u["recursos"]), " ; ".join(sorted(u["recursos"]))[:600]])
    print("conteúdos únicos (JP∪EN, 2 discos):", len(unicos))


if __name__ == "__main__":
    main()
