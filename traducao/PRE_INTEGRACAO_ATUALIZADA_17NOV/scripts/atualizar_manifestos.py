#!/usr/bin/env python3
"""Pré-integração — CÓPIAS ATUALIZADAS (17/11, depois das aprovações finais do Mike: "Pegou!" final e "LOVE" EN original).
Só LÊ os arquivos oficiais de traducao/PRE_INTEGRACAO_17NOV/ (não os altera) e grava nesta pasta:
  MANIFESTO_IMAGENS_ESCOLHIDAS.tsv  — 503 linhas oficiais com: 119 CUT_ORN → "Pegou!" FINAL; ícones ORN153/154 → 14 px;
                                      + 2 linhas novas ORN118 (EN original); + 1 linha informativa CUT_ORN47 (oficial preservada)
  DIVERGENCIAS_IMAGENS.tsv          — só o que continua aberto (9 provisórias) + a exceção CUT_ORN47 registrada
  DIVERGENCIAS_RESOLVIDAS_17NOV.tsv — as 116 resolvidas (114 + 2 emblemas) com o arquivo final
  MATRIZ_TESTES.tsv                 — linha do "Pegou!" atualizada com o teste no PPSSPP
  python3 atualizar_manifestos.py
"""
import csv, hashlib, json
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
OFI = ROOT / "traducao/PRE_INTEGRACAO_17NOV"
E = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
PV = ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV"
FIN = PV / "final/candidatas"; AJ = PV / "ajuste_final"
APROV = "ESCOLHIDA (Mike, 17/11): 'Pegou!' FINAL = v12 + descendente do g 60 % + escala vertical ×1,077 — propagado com o gerador congelado"


def sha(p, alg="sha256"):
    return hashlib.new(alg, Path(p).read_bytes()).hexdigest()


def rel(p):
    p = Path(p)
    return str(p.relative_to(E)) if p.is_relative_to(E) else str(p.relative_to(ROOT))


def main():
    val = {}
    for d in "12":
        for r in csv.DictReader(open(FIN / f"VALIDACAO_D{d}.tsv", encoding="utf-8"), delimiter="\t"):
            val[(d, r["recurso"])] = r
    med = {d: json.load(open(FIN / f"medidas_d{d}.json")) for d in "12"}
    testes = {(r["disco"], r["recurso"]): r["resultado"]
              for r in csv.DictReader(open(PV / "final/TESTES_PPSSPP_FINAL.tsv", encoding="utf-8"), delimiter="\t")}
    exc = json.load(open(FIN / "excecoes/CUT_ORN47/EXCECAO_CUT_ORN47.json"))
    man = list(csv.DictReader(open(OFI / "MANIFESTO_IMAGENS_ESCOLHIDAS.tsv", encoding="utf-8"), delimiter="\t"))
    campos = list(man[0])
    novo, n_cut, n_icone = [], 0, 0
    for r in man:
        r = dict(r); d, rec = r["disco"], r["recurso"]
        if rec.startswith("CUT_ORN") and (d, rec) in val:
            v = val[(d, rec)]; k = int(rec[7:-4]); m = med[d][str(k)]
            arq = ROOT / v["arquivo"]
            r.update(candidata_escolhida=rel(arq), caminho_completo=str(arq), md5=sha(arq, "md5"), sha256=sha(arq))
            extra = ""
            if d == "2" and k in (153, 154):
                extra = " + emblema LUTAR/DEFENDER com texto de 14 px (= kana JP; aprovado 17/11)"
            elif d == "2" and k == 118:
                extra = " + cartão EN ORIGINAL 'LOVE' (decisão definitiva 17/11)"
            r["aprovacao_visual"] = APROV + extra
            r["ppsspp"] = testes.get((d, rec), "conferido SÓ NA TEXTURA (não visto no jogo)")
            pos = f"X {m['X']} Y {m['Y']}" + (" (topo no topo do 'Get!', correção aprovada 17/11)" if "topo no topo" in m.get("regra_posicao", "") else "")
            r["observacao"] = f"'Pegou!' final · {pos} · validação {v['resultado']}" + (f" ({v['notas']})" if v["notas"] else "") + " · ciclo GIM 0 px"
            n_cut += 1
        elif d == "2" and rec in ("image_ornament/ORN153.gim", "image_main/ORN153.gim", "image_ornament/ORN154.gim", "image_main/ORN154.gim"):
            k = rec[-7:-4]; tipo = "ornament" if "ornament" in rec else "main"
            arq = AJ / f"emblema/d2_ORN{k}_{tipo}_14px.png"
            r.update(candidata_escolhida=rel(arq), caminho_completo=str(arq), md5=sha(arq, "md5"), sha256=sha(arq),
                     aprovacao_visual="ESCOLHIDA (Mike, 17/11): LUTAR/DEFENDER com 14 px (altura do kana JP), mesma fonte e acabamento",
                     ppsspp="conferido SÓ NA TEXTURA nesta versão (a v2 de 16 px foi vista no jogo em R15d)",
                     observacao="texto 14 px em y 57–70 (faixa do kana); ciclo GIM 0 px; base do CUT_ORN" + k)
            n_icone += 1
        novo.append(r)
    for rec, tipo in (("image_ornament/ORN118.gim", "ornament"), ("image_main/ORN118.gim", "main")):
        arq = AJ / f"orn118/d2_ORN118_{tipo}_EN_original.png"
        o = {c: "" for c in campos}
        o.update(disco="2", recurso=rec, grupo="L2. emblema LOVE (EN original)", original_jp=rec, candidata_escolhida=rel(arq),
                 caminho_completo=str(arq), md5=sha(arq, "md5"), sha256=sha(arq),
                 aprovacao_visual="ESCOLHIDA DEFINITIVA (Mike, 17/11): versão INGLESA ORIGINAL ('LOVE'), sem alteração",
                 ppsspp="conferido SÓ NA TEXTURA (= textura do RES.DAT EN, 0 px de diferença)",
                 destino_integracao=f"RES.DAT: todas as entradas '{rec}', codificadas no formato da textura JP (P8) — sobreposição pós-build",
                 observacao="antes: 'mantido em JP' (inventário); decisão de 17/11; 'AMOR' e 'LOVE' com inclinação JP REJEITADOS")
        novo.append(o)
    o = {c: "" for c in campos}
    o.update(disco="1", recurso="CUT_ORN47.gim", grupo="H. cut-ins 'Pegou!' — EXCEÇÃO", original_jp="image_cutin/CUT_ORN47.gim",
             candidata_escolhida="build/imagens/pt_ui/CUT_ORN47.gim.png (OFICIAL, edição do Mike; já na entrega do Disco 1)",
             caminho_completo=str(ROOT / "build/imagens/pt_ui/CUT_ORN47.gim.png"), md5=exc["oficial_md5"],
             sha256=sha(ROOT / "build/imagens/pt_ui/CUT_ORN47.gim.png"),
             aprovacao_visual="APROVADO PELO MIKE (25/10) — edição manual PRESERVADA (regra de 17/11: conflito → manter a edição)",
             ppsspp="na entrega do Disco 1", destino_integracao="NENHUMA TROCA",
             observacao=f"conflito: o 'Pegou!' final alteraria {exc['pixels_marcados_que_a_v12_alteraria']}/{exc['pixels_marcados_mike']} px editados "
                        f"e cobriria +{exc['arte_jp_coberta_a_mais_px']} px da arte; candidata isolada (não usar): {rel(FIN / 'excecoes/CUT_ORN47/CUT_ORN47_v12_candidata.png')}")
    novo.append(o)
    with open(OUT / "MANIFESTO_IMAGENS_ESCOLHIDAS.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(novo)
    # ---------------- divergências
    div = list(csv.DictReader(open(OFI / "DIVERGENCIAS_IMAGENS.tsv", encoding="utf-8"), delimiter="\t"))
    dcampos = list(div[0])
    abertas = [r for r in div if r["divergencia"] not in ("Pegou! v12 não propagado", "emblema com 'Pegou!' v4")]
    resolvidas = [r for r in div if r not in abertas]
    abertas.append(dict(disco="1", recurso="CUT_ORN47.gim", divergencia="EXCEÇÃO registrada: edição manual × 'Pegou!' final (conflito)",
                        candidata_atual="build/imagens/pt_ui/CUT_ORN47.gim.png (oficial)",
                        decisao_necessaria="nenhuma — regra do Mike (17/11): manter a edição manual; candidata final só isolada"))
    with open(OUT / "DIVERGENCIAS_IMAGENS.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=dcampos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(abertas)
    with open(OUT / "DIVERGENCIAS_RESOLVIDAS_17NOV.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["disco", "recurso", "divergencia_anterior", "resolucao", "arquivo_final", "sha256"])
        for r in resolvidas:
            p = ROOT / val[(r["disco"], r["recurso"])]["arquivo"]
            w.writerow([r["disco"], r["recurso"], r["divergencia"], "Pegou! final propagado (aprovação do Mike 17/11)", rel(p), sha(p)])
    # ---------------- matriz de testes
    mt = list(csv.DictReader(open(OFI / "MATRIZ_TESTES.tsv", encoding="utf-8"), delimiter="\t"))
    vistos = sorted(r for (d, r), t in testes.items() if t.startswith("VISTO"))
    for r in mt:
        if r["area"] == "Pegou!":
            r["o_que"] = "cut-ins CUT_ORN: 'Pegou!' FINAL nos 119 (D1 63 + D2 56); CUT_ORN47 = oficial"
            r["estado_atual"] = f"PARCIAL: vistos no jogo {len(vistos)} ({', '.join(vistos)}); os outros {119 - len(vistos)} só na textura (ciclo GIM 0 px)"
            r["evidencia"] = "PROPAGACAO_PEGOU_V12_17NOV/final/TESTES_PPSSPP_FINAL.tsv"
            r["teste_necessario_na_iso_consolidada"] = "1 Record por disco na ISO consolidada (já feito na amostragem: repetir na consolidada)"
    with open(OUT / "MATRIZ_TESTES.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(mt[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(mt)
    print(f"manifesto: {len(man)} oficiais → {len(novo)} linhas; CUT_ORN atualizados {n_cut}; ícones do emblema {n_icone}; +2 ORN118; +1 CUT_ORN47")
    print(f"divergências: abertas {len(abertas)} (eram {len(div)}); resolvidas {len(resolvidas)}")


if __name__ == "__main__":
    main()
