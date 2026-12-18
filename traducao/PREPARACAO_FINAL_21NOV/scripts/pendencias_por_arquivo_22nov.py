#!/usr/bin/env python3
"""INVENTÁRIO DEFINITIVO DAS PENDÊNCIAS GRÁFICAS — 1 linha por ARQUIVO (22/11). Expande os 34 itens de PENDENCIAS_GRAFICAS_22NOV.tsv
nos 91 arquivos, sem agrupar recursos distintos. Para cada arquivo: chave, ocorrências e um caminho de exemplo (classificacao_d*.tsv),
conteúdo, FUNÇÃO (onde aparece) e NATUREZA DO TEXTO (interface traduzível × nome próprio / marca / diegético / logotipo / créditos).
Nenhuma decisão é tomada aqui. Saída: PENDENCIAS_GRAFICAS_22NOV_POR_ARQUIVO.tsv
"""
import csv
from pathlib import Path
P = Path(__file__).resolve().parent.parent; A = P.parent / "AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"
CL = {d: {r["chave"]: r for r in csv.DictReader(open(A / f"classificacao_d{d}.tsv", encoding="utf-8"), delimiter="\t")} for d in "12"}
OC = {d: {} for d in "12"}
for d in "12":
    for r in csv.DictReader(open(A / f"ocorrencias_d{d}.tsv", encoding="utf-8"), delimiter="\t"):
        if r["versao"] == "jp":
            OC[d].setdefault(r["nome"], []).append(r["caminho"])
IT = {r["id"]: r for r in csv.DictReader(open(P / "PENDENCIAS_GRAFICAS_22NOV.tsv", encoding="utf-8"), delimiter="\t")}
INT = "interface traduzível"
# id → [(disco, chave, conteúdo, função, natureza)]
X = {
 "F1": [("1", "image_title/image_title/et_bg.gim.gz", "cabeçalho …_おまけ", "fundo da tela de Extras do D1", "título do jogo romanizado + 'omake' (padrão aprovado 20/11)")],
 "F2": [("2", "image_title/image_title/et_bg2.gim.gz", "cabeçalho …_おまけ", "fundo da tela de Extras do D2 (variante Meruru + Alpha)", "idem")],
 "F3": [("2", f"image_main/ORN{k}.gim", t, "ícone pequeno 64×48 do Record (canto da tela)", INT + " (nome do Record)") for k, t in
        ((102, "ALUNA DO FUNDAMENTAL"), (103, "ALUNA DO ENSINO MÉDIO"), (120, "RAZÃO × INSTINTO"), (149, "PODRE"))],
 "F4": [("2", f"image_cutin/CUT_ORN{k}.gim", t + " + Pegou!", "cut-in ao obter o Record", INT) for k, t in
        ((102, "ALUNA DO FUNDAMENTAL"), (103, "ALUNA DO ENSINO MÉDIO"), (120, "RAZÃO × INSTINTO"), (149, "PODRE"))],
 "A5": [("2", f"{p}/ORN{k}.gim", t, f, INT + " (resposta escolhida pelo ícone)") for k, t in ((100, "はい"), (101, "いいえ"))
        for p, f in (("image_ornament", "ícone 128 da Lista O.R.E."), ("image_main", "ícone pequeno 64×48"))],
 "A6": [("2", "image_event/CG201C.gim", "ギャー", "CG de evento (D2)", "onomatopeia (lettering)")],
 "A7": [("2", "image_tukkomi/KIFK_0028TD.gim", "(balão)", "balão de réplica", INT)],
 "A8": [("2", "image_main/fl_info2.gim", "インフォメーション", "painel Informações do Fluxograma", INT), ("2", "image_title/image_title/fl_info2.gim.gz", "インフォメーション", "idem (cópia .gz)", INT),
        ("2", "image_main/fl_info.gim", "インフォメーション", "painel do Fluxograma (variante)", INT)],
 "A9": [(d, "logo/tt_cesa.gim", "ご注意 (aviso legal)", "tela de aviso na abertura (first.dat)", INT + " (aviso legal + créditos da tradução)") for d in "12"],
 "A10": [(d, c, "(fundo)", f, "arte sem texto no JP; os créditos são acréscimo da tradução") for d in "12" for c, f in
         (("/PSP_GAME/PIC1.PNG", "fundo do jogo no menu do PSP"), ("/PSP_GAME/INSDIR/PIC1.PNG", "fundo dos dados de instalação no menu do PSP"))],
 "A11": [("2", "image_block/title/bd_tbg.gim", "着せ替えブロック崩し + romaji", "título do minijogo", "logotipo (mantido) + linha em romaji (traduzida)")],
 "D1": [(d, "image_block/title/bd_thelp01.gim", "ajuda (10 linhas)", "tela de ajuda do minijogo", INT) for d in "12"],
 "D3": [("2", "image_title/image_title/et_bg.gim.gz", "cabeçalho …_おまけ", "fundo da tela de Extras do D2 (variante Alpha)", "título romanizado + 'omake'")],
 "D4": [(d, f"image_block/game_sharing/bd_m{n}.gim", t, "letreiro de missão do minijogo", INT) for d in "12" for n, t in
        (("start", "ミッション開始 + Start!"), ("clear", "ミッション成功 + Success!"), ("lost", "ミッション失敗 + Failure!"), ("comp", "ミッション完了 + Complete!"))],
 "D5": [("1", "INSDIR/FONTE.PGF (glifo Á)", "glifo Á", "fonte do jogo (vale para os 2 discos; 1 arquivo)", "fonte")],
 "N1": [("1", "image_event/CG201A.gim", "Changing Perspective / Another Story if route", "cartão de troca de ponto de vista no início de 7 rotas alternativas", INT + " (inglês do próprio JP)")],
 "N2": [(d, "image_title/image_title/sg_title_disc.gim.gz", f"Disc {d}", "selo do número do disco na tela de título", INT + " (inglês do próprio JP)") for d in "12"],
 "N3": [("1", "first.dat:save/ICON0.PNG", "セーブデータ (EN: SAVE DATA)", "ícone dos dados de salvamento no menu do PSP", INT + " (legenda do sistema)")],
 "N4": [("1", "first.dat:save/ICON1.PNG", "インストールデータ (EN: INSTALL DATA)", "2º ícone do first.dat (dados de instalação)", INT + " (legenda do sistema)")],
 "N5": [("2", "/PSP_GAME/INSDIR/ICON0.PNG", "インストールデータ (EN por engano: SAVE DATA)", "ícone dos dados de instalação no menu do PSP", INT + " (legenda do sistema)")],
 "N6": [("2", "first.dat:save/ICON0.PNG", "セーブデータ", "ícone dos dados de salvamento", INT + " (legenda do sistema)"),
        ("2", "first.dat:save/ICON1.PNG", "インストールデータ", "2º ícone do first.dat (dados de instalação)", INT + " (legenda do sistema)")],
 "N7": [(d, "first.dat:save/PIC1.PNG", "(fundo)", "fundo dos dados de salvamento no menu do PSP", "arte sem texto no JP; os créditos são acréscimo da tradução") for d in "12"],
 "N8": [("2", "image_bg/BG90A.gim", "きりりん＆くろにゃん 劇場", "fundo (palco) de um segmento do jogo", "título de segmento DENTRO da arte (nomes próprios きりりん/くろにゃん + 劇場) — diegético × título: decidir")],
 "N9": [("2", f"image_cutin/CUT_PCUT{k:02d}.gim", "田村屋 …のポイントカード", "cut-in do cartão de pontos (rota da Manami)", "objeto diegético: nome de loja (nome próprio 田村屋) + 'ポイントカード' (texto comum)") for k in range(6, 11)],
 "N10": [("2", f"{p}/ORN199.gim", "槇島沙織", f, "nome próprio") for p, f in (("image_ornament", "ícone 128 (uso não determinado)"), ("image_main", "ícone 64×48 (uso não determinado)"))],
 "N11": [(d, "image_block/game_sharing/bd_item1.gim", "1up", "item do minijogo", "termo de jogo em inglês (do próprio JP)") for d in "12"],
 "N12": [(d, c, "START / SELECT", f, "nomes dos botões físicos do PSP (padrão do aparelho)") for d in "12" for c, f in
         (("image_main/sg_psp_button.gim", "glifos dos botões (interface)"), ("image_sharing/sg_button.gim", "glifos dos botões (first.dat)"))],
 "N13": [("1", "USRDIR/OIP_OP.pmf", "logotipo + cartões de nome (5 personagens)", "vídeo de abertura", "nomes próprios + logotipo"),
         ("1", "USRDIR/OIP_ED.pmf", "créditos da equipe + Produced by バンダイナムコゲームス", "vídeo de encerramento", "créditos: cargos (traduzíveis) + nomes próprios + marcas"),
         ("2", "USRDIR/OIP_OP.pmf", "cartões de nome (7 personagens)", "vídeo de abertura", "nomes próprios + logotipo"),
         ("2", "USRDIR/OreImo_BS_ED2.pmf", "créditos da equipe", "vídeo de encerramento", "créditos: cargos + nomes + marcas"),
         ("2", "USRDIR/OreImo_BS_ED_KA.pmf", "créditos + 「めてお☆いんぱくと」", "vídeo de encerramento (rota Kanako)", "créditos + título de música")],
 "N14": [("2", f"image_tukkomi/{n}.gim", "(fala)", "balão de réplica", INT + " (conteúdo reservado)") for n in
         ("CKUR_0016TA", "CKUR_0016TB", "CKUR_0016TC", "CKUR_0020TB", "CKUR_0020TC", "FAYA_0005TC", "GSEN_0001TC", "GSEN_0005TA", "KIFK_0030TA")],
}
for k, t in ((123, "うふ〜ん / Ufuu~n"), (124, "あは〜ん / Ahaa~n"), (146, "ロリコン / LOLICON"), (155, "ひっさつわざ / Special Move"), (126, "オタクっ娘あつまれ〜 / Otaku Girls Unite")):
    X[{123: "A1", 124: "A2", 146: "A3", 155: "A4", 126: "D2"}[k]] = [
        ("2", c, t, f, INT + " (nome do Record)") for c, f in ((f"image_ornament/ORN{k}.gim", "ícone 128 da Lista O.R.E."),
                                                              (f"image_main/ORN{k}.gim", "ícone pequeno 64×48"), (f"image_cutin/CUT_ORN{k}.gim", "cut-in ao obter"))]


def main():
    out = []
    for iid, it in IT.items():
        if it["tipo_trabalho"] == "REGISTRO":
            continue
        assert iid in X, iid
        assert len(X[iid]) == int(it["arquivos"]), (iid, len(X[iid]), it["arquivos"])
        for d, ch, cont, fun, nat in X[iid]:
            c = CL[d].get(ch) or next((v for k, v in CL[d].items() if k.endswith(ch)), None)
            assert c is not None, (d, ch)
            nome = ch.split("/")[-1]
            fora_res = ch.startswith(("first.dat:", "/PSP_GAME", "USRDIR/", "INSDIR/"))
            caminhos = [ch] if fora_res else [q for q in OC[d].get(nome, []) if q.endswith(ch.split("/", 1)[-1]) or q.split("/")[-1] == nome]
            out.append(dict(item=iid, disco=d, arquivo=ch, ocorrencias=c["ocorrencias"], exemplos_caminho=" ; ".join(caminhos[:3]) + (" …" if len(caminhos) > 3 else ""),
                            conteudo=cont, funcao=fun, natureza_do_texto=nat, classe_auditoria=c["classe"], tipo_trabalho=it["tipo_trabalho"],
                            estado=it["estado"], decisao_ou_trabalho=it["decisao_ou_trabalho"], folhas=it["folhas"]))
    o = P / "PENDENCIAS_GRAFICAS_22NOV_POR_ARQUIVO.tsv"
    with open(o, "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
    import collections
    print(o, len(out), "arquivos em", len({x['item'] for x in out}), "itens", dict(collections.Counter(x["tipo_trabalho"] for x in out)))
    for x in out:
        if x["tipo_trabalho"] == "LOCALIZAR":
            print(" ", x["item"], "D" + x["disco"], x["arquivo"], "|", x["ocorrencias"], "ocorr |", x["exemplos_caminho"][:90], "|", x["conteudo"], "|", x["funcao"])


if __name__ == "__main__":
    main()
