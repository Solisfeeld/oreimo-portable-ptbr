#!/usr/bin/env python3
"""Auditoria JP × EN × PT-BR (17/11) — PASSO 3: estado PT-BR de cada textura em que o EN difere de verdade do JP.
Os dois discos são construídos sobre o RES.DAT JAPONÊS (--base-jp): textura sem substituta PT aparece em JAPONÊS no jogo.
Fontes de PT (nesta ordem):
  1. manifesto ATUALIZADO das imagens escolhidas (traducao/PRE_INTEGRACAO_ATUALIZADA_17NOV/MANIFESTO_IMAGENS_ESCOLHIDAS.tsv);
  2. imagens que o construtor oficial já aplica: build/imagens/tukkomi/pt (balões), build/imagens/pt_ui (D1; no D2 só onde o JP
     do D2 é idêntico ao do D1 — regra de imagens_pt._so_identicas) e build/imagens/disco2/pt_ui (D2);
  3. listas de preservação intencional (RECURSOS_AINDA_EM_JAPONES.tsv, INVENTARIO_FINAL.tsv) e decisões registradas.
Classe proposta (revisão visual depois, na folha): RESOLVIDO · PRESERVADO (decisão registrada) · CONFIRMAR (preservado só por
analogia / decisão não explícita) · PENDENTE (EN mudou, PT não tem nada e não há decisão) · SEM_TEXTO (diferença não textual — só
depois de ver a imagem).
  python3 classificar.py   → dados/estado_d{1,2}.tsv
"""
import csv, json, re
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"


def chaves_manifesto():
    m = {}
    for r in csv.DictReader(open(ROOT / "traducao/PRE_INTEGRACAO_ATUALIZADA_17NOV/MANIFESTO_IMAGENS_ESCOLHIDAS.tsv", encoding="utf-8"), delimiter="\t"):
        discos = ["1", "2"] if r["disco"] == "1 e 2" else [r["disco"]]
        for k in r["recurso"].split(" / "):
            k = re.sub(r" \(.*\)$", "", k.strip())
            for d in discos:
                m[(d, k)] = r
    return m


def casa(chaves, d, caminho):
    partes = caminho.split("/")
    for k in (f"{partes[0]}/{partes[-1]}", partes[-1]):
        if (d, k) in chaves:
            return k
    return None


def oficiais():
    tk = {p.stem + ".gim" for p in (ROOT / "build/imagens/tukkomi/pt").glob("*.png")}
    ui1 = {p.name[:-4].replace("@", "/") for p in (ROOT / "build/imagens/pt_ui").glob("*.png")}
    ui2 = {p.name[:-4].replace("@", "/") for p in (ROOT / "build/imagens/disco2/pt_ui").glob("*.png")}
    return tk, ui1, ui2


def preservados():
    out = {}
    for r in csv.DictReader(open(E / "RECURSOS_AINDA_EM_JAPONES.tsv", encoding="utf-8"), delimiter="\t"):
        out[(r["disco"], r["recurso"])] = ("RECURSOS_AINDA_EM_JAPONES", r["motivo"] + " → " + r.get("alternativa_ou_proximo_passo", ""))
    for r in csv.DictReader(open(E / "INVENTARIO_FINAL.tsv", encoding="utf-8"), delimiter="\t"):
        s = r["situacao_ao_fim_da_etapa"]
        if "JAPON" in s.upper() or "PRESERV" in s.upper() or "SEM TEXTO" in s.upper():
            out.setdefault((r["disco"], r["recurso"]), ("INVENTARIO_FINAL", s + " — " + r["tratamento_ou_motivo"][:160]))
    return out


def main():
    man = chaves_manifesto(); tk, ui1, ui2 = oficiais(); pres = preservados()
    t1 = json.load(open(OUT / "dados/texturas_d1.json"))
    jp1 = {}
    for e in t1["jp"]:
        jp1.setdefault(e["nome"], set()).add(e["px"])
    for d in ("1", "2"):
        tjp = json.load(open(OUT / f"dados/texturas_d{d}.json"))["jp"]
        jpd = {}
        for e in tjp:
            jpd.setdefault(e["nome"], set()).add(e["px"])
        linhas = []
        for r in csv.DictReader(open(OUT / f"dados/pares_d{d}.tsv", encoding="utf-8"), delimiter="\t"):
            if r["classe"] in ("IGUAL", "RUIDO"):
                continue
            cam = r["caminho_exemplo"]; partes = cam.split("/"); nome = partes[-1]; q = f"{partes[0]}/{nome}"
            fonte, det = "", ""
            k = casa(man, d, cam)
            if k:
                mr = man[(d, k)]
                fonte, det = "manifesto", f"{mr['grupo']} · {mr['candidata_escolhida'][:90]} · {mr['aprovacao_visual'][:80]}"
            else:
                of = None
                if nome in tk:
                    of = "tukkomi (balão)"
                elif d == "1" and (q in ui1 or nome in ui1):
                    of = "pt_ui D1"
                elif d == "2" and (q in ui2 or nome in ui2):
                    of = "pt_ui D2"
                elif d == "2" and (q in ui1 or nome in ui1) and jpd.get(nome, {None}) <= jp1.get(nome, set()):
                    of = "pt_ui D1 (JP idêntico no D2)"
                if of:
                    fonte, det = "construtor oficial", of
            p = None
            for kk in ((d, q), (d, nome), ("1 e 2", nome)):
                if kk in pres:
                    p = pres[kk]; break
            if fonte:
                classe = "RESOLVIDO"
            elif p:
                classe = "CONFIRMAR" if ("CONFIRMAR" in p[1].upper() or "ANALOGIA" in p[1].upper() or "SE O MIKE DECIDIR" in p[1].upper()) else "PRESERVADO"
            else:
                classe = "VER"                                       # sem PT e sem decisão → revisão visual obrigatória
            linhas.append(dict(disco=d, chave=q, nome=nome, dif_jp_en=r["classe"], px_fortes=r.get("px_fortes", ""), caixa=r.get("caixa", ""),
                               n_caminhos=r["n_caminhos"], w=r["w"], h=r["h"], pt_fonte=fonte, pt_detalhe=det,
                               preservacao=(p[0] + ": " + p[1][:200]) if p else "", classe_proposta=classe,
                               png_jp=r["png_jp"], png_en=r["png_en"], caminho_exemplo=cam))
        with open(OUT / f"dados/estado_d{d}.tsv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(linhas[0]), delimiter="\t"); w.writeheader(); w.writerows(linhas)
        from collections import Counter
        print(f"D{d}: {len(linhas)} texturas com diferença real JP×EN →", Counter(l["classe_proposta"] for l in linhas))
        print("   VER/CONFIRMAR:", sorted({l["chave"] for l in linhas if l["classe_proposta"] in ("VER", "CONFIRMAR")}))


if __name__ == "__main__":
    main()
