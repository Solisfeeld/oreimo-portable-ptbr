#!/usr/bin/env python3
"""PENDÊNCIAS GRÁFICAS CONSOLIDADAS (22/11) = lista de 21/11 (19 itens) + achados da A3 + achados da auditoria gráfica completa.
Saída: traducao/PREPARACAO_FINAL_21NOV/PENDENCIAS_GRAFICAS_22NOV.tsv (a de 21/11 fica como está).
tipo_trabalho: FORMALIZAR (já aprovado/derivado de aprovado) · APROVAR (candidata pronta) · DECIDIR (escolha entre versões/destino/
manter) · LOCALIZAR (não existe PT: precisa de arte nova depois da decisão) · REGISTRO (correção de documento)
"""
import csv
from pathlib import Path
P = Path(__file__).resolve().parent.parent
F17 = "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/"; FA = "AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/"; FP = "PREPARACAO_FINAL_21NOV/folhas/"
L = [
 # id, disco, grupo, recurso(s), caminho(s) no jogo, arquivos, conteúdo JP, EN, PT atual, estado, decisão/trabalho, tipo, folha
 ("F1", "1", "Extras", "et_bg.gim.gz", "RES.DAT image_title/image_title/et_bg.gim.gz", 1, "…_おまけ (cabeçalho)", "ore no imouto … nai_omake", "candidata 20/11 (lettering pixel a pixel)", "aprovada visualmente 20/11", "aprovação final", "FORMALIZAR", FP + "FORMALIZACAO_1_D1_et_bg.png; " + FA + "ET_BG_tres_ocorrencias.png"),
 ("F2", "2", "Extras", "et_bg2.gim.gz", "RES.DAT image_title/image_title/et_bg2.gim.gz", 1, "…_おまけ", "ore no imouto … nai omake", "candidata 20/11 (mesmo padrão do D1, com '_')", "tipografia aprovada 20/11", "aprovação final", "FORMALIZAR", FP + "FORMALIZACAO_2_D2_et_bg2.png"),
 ("F3", "2", "Records", "image_main/ORN102, ORN103, ORN120, ORN149 (64×48)", "RES.DAT image_main/ORNk.gim", 4, "中学生/高校生/理性×本能/腐", "MIDDLE SCHOOLER/HIGH SCHOOLER/reason×INSTINCT/ROTTEN", "derivados dos 128 aprovados (102/103/120: 0 px de diferença na rederivação; 149: script da arte do Mike)", "derivado", "confirmar", "FORMALIZAR", FP + "FORMALIZACAO_4_icones_pequenos_102_103_149.png; " + FP + "FORMALIZACAO_5_cutins_102_103_120_149.png"),
 ("F4", "2", "Records", "CUT_ORN102, CUT_ORN103, CUT_ORN120, CUT_ORN149", "RES.DAT image_cutin + 1 cópia por cena cada", 4, "idem + Get!", "idem + Get!", "arte = 128 aprovado (Δ médio 2,0–2,6 = paleta) + 'Pegou!' final aprovado", "derivado", "confirmar", "FORMALIZAR", FP + "FORMALIZACAO_5_cutins_102_103_120_149.png"),
 ("A1", "2", "Records", "ORN123 (128 + 64×48 + CUT)", "RES.DAT", 3, "うふ〜ん", "Ufuu~n", "cópia do EN (decisão do Mike) + 'Pegou!'", "aguarda conferência", "conferência visual", "APROVAR", F17 + "avaliacao/1_records_D2.png, 2_…cutins.png, 3_…pequenos.png"),
 ("A2", "2", "Records", "ORN124 (3)", "RES.DAT", 3, "あは〜ん", "Ahaa~n", "cópia do EN", "aguarda conferência", "conferência visual", "APROVAR", "idem"),
 ("A3", "2", "Records", "ORN146 (3)", "RES.DAT", 3, "ロリコン", "LOLICON", "cópia do EN", "aguarda conferência", "conferência visual", "APROVAR", "idem"),
 ("A4", "2", "Records", "ORN155 (3)", "RES.DAT", 3, "ひっさつわざ", "Special Move", "GOLPE ESPECIAL", "candidata", "aprovação visual", "APROVAR", "idem"),
 ("A5", "2", "Records", "ORN100, ORN101 (128 + 64×48)", "RES.DAT image_ornament/ORN100–101, image_main/ORN100–101", 4, "はい / いいえ", "YES / NO", "imagem do CONSTRUTOR (sem linha no manifesto)", "D2 imagens_qa: 'PENDENTE DE REVISÃO VISUAL; 04/11: Mike não concordou'", "aprovar ou pedir refação — ACHADO 22/11 (não estava na lista dos 19)", "APROVAR", FA + "contato/30_image_ornament_2.png (3287–3289)"),
 ("A6", "2", "CG", "CG201C.gim", "RES.DAT image_event", 1, "ギャー", "GYA—", "cópia do lettering do Mike", "aguarda conferência", "aprovação visual", "APROVAR", F17 + "folhas (CG201C)"),
 ("A7", "2", "Balão", "KIFK_0028TD.gim", "RES.DAT image_tukkomi", 1, "(balão)", "(balão)", "contorno verde → laranja", "candidata", "aprovação visual", "APROVAR", F17 + "avaliacao/5_interface.png"),
 ("A8", "2", "Fluxograma", "fl_info2.gim + fl_info2.gim.gz; image_main/fl_info.gim", "RES.DAT", 3, "インフォメーション", "Information", "Informações (fl_info2: halo corrigido; fl_info do D2: só construtor)", "fonte/tamanho aprovados 18/11; halo e fl_info do D2 sem aprovação", "aprovação visual", "APROVAR", F17 + "folhas (fl_info2)"),
 ("A9", "1 e 2", "Aviso", "first.dat logo/tt_cesa.gim", "first.dat", 2, "ご注意 (aviso legal)", "(créditos do patch EN no D2)", "aviso PT 'realizada pela equipe Solisfeeld'", "candidata 20/11", "aprovação visual", "APROVAR", F17 + "avaliacao/6_creditos_icone.png"),
 ("A10", "1 e 2", "Sistema", "PIC1.PNG (raiz + INSDIR; manifesto 22/11 com os 2 destinos)", "ISO /PSP_GAME/PIC1.PNG e /PSP_GAME/INSDIR/PIC1.PNG", 4, "(fundo)", "English Fan Translation by Rinjinbu…", "Tradução brasileira de fã / por Solisfeeld", "candidata 18/11", "aprovação visual (a correção do destino NÃO aprova)", "APROVAR", FA + "SISTEMA_D1_ICON0_PIC1_save.png; SISTEMA_D2_…"),
 ("A11", "2", "Minijogo", "bd_tbg.gim (D2)", "RES.DAT image_block/title", 1, "着せ替えブロック崩し + romaji", "(idem)", "construtor: só a linha em romaji (rosa)", "sem aprovação registrada no D2", "aprovação visual", "APROVAR", FA + "contato/41_image_block_4.png"),
 ("D1", "1 e 2", "Minijogo", "bd_thelp01.gim", "RES.DAT image_block/title/bd_thelp01.gim (1 por disco; o mesmo GIM)", 2, "ajuda (10 linhas)", "D2: Move Paddle…; D1: = JP", "PT atual (construtor, na entrega D1) × corrigida 20/11 (md5 2349a899, igual nos 2 discos)", "escolha pendente", "escolher; depois acrescentar ao manifesto (2 linhas: D1 e D2, destino RES.DAT)", "DECIDIR", FA + "BD_THELP01_escolha.png; " + F17 + "BLOCO_*.png"),
 ("D2", "2", "Records", "ORN126 (3)", "RES.DAT", 3, "オタクっ娘あつまれ〜", "Otaku Girls Unite", "'Garotas otaku, unidas!'", "texto aprovado; posição (recuo) pendente", "decidir o recuo", "DECIDIR", F17 + "avaliacao/1_records_D2.png"),
 ("D3", "2", "Extras", "et_bg.gim.gz (D2)", "RES.DAT image_title/image_title/et_bg.gim.gz", 1, "…_おまけ", "ore no imouto … nai omake (letras do EN)", "candidata 17/11 = cópia do lettering do EN, sem '_' — FORA do padrão aprovado em 20/11", "candidata", "aplicar o lettering aprovado (fonte de pixel + '_' como et_bg2) — refação autorizada só depois da sua decisão", "DECIDIR", FA + "ET_BG_tres_ocorrencias.png; " + FP + "FORMALIZACAO_3_D2_et_bg_17nov.png"),
 ("D4", "1 e 2", "A10", "bd_mstart/mclear/mlost/mcomp", "RES.DAT image_block/game_sharing", 8, "ミッション開始/成功/失敗/完了 + Start!/Success!/Failure!/Complete!", "(= JP)", "D2 v5; D1 v1", "candidatas provisórias", "confirmar (A10, avaliação visual específica)", "DECIDIR", F17 + "folhas (letreiros de missão)"),
 ("D5", "1 e 2", "A10", "FONTE.PGF (glifo Á)", "ISO /PSP_GAME/INSDIR/FONTE.PGF", 1, "—", "—", "acento do Á deslocado 2 px (3 px guardado)", "candidata provisória", "comparar com os outros acentuados e conferir em palavras (A10)", "DECIDIR", "—"),
 ("N1", "1", "CG (inglês do JP)", "image_event/CG201A.gim", "RES.DAT image_event/CG201A.gim + 7 cópias (pastas das cenas GIFG_0000A, HKYM_0000E, IYAN_0000E, JROC_0000E, KIFK_0000A, LAKA_0000, MGIM_0000)", 1, "Changing Perspective / Another Story if route", "(= JP)", "nenhum", "EXIBIDA: bloco 212 (posição 6 = índice 209) no início de 7 cenas de abertura de rota — GIFG_0000A, HKYM_0000E, IYAN_0000E, JROC_0000E, KIFK_0000A, LAKA_0000, MGIM_0000 (+ 7 cópias nas pastas dessas cenas). Correção de 22/11: a 1ª verificação só olhou o bloco 213", "LOCALIZAR (Mike, 22/11): 'Mudança de Perspectiva' / 'História Alternativa' — comparação apresentada antes da reconstrução", "LOCALIZAR", FA + "ampliacoes/letreiros_1x_5.png; contato/08_image_event_5.png (1128)"),
 ("N2", "1 e 2", "Título (inglês do JP)", "sg_title_disc.gim.gz", "RES.DAT image_title/image_title/sg_title_disc.gim.gz", 2, "Disc 1 / Disc 2", "(= JP)", "nenhum", "sem tratamento nem decisão", "decidir: 'Disco 1/2' ou manter", "LOCALIZAR", FA + "ampliacoes/objetos_texto_3x.png; contato/36_image_title_1.png (1326), 37 (3395)"),
 ("N3", "1", "Sistema (dados salvos)", "first.dat save/ICON0.PNG", "first.dat › save/ICON0.PNG", 1, "セーブデータ", "SAVE DATA", "nenhum (JP)", "nunca inventariado", "localizar 'DADOS DE SALVAMENTO' (nomenclatura do Mike, 22/11)", "LOCALIZAR", FA + "SISTEMA_D1_ICON0_PIC1_save.png"),
 ("N4", "1", "Sistema (dados salvos)", "first.dat save/ICON1.PNG", "first.dat › save/ICON1.PNG", 1, "インストールデータ (= INSDIR/ICON0 JP byte a byte)", "INSTALL DATA", "nenhum (JP)", "nunca inventariado", "decidir usar a mesma candidata APROVADA do ICON0 (JP idêntico) — sem redesenho", "DECIDIR", FA + "SISTEMA_D1_ICON0_PIC1_save.png"),
 ("N5", "2", "Sistema", "/PSP_GAME/INSDIR/ICON0.PNG (D2)", "ISO", 1, "インストールデータ", "SAVE DATA (erro do EN)", "nenhum (JP)", "nunca inventariado", "localizar 'DADOS DE INSTALAÇÃO' nas cores do D2 (mesma composição do aprovado do D1)", "LOCALIZAR", FA + "SISTEMA_D2_ICON0_PIC1_save.png"),
 ("N6", "2", "Sistema (dados salvos)", "first.dat save/ICON0.PNG, save/ICON1.PNG (D2)", "first.dat", 2, "セーブデータ / インストールデータ (ICON1 = INSDIR/ICON0 byte a byte)", "(= JP)", "nenhum (JP)", "nunca inventariados", "localizar 'DADOS DE SALVAMENTO'; ICON1 (インストールデータ) = 'DADOS DE INSTALAÇÃO'", "LOCALIZAR", FA + "SISTEMA_D2_ICON0_PIC1_save.png"),
 ("N7", "1 e 2", "Sistema (dados salvos)", "first.dat save/PIC1.PNG", "first.dat", 2, "(fundo; = PIC1 da ISO byte a byte)", "D1: créditos EN; D2: = JP", "nenhum", "3º destino do PIC1", "decidir se recebe a mesma candidata do PIC1 (a ferramenta A3 ainda não troca PNG dentro do first.dat)", "DECIDIR", FA + "SISTEMA_*"),
 ("N8", "2", "Fundo (título de segmento)", "image_bg/BG90A.gim", "RES.DAT image_bg", 1, "きりりん＆くろにゃん 劇場", "(= JP)", "nenhum", "sem decisão", "decidir: título de segmento × letreiro diegético", "DECIDIR", FA + "ampliacoes/letreiros_1x_3.png"),
 ("N9", "2", "Cut-in (objeto)", "CUT_PCUT06–10", "RES.DAT image_cutin + cópias em _EMAN_0006A/0011A/0020A/0021A/0023T", 5, "田村屋 …のポイントカード", "(= JP)", "nenhum", "sem decisão", "decidir: manter (diegético) ou localizar o título do cartão", "DECIDIR", FA + "ampliacoes/objetos_texto_3x.png"),
 ("N10", "2", "Ícone", "ORN199 (128 + 64×48)", "RES.DAT (só global)", 2, "槇島沙織", "(= JP)", "nenhum", "USO NÃO DETERMINADO: os ícones O.R.E. são todos globais (não há cópia por cena para nenhum), então a ausência de cópia não prova nada; o 199 fica fora da faixa dos Records do D2 (100–155)", "decidir: romanizar ou manter", "DECIDIR", FA + "ampliacoes/objetos_texto_3x.png"),
 ("N11", "1 e 2", "Minijogo (inglês do JP)", "bd_item1.gim", "RES.DAT image_block", 2, "1up", "(= JP)", "nenhum", "sem decisão", "decidir manter ou trocar (16 px)", "DECIDIR", FA + "ampliacoes/objetos_texto_3x.png"),
 ("N12", "1 e 2", "Interface (inglês do JP)", "image_main/sg_psp_button.gim; first.dat image_sharing/sg_button.gim", "RES.DAT, first.dat", 4, "START / SELECT", "(= JP)", "nenhum", "sem decisão registrada", "recomendação: manter (nomes dos botões físicos)", "DECIDIR", FA + "contato/33_image_main_2.png (1238); 47_first.dat_1.png"),
 ("N13", "1 e 2", "Vídeos", "D1 OIP_OP, OIP_ED; D2 OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA", "ISO /PSP_GAME/USRDIR/*.pmf", 5, "cartões de nome (OP) e créditos (ED) em JP", "(= JP)", "nenhum", "a auditoria de 17/11 não examinou os quadros", "decidir: manter (como o EN) ou legendar/reencodar", "DECIDIR", FA + "videos/*.png"),
 ("N14", "2", "Balões reservados", "9 balões (CKUR_0016TA/B/C, CKUR_0020TB/C, FAYA_0005TC, GSEN_0001TC, GSEN_0005TA, KIFK_0030TA)", "RES.DAT image_tukkomi + cópias", 9, "(falas)", "(falas em inglês)", "nenhum (JP)", "reservados na Fase 14", "decisão de conteúdo (já conhecida)", "DECIDIR", FA + "contato/46_image_tukkomi_1.png"),
 ("R1", "2", "Registro", "linha 520 do manifesto (D2 et_bg.gim.gz)", "—", 0, "—", "—", "—", "o texto de aprovação dessa linha é o do D1 ('CANDIDATA — D1 (20/11, aprovada…')", "corrigir o texto do registro (não autorizado ainda)", "REGISTRO", "—"),
]
CAMPOS = ["id", "disco", "grupo", "recurso", "caminho_no_jogo", "arquivos", "conteudo_jp", "en", "pt_atual", "estado", "decisao_ou_trabalho", "tipo_trabalho", "folhas"]


def main():
    o = P / "PENDENCIAS_GRAFICAS_22NOV.tsv"
    with open(o, "w", encoding="utf-8", newline="") as fo:
        w = csv.writer(fo, delimiter="\t", lineterminator="\n"); w.writerow(CAMPOS); w.writerows(L)
    import collections
    c = collections.Counter(x[11] for x in L); a = collections.Counter(); [a.update({x[11]: x[5]}) for x in L]
    print(o, len(L), "itens", dict(c), "arquivos por tipo", dict(a))


if __name__ == "__main__":
    main()
