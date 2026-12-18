#!/usr/bin/env python3
"""Propagação "Pegou!" v12 — CÓPIA ISOLADA do manifesto de pré-integração + lista completa dos CUT_ORN (só leitura do oficial).
  * LISTA_CUT_ORN_COMPLETA.tsv — os 120 CUT_ORN dos dois discos (64 + 56): disco, recurso, textura, entradas no RES.DAT,
    função, versão anterior, situação na v12, candidata, hashes, validação, PPSSPP;
  * MANIFESTO_IMAGENS_ESCOLHIDAS_v12.tsv — = traducao/PRE_INTEGRACAO_17NOV/MANIFESTO_IMAGENS_ESCOLHIDAS.tsv (NÃO alterado) com as
    linhas CUT_ORN dos grupos H e L apontando para a v12 + 1 linha informativa da exceção CUT_ORN47 (oficial preservada);
  * RESUMO_CONTAGENS.tsv.
Testes no jogo: lidos de validacao/TESTES_PPSSPP_V12.tsv (recurso → resultado); o que não está lá = só textura.
  python3 manifesto_v12.py
"""
import csv, hashlib, json
from collections import Counter
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"; RC = E / "RETOMADA_CORRECOES_15NOV"
OFICIAL = ROOT / "traducao/PRE_INTEGRACAO_17NOV/MANIFESTO_IMAGENS_ESCOLHIDAS.tsv"
AMOSTRAS = {"CUT_ORN05.gim", "CUT_ORN10.gim", "CUT_ORN113.gim"}


def sha(p, alg="sha256"):
    return hashlib.new(alg, Path(p).read_bytes()).hexdigest()


def main():
    val = {}
    for d in "12":
        for r in csv.DictReader(open(PG / f"validacao/VALIDACAO_D{d}.tsv", encoding="utf-8"), delimiter="\t"):
            val[(d, r["recurso"])] = r
    med = {d: json.load(open(PG / f"candidatas/medidas_d{d}.json")) for d in "12"}
    testes = {}
    tp = PG / "validacao/TESTES_PPSSPP_V12.tsv"
    if tp.exists():
        for r in csv.DictReader(open(tp, encoding="utf-8"), delimiter="\t"):
            testes[(r["disco"], r["recurso"])] = r["resultado"]
    exc = json.load(open(PG / "candidatas/excecoes/CUT_ORN47/EXCECAO_CUT_ORN47.json"))
    oficial = list(csv.DictReader(open(OFICIAL, encoding="utf-8"), delimiter="\t"))
    campos = list(oficial[0].keys())
    por_chave = {(r["disco"], r["recurso"]): r for r in oficial}
    # ---------------- lista completa
    lista = []
    for d in "12":
        for k, m in med[d].items():
            k = int(k)
            rec = f"CUT_ORN{k:02d}.gim" if d == "1" else f"CUT_ORN{k}.gim"
            v = val[(d, rec)]
            arq = ROOT / v["arquivo"]
            if d == "2" and k in (153, 154):
                func = f"cut-in 'Pegou!' do Record {k} com o emblema de comando de RPG ({'たたかう → LUTAR' if k == 153 else 'ぼうぎょ → DEFENDER'})"
                ant = f"emblema v2 com 'Pegou!' v4 ({RC.relative_to(ROOT)}/recursos/emblema/d2_CUT_ORN{k}_v2.png)"
            elif d == "2" and k in (100, 101):
                func = f"cut-in 'Pegou!' do Record {k} (ícone PT {'Sim' if k == 100 else 'Não'})"
                ant = "v4"
            elif d == "2" and k == 155:
                func = "cut-in 'Pegou!' do Record 155 (janela ひっさつわざ — mantida JP por decisão; só o 'Get!' muda)"
                ant = "v4"
            else:
                func = f"cut-in 'Pegou!' (obtenção da palavra-chave O.R.E., Record {k})"
                ant = "v4"
            if d == "1" and k == 47:
                sit = "EXCEÇÃO — OFICIAL PRESERVADA (edição do Mike 25/10); v12 só candidata isolada (conflito: altera 137 dos 138 px editados)"
                ant = "OFICIAL (fonte condensada + edição pixel a pixel do Mike; na entrega do Disco 1)"
            elif rec in AMOSTRAS and d == ("1" if k < 100 else "2"):
                sit = "AMOSTRA v12 ESCOLHIDA (16/11) — reproduzida byte a byte (sem alteração)"
                ant = "v12 (cópia congelada)"
            else:
                sit = "PROPAGADO v12 (17/11, candidata isolada)"
            jogo = testes.get((d, rec), "não visto no jogo — conferido só na textura")
            lista.append(dict(disco=d, recurso=rec, textura_jp=f"image_cutin/{rec}", entradas_res=v["entradas_res"], funcao=func,
                              anterior=ant, situacao=sit, posicao=f"X {m['X']} Y {m['Y']} ({m['regra_posicao']}, ajuste {m['escolhido']:+d})",
                              candidata=v["arquivo"], md5=v["md5"], sha256=v["sha256"], validacao=v["resultado"] + (f" — {v['notas']}" if v["notas"] else ""),
                              ppsspp=jogo))
    with open(PG / "LISTA_CUT_ORN_COMPLETA.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(lista[0]), delimiter="\t"); w.writeheader(); w.writerows(lista)
    # ---------------- cópia do manifesto
    novo, trocadas = [], 0
    for r in oficial:
        r = dict(r)
        chave = (r["disco"], r["recurso"])
        if r["recurso"].startswith("CUT_ORN") and chave in val:
            v = val[chave]; L = next(x for x in lista if (x["disco"], x["recurso"]) == chave)
            if r["recurso"] in AMOSTRAS:
                r["observacao"] = (r["observacao"] + "; " if r["observacao"] else "") + \
                    f"17/11: a propagação reproduziu este arquivo byte a byte ({v['arquivo']}); validação {v['resultado']}"
            else:
                arq = ROOT / v["arquivo"]
                r["candidata_escolhida"] = str(arq.relative_to(E)) if arq.is_relative_to(E) else v["arquivo"]
                r["caminho_completo"] = str(arq)
                r["md5"], r["sha256"] = sha(arq, "md5"), sha(arq)
                assert r["md5"] == v["md5"]
                r["aprovacao_visual"] = ("DESENHO ESCOLHIDO = v12 (Mike, 16/11); PROPAGADO 17/11 com o gerador congelado (camada da letra "
                                         "idêntica à das amostras) — aguarda a avaliação do Mike")
                r["observacao"] = (f"v12 · {L['posicao']} · validação {v['resultado']}" + (f" ({v['notas']})" if v["notas"] else "") +
                                   f" · anterior: {v['anterior']}")
                trocadas += 1
            r["ppsspp"] = L["ppsspp"] if L["ppsspp"].startswith("VISTO") else (r["ppsspp"] + " | v12: " + L["ppsspp"])
        novo.append(r)
    o47 = {c: "" for c in campos}
    o47.update(disco="1", recurso="CUT_ORN47.gim", grupo="H. cut-ins 'Pegou!' — EXCEÇÃO (informativa)", original_jp="image_cutin/CUT_ORN47.gim",
               candidata_escolhida="build/imagens/pt_ui/CUT_ORN47.gim.png (OFICIAL, já na entrega do Disco 1)",
               caminho_completo=str(ROOT / "build/imagens/pt_ui/CUT_ORN47.gim.png"), md5=exc["oficial_md5"],
               sha256=sha(ROOT / "build/imagens/pt_ui/CUT_ORN47.gim.png"),
               aprovacao_visual="APROVADO PELO MIKE (25/10): edição pixel a pixel (miolos abertos, 138 px) — PRESERVADO",
               ppsspp="na entrega do Disco 1", destino_integracao="NENHUMA TROCA (a entrega e a candidata do Disco 1 já têm esta textura)",
               observacao=(f"v12 só como candidata isolada: {exc['candidata']} (md5 {exc['candidata_md5']}); conflito: a v12 altera "
                           f"{exc['pixels_marcados_que_a_v12_alteraria']} dos {exc['pixels_marcados_mike']} px editados pelo Mike e cobre "
                           f"+{exc['arte_jp_coberta_a_mais_px']} px da arte JP — decisão do Mike"))
    novo.append(o47)
    with open(PG / "MANIFESTO_IMAGENS_ESCOLHIDAS_v12.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(novo)
    # ---------------- contagens
    c = Counter((x["disco"], x["situacao"].split(" —")[0].split(" (")[0]) for x in lista)
    jogo = Counter((x["disco"], x["ppsspp"].startswith("VISTO")) for x in lista)
    res = [("total CUT_ORN", "1", sum(1 for x in lista if x["disco"] == "1")), ("total CUT_ORN", "2", sum(1 for x in lista if x["disco"] == "2"))]
    for (d, s), n in sorted(c.items()):
        res.append((s, d, n))
    for (d, vis), n in sorted(jogo.items()):
        res.append(("visto no PPSSPP" if vis else "só textura", d, n))
    res.append(("linhas do manifesto oficial", "—", len(oficial)))
    res.append(("linhas da cópia v12", "—", len(novo)))
    res.append(("linhas CUT_ORN trocadas para a v12 na cópia", "—", trocadas))
    with open(PG / "RESUMO_CONTAGENS.tsv", "w", encoding="utf-8") as fh:
        fh.write("item\tdisco\tquantidade\n")
        for a, d, n in res:
            fh.write(f"{a}\t{d}\t{n}\n")
    for a, d, n in res:
        print(f"{a:<55} D{d}: {n}")


if __name__ == "__main__":
    main()
