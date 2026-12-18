#!/usr/bin/env python3
"""Monta OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip (22/11) a partir da auditoria e das candidatas JÁ existentes (sem nova varredura).
Categorias: A sem tradução/decisão · B precisa correção · C candidatas prontas · D formalização · E manter original.
Só PNGs pequenos (originais JP/EN e candidatas) + folhas comparativas; nada de ISO/RES.DAT. Saída: PF/OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip"""
import csv, io, shutil, sys, zipfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("/home/mike/Documentos/Oreimo"); T = ROOT / "traducao"; IF = T / "IMAGENS_FINAIS_AUDITORIA_17NOV"; AG = T / "AUDITORIA_GRAFICA_COMPLETA_21NOV"
PF = T / "PREPARACAO_FINAL_21NOV"; PX = AG / "dados/png"; FO = IF / "folhas"; CA = IF / "candidatas"
STG = Path("/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/OREIMO_PENDENCIAS_GRAFICAS_22NOV")
REC = {d: list(csv.DictReader(open(AG / f"dados/recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t")) for d in "12"}
F14 = {r["caminho"]: r["px"] for r in csv.DictReader(open(AG / "dados/ocorrencias_pt_f14_d2.tsv", encoding="utf-8"), delimiter="\t")}


def orig(d, fim):
    r = [x for x in REC[d] if x["chave"].endswith(fim)]
    if not r:
        return []
    out = [(f"JP_{Path(fim).stem}.png", PX / f"{r[0]['px_jp']}.png")]
    if r[0]["px_en"] and r[0]["px_en"] != r[0]["px_jp"]:
        out.append((f"EN_{Path(fim).stem}.png", PX / f"{r[0]['px_en']}.png"))
    return out


ITENS = []


def item(cat, disco, nome, caminho, estado, problema, proxima, prio, arquivos, sem_candidato=False):
    ITENS.append(dict(cat=cat, disco=disco, nome=nome, caminho=caminho, estado=estado, problema=problema, proxima=proxima, prioridade=prio,
                      arquivos=arquivos, candidato="NÃO HÁ CANDIDATO" if sem_candidato else "sim"))


def montar():
    # ---------------- A — sem tradução / decisão traduzir × preservar
    for d in "12":
        D = f"D{d}"
        item("A", D, "bd_item1 ('1up')", "RES.DAT image_block/game_sharing/bd_item1.gim", "sem decisão", "inglês do JP num item de 16 px (a ajuda PT já diz 'Ganha uma raquete extra')",
             "decidir manter ou trocar", "baixa", orig(d, "bd_item1.gim"), True)
        item("A", D, "START/SELECT (sg_psp_button + first.dat sg_button)", "RES.DAT image_main/sg_psp_button.gim; first.dat image_sharing/sg_button.gim", "orientação provisória: manter",
             "nomes dos botões físicos do PSP", "confirmar manter (só para estes)", "baixa", orig(d, "sg_psp_button.gim") + orig(d, "sg_button.gim"), True)
    item("A", "D1", "vídeos OIP_OP / OIP_ED", "/PSP_GAME/USRDIR/OIP_OP.pmf, OIP_ED.pmf", "sem decisão", "texto JP nos quadros (nomes; créditos); o EN manteve",
         "decidir manter ou legendar (reencodar)", "baixa", [], True)
    item("A", "D2", "vídeos OIP_OP / OreImo_BS_ED2 / OreImo_BS_ED_KA", "/PSP_GAME/USRDIR/*.pmf", "sem decisão", "texto JP nos quadros; o EN manteve",
         "decidir manter ou legendar (reencodar)", "baixa", [], True)
    item("A", "D2", "BG90A (palco 'きりりん＆くろにゃん 劇場')", "RES.DAT image_bg/BG90A.gim", "sem decisão", "letreiro que é o TÍTULO de um segmento; o EN manteve",
         "decidir: título de segmento (traduzir) × letreiro diegético (manter)", "média", orig("2", "image_bg/BG90A.gim"), True)
    item("A", "D2", "CUT_PCUT06–10 (cartão de pontos 田村屋)", "RES.DAT image_cutin/CUT_PCUT06…10.gim", "sem decisão", "objeto diegético, mas foco de cut-in exibido; o EN manteve",
         "decidir manter ou localizar o título do cartão", "média", sum((orig("2", f"CUT_PCUT{n:02d}.gim") for n in range(6, 11)), []), True)
    item("A", "D2", "ORN199 (槇島沙織, cartão)", "RES.DAT image_ornament/ORN199.gim + image_main/ORN199.gim", "sem decisão", "nome próprio em JP; uso no jogo não determinado",
         "decidir romanizar ou manter", "baixa", orig("2", "image_ornament/ORN199.gim") + orig("2", "image_main/ORN199.gim"), True)
    bal = ["CKUR_0016TA", "CKUR_0016TB", "CKUR_0016TC", "CKUR_0020TB", "CKUR_0020TC", "FAYA_0005TC", "GSEN_0001TC", "GSEN_0005TA", "KIFK_0030TA"]
    item("A", "D2", "9 balões de réplica reservados", "RES.DAT image_tukkomi/" + ", ".join(bal), "reservados na Fase 14", "texto JP; conteúdo depende de decisão do Mike",
         "decidir o conteúdo (tukkomi.tsv) e só então compor", "média", sum((orig("2", f"image_tukkomi/{b}.gim") for b in bal), []), True)
    # ---------------- B — precisa correção
    item("B", "D2", "et_bg (Extras)", "RES.DAT image_title/image_title/et_bg.gim.gz", "candidata de 17/11 fora do padrão aprovado (20/11)",
         "lettering não segue o padrão aprovado (fonte de pixel + '_' como o et_bg2)", "refazer SÓ com autorização específica do Mike", "média",
         orig("2", "image_title/et_bg.gim.gz") + [("PT_candidata_17nov_et_bg.png", CA / "d2/et_bg.gim.gz.png"), ("FOLHA_et_bg_D2_17nov.png", PF / "folhas/FORMALIZACAO_3_D2_et_bg_17nov.png")])
    arqs = []
    for n in ("100", "101"):
        for k in (f"image_ornament/ORN{n}.gim", f"image_main/ORN{n}.gim"):
            arqs += orig("2", k)
            if k in F14:
                arqs.append((f"PT_F14_{Path(k).parent.name}_ORN{n}.png", PX / f"{F14[k]}.png"))
    item("B", "D2", "ORN100 / ORN101 (Records)", "RES.DAT image_ornament|image_main/ORN100/101.gim", "PT do construtor; Mike discordou em 04/11",
         "candidatas rejeitadas (imagens_qa: 'PENDENTE DE REVISÃO VISUAL')", "decidir: aprovar como estão ou pedir refação", "média", arqs)
    # ---------------- C — candidatas prontas
    v3 = CA / "_ICONES_DISCO_V3"
    for d in ("D1", "D2"):
        item("C", d, "círculos 'Disco' dos ícones — V3 pixel art manual (raiz, INSDIR = save/ICON1, save/ICON0)",
             "ISO ICON0, INSDIR/ICON0, first.dat save/ICON0 e save/ICON1", "candidata (reabertura dos aprovados)", "v1 aprovada virou borrão; V3 desenhada à mão (limite: 4 linhas × 11 px)",
             "aprovar/recusar", "alta", [(f"PT_V3_{p.stem}.png", p) for p in sorted(v3.glob(f"{d}_*_V3_22nov.png"))] + [("FOLHA_ICONES_Disco_V3.png", FO / "ICONES_Disco_V3_manual_22nov.png")])
        item("C", d, "PIC1 — 'Disco' V2 (manual nativo)", "ISO PIC1 + INSDIR/PIC1 + first.dat save/PIC1", "candidata (reabertura)", "v1 com 'Disco' achatado e 'i' sem pingo",
             "aprovar/recusar", "alta", [(f"PT_V2_{d}_PIC1.png", CA / f"_PIC1_DISCO_V2/{d}_PIC1_Disco_V2_22nov.png"), ("FOLHA_PIC1_Disco_V2.png", FO / "PIC1_Disco_V2_22nov.png")])
        item("C", d, "selo 'Disco' V5b (tela de título)", "RES.DAT image_title/image_title/sg_title_disc.gim.gz", "candidata (reabertura da V4)", "V4 passava 1–2 px da caixa do 'Disc'",
             "aprovar/recusar", "alta", [(f"PT_V5b_{d}_sg_title_disc.png", CA / f"_DISCO/{d}_sg_title_disc_V5b_caixa_22nov.png"), (f"PT_V4_aprovada_{d}.png", CA / f"_DISCO/{d}_sg_title_disc_PT_APROVADA_22nov.png")] + orig(d[1], "sg_title_disc.gim.gz"))
        item("C", d, "tt_cesa (aviso de créditos)", "first.dat logo/tt_cesa.gim", "candidata 20/11", "—", "aprovar/recusar", "alta",
             [("PT_tt_cesa.png", CA / f"{d.lower()}/first_dat__logo__tt_cesa.gim.png"), ("FOLHA_tt_cesa_D1_D2.png", FO / "RESTANTES_A_tt_cesa_D1_D2_22nov.png")] + orig(d[1], "logo/tt_cesa.gim"))
        mj = [("FOLHA_minijogo.png", FO / "RESTANTES_C_minijogo_22nov.png")]
        for nm in ("bd_mstart", "bd_mclear", "bd_mlost", "bd_mcomp"):
            v = "v1" if d == "D1" else "v5"; mj += [(f"PT_{nm}_{v}.png", T / f"ETAPA_GRAFICA_CONJUNTA_13NOV/RECURSOS_CORRIGIDOS/imagens/{d.lower()}_{nm}_{v}.png")] + orig(d[1], f"{nm}.gim")
        item("C", d, "letreiros de missão do minijogo (bd_mstart/mclear/mlost/mcomp)", "RES.DAT bd_m*.gim", "candidatas provisórias", "—", "aprovar/recusar", "média", mj)
        item("C", d, "bd_thelp01 (ajuda do minijogo)", "RES.DAT image_block/title/bd_thelp01.gim", "escolha entre versões pendente", "—", "escolher a versão", "média",
             [("FOLHA_BD_THELP01_escolha.png", AG / "folhas/BD_THELP01_escolha.png")])
    item("C", "D1_D2", "FONTE.PGF (glifo Á)", "/PSP_GAME/INSDIR/FONTE.PGF", "candidata provisória (acento deslocado 2 px)", "—", "aprovar/recusar (capturas na folha do minijogo)", "média",
         [("FOLHA_minijogo_com_capturas_acentos.png", FO / "RESTANTES_C_minijogo_22nov.png")] + [(f"CAPTURA_{p.name}", p) for p in sorted((ROOT / "testes/visuais/v83_acentos/caixas").glob("*.png"))])
    lote = [("FOLHA_LOTE1_records.png", FO / "LOTE1_records_123_124_146_155_22nov.png")]
    for n in ("123", "124", "146", "155"):
        lote += [(f"PT_ORN{n}_128.png", CA / f"d2/records/ORN{n}_ornament.png"), (f"PT_ORN{n}_pequeno.png", CA / f"d2/records/ORN{n}_main.png"), (f"PT_CUT_ORN{n}.png", CA / f"d2/records/cutins/D2/CUT_ORN{n}.png")]
    item("C", "D2", "Records ORN123, ORN124, ORN146, ORN155 (3 tamanhos cada)", "RES.DAT image_ornament|image_main/ORN1xx.gim + image_cutin/CUT_ORN1xx.gim", "candidatas", "—", "aprovar/recusar", "alta", lote)
    item("C", "D2", "ORN126 ('Garotas otaku, unidas!')", "RES.DAT ORN126 (3 arquivos)", "texto aprovado 18/11; recuo pendente", "—", "decidir o recuo da linha", "média",
         [("PT_ORN126_128.png", CA / "d2/records/ORN126_ornament.png"), ("PT_ORN126_pequeno.png", CA / "d2/records/ORN126_main.png"), ("PT_CUT_ORN126.png", CA / "d2/records/cutins/D2/CUT_ORN126.png")] + orig("2", "image_ornament/ORN126.gim"))
    item("C", "D2", "CG201C ('Gya—' do Mike)", "RES.DAT image_event/CG201C.gim", "candidata", "—", "aprovar/recusar", "alta",
         [("PT_CG201C.png", CA / "d2/CG201C.gim.png"), ("FOLHA_CG201C_KIFK_0028TD.png", FO / "LOTE1_CG201C_KIFK_0028TD_22nov.png")] + orig("2", "image_event/CG201C.gim"))
    item("C", "D2", "KIFK_0028TD (balão; contorno laranja)", "RES.DAT image_tukkomi/KIFK_0028TD.gim", "candidata", "—", "aprovar/recusar", "alta",
         [("PT_KIFK_0028TD.png", CA / "d2/KIFK_0028TD.gim.png")] + orig("2", "image_tukkomi/KIFK_0028TD.gim"))
    item("C", "D2", "fluxograma fl_info2 (halo) e fl_info", "RES.DAT image_main/fl_info2.gim + fl_info2.gim.gz; fl_info.gim + .gz", "fonte/tamanho aprovados; halo e fl_info pendentes",
         "—", "decidir o halo; aprovar fl_info", "média", [("PT_fl_info2.png", CA / "d2/fl_info2.gim.gz.png"), ("PT_F14_fl_info.png", PX / f"{F14['image_main/fl_info.gim']}.png"),
                                                          ("FOLHA_fluxograma_halo.png", FO / "RESTANTES_B_fluxograma_D2_halo_22nov.png")] + orig("2", "image_main/fl_info2.gim") + orig("2", "image_main/fl_info.gim"))
    item("C", "D2", "bd_tbg (minijogo)", "RES.DAT image_block/title/bd_tbg.gim", "PT da F14 sem aprovação", "—", "aprovar/recusar", "baixa",
         [("PT_F14_bd_tbg.png", PX / f"{F14['image_block/title/bd_tbg.gim']}.png")] + orig("2", "bd_tbg.gim"))
    item("C", "D2", "et_bg2 (Extras; imagem inteira)", "RES.DAT image_title/image_title/et_bg2.gim.gz", "tipografia aprovada 20/11", "—", "aprovação final da imagem", "média",
         [("PT_et_bg2.png", CA / "d2/et_bg2.gim.gz.png"), ("FOLHA_FORMALIZACOES.png", FO / "FORMALIZACOES_22nov.png")] + orig("2", "image_title/et_bg2.gim.gz"))
    # ---------------- D — formalização
    fz = [("FOLHA_FORMALIZACOES.png", FO / "FORMALIZACOES_22nov.png")]
    for n in ("102", "103", "120", "149"):
        fz += [(f"PT_ORN{n}_pequeno.png", CA / f"d2/records/ORN{n}_main.png"), (f"PT_CUT_ORN{n}.png", CA / f"d2/records/cutins/D2/CUT_ORN{n}.png")]
    item("D", "D2", "derivados de ORN102/103/120/149 (pequenos 64×48 e cut-ins)", "RES.DAT image_main/ORN1xx.gim + image_cutin/CUT_ORN1xx.gim", "evidência registrada",
         "102/103/120 pequenos = derivação verificada (0 px); 149 pequeno = script sobre a arte do Mike; cut-ins = script + arredondamento de paleta", "confirmar", "baixa", fz)


def contato_mantidos(d, linhas, destino):
    tiles = []
    for r in linhas:
        p = PX / f"{r['px']}.png" if r.get("px") else None
        if not p or not p.exists():
            continue
        im = Image.open(p).convert("RGB"); im.thumbnail((120, 90)); t = Image.new("RGB", (124, 106), "white"); t.paste(im, (2, 14))
        ImageDraw.Draw(t).text((2, 0), r["chave"].split("/")[-1][:20], fill="black"); tiles.append(t)
    if not tiles:
        return
    n = 12; S = Image.new("RGB", (n * 124, ((len(tiles) + n - 1) // n) * 106), "white")
    for i, t in enumerate(tiles):
        S.paste(t, ((i % n) * 124, (i // n) * 106))
    S.save(destino)


def main():
    if STG.exists():
        shutil.rmtree(STG)
    STG.mkdir(parents=True); montar()
    NOMES = {"A": "A_SEM_TRADUCAO_OU_DECISAO", "B": "B_PRECISA_CORRECAO", "C": "C_CANDIDATAS_PRONTAS", "D": "D_FORMALIZACAO", "E": "E_MANTER_ORIGINAL"}
    linhas_tsv = [["categoria", "disco", "recurso", "caminho_no_jogo", "estado", "problema", "proxima_acao", "prioridade", "candidato", "pasta"]]
    faltando = []
    for k, it in enumerate(ITENS, 1):
        pasta = STG / NOMES[it["cat"]] / it["disco"] / (f"{k:02d}_" + "".join(c if c.isalnum() else "_" for c in it["nome"])[:60])
        pasta.mkdir(parents=True, exist_ok=True)
        for nome, src in it["arquivos"]:
            if Path(src).exists():
                shutil.copyfile(src, pasta / nome)
            else:
                faltando.append(str(src))
        (pasta / "LEIA.txt").write_text(f"{it['nome']}\nDisco: {it['disco']}\nCaminho: {it['caminho']}\nEstado: {it['estado']}\nProblema: {it['problema']}\n"
                                        f"Próxima ação: {it['proxima']}\nPrioridade: {it['prioridade']}\nCandidato: {it['candidato']}\n", encoding="utf-8")
        linhas_tsv.append([it["cat"], it["disco"], it["nome"], it["caminho"], it["estado"], it["problema"], it["proxima"], it["prioridade"], it["candidato"], str(pasta.relative_to(STG))])
    # E — manter original (MANTIDO_DECISAO da auditoria)
    E = STG / NOMES["E"]; E.mkdir(exist_ok=True)
    mant = [["disco", "chave", "texto", "justificativa"]]
    for d in "12":
        cl = [r for r in csv.DictReader(open(AG / f"dados/classificacao_d{d}.tsv", encoding="utf-8"), delimiter="\t") if r["classe"] == "MANTIDO_DECISAO"]
        px = {r["chave"]: r["px_jp"] for r in REC[d]}
        for r in cl:
            mant.append([f"D{d}", r["chave"], r["texto"], r["motivo"]])
        contato_mantidos(d, [dict(chave=r["chave"], px=px.get(r["chave"], "")) for r in cl], E / f"D{d}_MANTIDOS_miniaturas.png")
    (E / "MANTER_ORIGINAL.tsv").write_text("\n".join("\t".join(x) for x in mant) + "\n", encoding="utf-8")
    (STG / "PENDENCIAS.tsv").write_text("\n".join("\t".join(x) for x in linhas_tsv) + "\n", encoding="utf-8")
    cont = {c: sum(1 for i in ITENS if i["cat"] == c) for c in "ABCD"}
    md = ["# OREIMO — PENDÊNCIAS GRÁFICAS (22/11/2026)", "",
          "Pacote para avaliação visual. Nada aqui está aprovado; nada foi integrado em ISO. Fonte: auditoria gráfica de 21–22/11 + candidatas atuais",
          "(sem nova varredura). Cada item tem uma pasta com: originais **JP_*** / **EN_*** (quando existem), candidatos **PT_***, folhas **FOLHA_*** e `LEIA.txt`.",
          "A tabela completa está em `PENDENCIAS.tsv` (categoria, disco, recurso, caminho, estado, problema, próxima ação, prioridade, candidato).", "",
          "| Categoria | Itens | O que é |", "|---|---|---|",
          f"| A — sem tradução / decisão | {cont['A']} | texto JP/EN que depende de decisão de traduzir ou manter (sem candidato) |",
          f"| B — precisa correção | {cont['B']} | defeito/rejeição real; refazer só com autorização |",
          f"| C — candidatas prontas | {cont['C']} | traduzidas; aguardam só a sua aprovação visual |",
          f"| D — formalização | {cont['D']} | resolvidas visualmente; falta confirmação administrativa |",
          f"| E — manter original | {len(mant) - 1} recursos | texto diegético mantido de propósito (lista + miniaturas) — NÃO são defeitos |", "",
          "## Itens", ""]
    for x in linhas_tsv[1:]:
        md.append(f"* **{x[0]} · {x[1]} · {x[2]}** — {x[4]}. {('Problema: ' + x[5] + '. ') if x[5] != '—' else ''}Próxima ação: {x[6]} (prioridade {x[7]}). "
                  f"{'**Sem candidato.** ' if x[8] != 'sim' else ''}Pasta: `{x[9]}`")
    md += ["", "Como usar: abra as pastas na ordem C (alta) → B → A → D; a decisão de cada item vai para "
           "`traducao/PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv`. Contexto completo: `HANDOFF_COMPLETO_22NOV.md`."]
    (STG / "INDICE_PENDENCIAS.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    zp = PF / "OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip"; assert not zp.exists()
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(STG.rglob("*")):
            if p.is_file():
                z.write(p, Path("OREIMO_PENDENCIAS_GRAFICAS_22NOV") / p.relative_to(STG))
    print(zp, round(zp.stat().st_size / 1e6, 1), "MB ·", len(ITENS), "itens ·", cont, "· E", len(mant) - 1, "· arquivos faltando:", faltando)


if __name__ == "__main__":
    main()
