#!/usr/bin/env python3
"""Pré-integração 17/11 — MANIFESTO CONSOLIDADO DAS IMAGENS ESCOLHIDAS (só leitura; nenhuma imagem é gerada ou alterada).
Base: ETAPA_GRAFICA_CONJUNTA_13NOV/MANIFESTO_CANDIDATAS.tsv (499 candidatas de 13–15/11) + as escolhas POSTERIORES
registradas em RETOMADA_CORRECOES_15NOV/LEIA-ME.md (16–17/11), que substituem a candidata do manifesto do mesmo recurso.
A versão vem do REGISTRO de escolha, não do maior número (ex.: bd_tmenu v3 e não v4; bd_blno v4 — o v5 é a v19 recusada;
"Pegou!" v12 e não v13).
Saídas (na pasta da pré-integração):
  MANIFESTO_IMAGENS_ESCOLHIDAS.tsv  uma linha por (disco, recurso): original JP, candidata, caminho, md5, sha256,
                                     aprovação visual, PPSSPP, destino na integração, observação
  DIVERGENCIAS_IMAGENS.tsv          o que exige decisão do Mike (ambiguidade, candidata incompleta)
  python3 manifesto_imagens.py"""
import csv, hashlib, re, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); EG = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"; R = "RETOMADA_CORRECOES_15NOV"
OUT = Path(__file__).resolve().parent.parent

# (disco, recurso) → (candidata relativa a EG, registro da escolha, PPSSPP da versão escolhida)
ESC = {
    ("1", "os_icon.gim"): (f"{R}/recursos/d1_os_icon_v6.png", "ESCOLHIDA (17/11): ESCOLHA/USAR? v6 + USOU!! v4 (edição do Mike); v5 rejeitada", "não testado (v6); v2 testada no D2 (L6b)"),
    ("2", "os_icon.gim"): (f"{R}/recursos/d2_os_icon_v6.png", "ESCOLHIDA (17/11): ESCOLHA/USAR? v6 + USOU!! v4 (edição do Mike); v5 rejeitada", "não testado (v6); v2 testada no D2 (L6b)"),
    ("1", "bd_tmenu.gim"): (f"{R}/recursos/d1_bd_tmenu_v3.png", "ESCOLHIDA (16/11): v3 (não a v4); cópia congelada _intermediarias/tmenu_ESCOLHIDA_v3", "não testável (minijogo do D1 sem acesso)"),
    ("2", "bd_tmenu.gim"): (f"{R}/recursos/d2_bd_tmenu_v3.png", "ESCOLHIDA (16/11): v3 (não a v4); cópia congelada _intermediarias/tmenu_ESCOLHIDA_v3", "VISTO (X6)"),
    ("1", "bd_pmenu.gim"): (f"{R}/recursos/d1_bd_pmenu_v3.png", "ESCOLHIDA (16/11): v3 final; Personagens aprovado; cópia congelada _intermediarias/pmenu_ESCOLHIDA_v3", "não testável (minijogo do D1 sem acesso)"),
    ("2", "bd_pmenu.gim"): (f"{R}/recursos/d2_bd_pmenu_v3.png", "ESCOLHIDA (16/11): v3 final; Personagens aprovado; cópia congelada _intermediarias/pmenu_ESCOLHIDA_v3", "VISTO em parte (X10/X11: pausa; Próximo/Repetir só na textura)"),
    ("2", "et_icon.gim.gz"): (f"{R}/recursos/d2_et_icon_v5.png", "ESCOLHIDA (encerramento 17/11): v5", "VISTO (X3b)"),
    ("2", "et_icon2.gim.gz"): (f"{R}/recursos/d2_et_icon2_v5.png", "ESCOLHIDA (encerramento 17/11): v5", "não alcançado (7º ícone) — só textura"),
    ("1", "bd_gbg.gim"): (f"{R}/recursos/d1_bd_gbg_v16.png", "ESCOLHIDA (encerramento 17/11): v16", "simulação = captura no minijogo do D2 (H30); D1 sem acesso"),
    ("1", "bd_zano.gim"): (f"{R}/recursos/d1_bd_zano_v14.png", "ESCOLHIDA (encerramento 17/11): vidas v14", "simulação = captura (H30); D1 sem acesso"),
    ("2", "bd_gbg.gim"): (f"{R}/recursos/d2_bd_gbg_v5.png", "ESCOLHIDA (encerramento 17/11): v5", "VISTO (H32/H33)"),
    ("2", "bd_sbg.gim"): (f"{R}/recursos/d2_bd_sbg_v5.png", "ESCOLHIDA (encerramento 17/11): v5 (= bd_gbg)", "VISTO (H32/H33)"),
    ("2", "bd_zano.gim"): (f"{R}/recursos/d2_bd_zano_v2.png", "ESCOLHIDA (encerramento 17/11): vidas v2", "VISTO (H33)"),
    ("2", "CG312A.gim"): (f"{R}/recursos/d2_CG312A_v10.png", "ESCOLHIDA (17/11): v10 (v9 rejeitada; v8 base aprovada)", "não alcançado (rota do Daisuke) — só textura"),
}
NOVOS = [  # recursos escolhidos que NÃO estão no manifesto de 13–15/11
    ("1", "bd_blno.gim", "F. minijogo", f"{R}/recursos/d1_bd_blno_v4.png", "ESCOLHIDA (encerramento 17/11): contador azul v18 = arquivo bd_blno_v4 (o v5 é a v19 RECUSADA)", "VISTO (H30, minijogo do D2 com a textura do D1)", "+ patch envpsp.dat do contador (ver PATCHES_BINARIOS.tsv)"),
    ("2", "bd_blno.gim", "F. minijogo", f"{R}/recursos/d2_bd_blno_v1.png", "ESCOLHIDA (encerramento 17/11): v1", "VISTO (H32/H33)", "+ patch envpsp.dat do D2 (ver PATCHES_BINARIOS.tsv)"),
    ("1", "sg_title_select.gim.gz", "K. menu principal", f"{R}/recursos/d1_sg_title_select_v6.png", "ESCOLHIDA (17/11): menu principal v6 (6 opções; inclinação pelas linhas do Mike; kerning v4/v5)", "VISTO (T5b: 6 opções, estados normal/selecionado)", ""),
    ("2", "sg_title_select.gim.gz", "K. menu principal", f"{R}/recursos/d2_sg_title_select_v6.png", "ESCOLHIDA (17/11): menu principal v6", "VISTO (T5b; Continuar só desativado)", ""),
]
PEGOU_V12 = EG / f"{R}/_intermediarias/pegou_ESCOLHIDA_v12_atual"
PROVISORIAS = {  # alternativas guardadas sem escolha explícita posterior (ALTERNATIVAS_PARA_ESCOLHA.md)
    ("2", "bd_mstart.gim"): "#1 letreiros de missão D2: v5 provisória (v3/v4/v2 guardadas)",
    ("2", "bd_mclear.gim"): "#1", ("2", "bd_mlost.gim"): "#1", ("2", "bd_mcomp.gim"): "#1",
    ("1", "bd_mstart.gim"): "#14 letreiros de missão D1: v1 provisória (PT da entrega guardado)",
    ("1", "bd_mclear.gim"): "#14", ("1", "bd_mlost.gim"): "#14", ("1", "bd_mcomp.gim"): "#14",
    ("1 e 2", "FONTE.PGF (glifo Á)"): "#10 acento do Á deslocado 2 px provisório (3 px guardado)",
}


def hashes(p):
    b = p.read_bytes(); return hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()


def main():
    man = list(csv.DictReader(open(EG / "MANIFESTO_CANDIDATAS.tsv", encoding="utf-8"), delimiter="\t"))
    inv = {}
    for r in csv.DictReader(open(EG / "INVENTARIO_FINAL.tsv", encoding="utf-8"), delimiter="\t"):
        inv.setdefault((r["disco"], r["recurso"]), r["caminho_exemplo"])
    linhas, div = [], []
    vistos = set()
    for r in man:
        d, rec = r["disco"], r["recurso"]; vistos.add((d, rec))
        cand, aprov, pp, obs = r["candidata"], "APROVAÇÃO GERAL DO MIKE (17/11: 'todas as pendências visuais resolvidas e aprovadas'); sem registro individual", r["ppsspp"], ""
        if (d, rec) in ESC:
            antiga = cand
            cand, aprov, pp = ESC[(d, rec)]
            obs = f"substitui a candidata do manifesto de 13–15/11 ({antiga})"
        if rec.startswith("CUT_ORN") and r["grupo"].startswith("H."):
            m = re.match(r"CUT_ORN(\d+)", rec); n = m.group(1)
            amostra = PEGOU_V12 / ("D1" if d == "1" else "D2") / f"CUT_ORN{n}.png"
            if amostra.exists():
                cand = str(amostra.relative_to(EG)); aprov = "ESCOLHIDA (16/11): 'Pegou!' v12 atual — amostra da escolha"; obs = "cópia congelada"
            else:
                aprov = "DESENHO ESCOLHIDO = v12 (16/11), MAS ESTE CUT-IN SÓ EXISTE NA v4"
                obs = "PENDENTE: propagar o desenho-mestre v12 (scripts/pegou_v12.py) — exige autorização (gera imagem nova)"
                div.append((d, rec, "Pegou! v12 não propagado", cand, "propagar a v12 aos cut-ins (114 sem a v12) ou manter a v4 — decisão do Mike"))
        if r["grupo"].startswith("L.") and rec.startswith("CUT_ORN"):
            obs = (obs + "; " if obs else "") + "emblema v2 com o 'Pegou!' da v4 — verificar com a v12"
            div.append((d, rec, "emblema com 'Pegou!' v4", cand, "decidir junto com a propagação da v12"))
        if (d, rec) in PROVISORIAS:
            aprov = "CANDIDATA PROVISÓRIA (1ª opção; " + PROVISORIAS[(d, rec)] + ")"
            div.append((d, rec, "alternativa guardada sem escolha explícita", cand, PROVISORIAS[(d, rec)]))
        linhas.append(dict(disco=d, recurso=rec, grupo=r["grupo"], original_jp=inv.get((d, rec), inv.get(("1" if d == "1 e 2" else d, rec), "")),
                           candidata_escolhida=cand, aprovacao_visual=aprov, ppsspp=pp, observacao=obs))
    for d, rec, g, cand, aprov, pp, obs in NOVOS:
        linhas.append(dict(disco=d, recurso=rec, grupo=g, original_jp=inv.get((d, rec), "image_title/sg_title_select.gim.gz" if "title" in rec else ""),
                           candidata_escolhida=cand, aprovacao_visual=aprov, ppsspp=pp, observacao=obs))
    falta = 0
    for L in linhas:
        p = EG / L["candidata_escolhida"]
        L["caminho_completo"] = str(p)
        if p.exists():
            L["md5"], L["sha256"] = hashes(p)
        else:
            L["md5"] = L["sha256"] = "ARQUIVO AUSENTE"; falta += 1
            div.append((L["disco"], L["recurso"], "arquivo ausente", L["candidata_escolhida"], "localizar"))
        L["destino_integracao"] = ("FONTE.PGF (font.pgf do disco)" if "PGF" in L["recurso"] else
                                   f"RES.DAT: todas as entradas '{L['recurso']}' (global + cópias por cena), codificadas no formato da textura JP (P8) — sobreposição pós-build, como iso_teste_texturas.py")
    campos = ["disco", "recurso", "grupo", "original_jp", "candidata_escolhida", "caminho_completo", "md5", "sha256", "aprovacao_visual", "ppsspp", "destino_integracao", "observacao"]
    with open(OUT / "MANIFESTO_IMAGENS_ESCOLHIDAS.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(linhas)
    with open(OUT / "DIVERGENCIAS_IMAGENS.tsv", "w", encoding="utf-8") as fh:
        fh.write("disco\trecurso\tdivergencia\tcandidata_atual\tdecisao_necessaria\n")
        for x in div: fh.write("\t".join(x) + "\n")
    from collections import Counter
    print(f"{len(linhas)} linhas; arquivos ausentes {falta}; divergências {len(div)}")
    print(Counter(L['aprovacao_visual'].split(':')[0].split('(')[0].strip() for L in linhas))
    print(Counter(x[2] for x in div))


if __name__ == "__main__":
    main()
