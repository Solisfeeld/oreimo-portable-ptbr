#!/usr/bin/env python3
"""AUDITORIA GRÁFICA (21/11) — PASSO 2: agrupa as OCORRÊNCIAS em RECURSOS.
Recurso = (disco, arquivo, chave), chave = caminho sem o prefixo da cena ("script/<CENA>/[NNN/]NNN" → "image_xxx/…"), de modo que a
textura global e as cópias por cena são UM recurso com N ocorrências. Para cada recurso: conteúdos JP, EN e PT (entrega D1 / cand.
13/11 D1 / F14 D2), nº de ocorrências, se o conteúdo é o mesmo em todas as ocorrências.
Saída: dados/recursos_d{n}.tsv
"""
import collections, csv, re
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "dados"
PT = {"1": ["entrega_d1", "cand13nov_d1"], "2": ["f14_d2"]}


def chave(arq, p):
    return p if arq == "ISO" else re.sub(r"^script/[^/]+/(?:\d+/)?\d{3}", "", p)


def carregar(d):
    rec = collections.OrderedDict()
    fontes = [("jp", D / f"ocorrencias_d{d}.tsv"), ("en", D / f"ocorrencias_d{d}.tsv")] + [(r, D / f"ocorrencias_pt_{r}.tsv") for r in PT[d]]
    lidos = {}
    for ver, f in fontes:
        if f not in lidos:
            lidos[f] = list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))
        for x in lidos[f]:
            if x["versao"] != ver or not x["px"]:
                continue
            k = (x["arquivo"], chave(x["arquivo"], x["caminho"]))
            r = rec.setdefault(k, dict(arquivo=k[0], chave=k[1], nome=x["nome"], w=x["w"], h=x["h"], **{f"px_{v}": collections.Counter() for v, _ in fontes},
                                       caminhos=[]))
            r[f"px_{ver}"][x["px"]] += 1
            if ver == "jp":
                r["caminhos"].append(x["caminho"])
    return rec, [v for v, _ in fontes]


def main():
    for d in "12":
        rec, vers = carregar(d)
        out = []
        for r in rec.values():
            o = dict(disco=d, arquivo=r["arquivo"], chave=r["chave"], categoria=("ISO" if r["arquivo"] == "ISO" else (r["arquivo"] + ":" if r["arquivo"] == "first.dat" else "") + r["chave"].split("/")[0]),
                     nome=r["nome"], dim=f"{r['w']}x{r['h']}", ocorrencias=sum(r["px_jp"].values()))
            for v in vers:
                c = r[f"px_{v}"]; o[f"px_{v}"] = ";".join(sorted(c)); o[f"n_{v}"] = sum(c.values())
            o["en_difere"] = o["px_jp"] != o["px_en"]
            for v in vers[2:]:
                o[f"{v}_difere_jp"] = bool(o[f"px_{v}"]) and o[f"px_{v}"] != o["px_jp"]
            o["um_conteudo_jp"] = ";" not in o["px_jp"]
            o["exemplo_caminho"] = r["caminhos"][0] if r["caminhos"] else ""
            out.append(o)
        with open(D / f"recursos_d{d}.tsv", "w", encoding="utf-8", newline="") as fo:
            w = csv.DictWriter(fo, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
        cats = collections.Counter(o["categoria"] for o in out); en = collections.Counter(o["categoria"] for o in out if o["en_difere"])
        print(f"D{d}: {len(out)} recursos, {sum(o['ocorrencias'] for o in out)} ocorrências JP, >1 conteúdo JP: {sum(not o['um_conteudo_jp'] for o in out)}")
        for c in sorted(cats):
            print(f"   {c:26s} {cats[c]:5d}  EN≠JP {en[c]}")


if __name__ == "__main__":
    main()
