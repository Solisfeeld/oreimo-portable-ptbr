#!/usr/bin/env python3
"""AUDITORIA GRÁFICA (22/11) — PASSO 5: classificação final de CADA recurso gráfico dos 2 discos.

Entradas: dados/cobertura_d{n}.tsv (recursos + cobertura medida), manifesto 22/11, PNGs das candidatas, e as ANOTAÇÕES DA CONFERÊNCIA
VISUAL (regras abaixo, escritas a partir das 48 folhas de contato, das ampliações 1:1/3× e das folhas de vídeo). Recurso sem cobertura
e sem anotação = conferido visualmente, SEM texto.
Classes (uma por recurso):
  SEM_TEXTO · INTEGRADO (D1: a entrega de 01/11 já tem a versão final) · APROVADO_NAO_INTEGRADO · AGUARDANDO_APROVACAO ·
  MANTIDO_DECISAO (decisão documentada: marcas-d'água, ícones O.R.E., texto diegético, logotipos…) · EN_RESIDUAL · JP_RESIDUAL ·
  DUVIDOSO (precisa de decisão do Mike)
Saída: dados/classificacao_d{n}.tsv, dados/numeros.json
"""
import csv, hashlib, io, json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); A = Path(__file__).resolve().parent.parent; D = A / "dados"
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(ROOT / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3"))
import enumerar as E  # noqa: E402
import sobrepor_manifesto as S  # noqa: E402
MAN = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV.tsv"

# ---------------------------------------------------------------- anotações da conferência visual
# (discos, regex sobre a chave, campos) — campos: ingles_jp (o JP já tem inglês), texto, classe forçada p/ recurso SEM cobertura, motivo
R = []


def regra(discos, rx, texto, ingles_jp=False, classe=None, motivo=""):
    R.append((discos, re.compile(rx), dict(texto=texto, ingles_jp=ingles_jp, classe=classe, motivo=motivo)))


DIEG = "texto diegético da arte (placa/letreiro/objeto) — regra documentada em FORMATOS.md §imagens: 'mantidos de propósito'"
LOGO = "logotipo/marca/copyright — regra documentada (FORMATOS.md: logotipos e copyright mantidos)"
ORE1 = "ícone O.R.E. do D1 com texto na arte — decisão do Mike 25/10: ícones de palavra-chave ficam originais (exceto ORN99)"
ORE2 = "ícone de Record do D2 que o EN não traduziu — mantido como os demais (decisão: só os 12 que o EN mudou)"
MD = "marca-d'água em inglês já no JP — decisão documentada (FORMATOS.md; RECURSOS_AINDA_EM_JAPONES.tsv: mantidas)"
# inglês do próprio JP com função de interface (todos COBERTOS: traduzidos por decisão de 23/10 ou do 17/11)
for rx, t in [(r"(^|/)sg_auto_skip\.gim$", "skip mode / auto mode"), (r"sg_start\.gim\.gz$", "push start button"), (r"(sg_new|al_new)\.gim(\.gz)?$", "NEW"),
              (r"(^|/)sg_go\.gim(\.gz)?$", "Go"), (r"(^|/)sg_page\.gim(\.gz)?$", "page"), (r"sg_hint_(good|bad)\.gim$", "Good!! / BAD!"),
              (r"(^|/)os_icon\.gim$", "SELECT / SET? / SET!!"), (r"image_main/ORN99\.gim$", "WARNING!"), (r"bd_m(start|clear|lost|comp)\.gim$", "ミッション… + Start!/Success!/Failure!/Complete!"),
              (r"bd_tmenu\.gim$", "スタート/ヘルプ/やめる + Start/Help/Exit"), (r"bd_pmenu\.gim$", "つづける… + Continue/Chara select/Title/Next/Retry"),
              (r"sg_title_select\.gim\.gz$", "つづきから… + Continue/Initial start/Install/Extras/Option/Data integration"),
              (r"CUT_PCUT0[345]\.gim$", "ツーショット開始/終了, 緊急回避!? + Two shot start/end, Urgent evasion!?"), (r"CUT_ORN\d+\.gim$", "Get! (+ arte do ícone)"),
              (r"image_event/CG3(0[1-9]|1[01])A\.gim$", "Changing Perspective / … View / Another Story if route"), (r"bd_tbg\.gim$", "着せ替えブロック崩し (logotipo) + kise kae block kuzushi"),
              (r"bd_gbg\.gim$", "block / 残")]:
    regra("12", rx, t, ingles_jp=True)
regra("2", r"bd_sbg\.gim$", "block / 残 (fundo do placar)", ingles_jp=True)
regra("12", r"image_main/(bg_bg|fl_bg|ld_bg|om_bg|op_bg|sv_bg|sy_bg)\.gim$", "Backlog/Flowchart/Load/O.R.E.List/Option/Save/System (marca-d'água)", True, "MANTIDO_DECISAO", MD)
regra("12", r"image_title/image_title/(al_bg|mu_bg|sn_bg|os_bg)\.gim\.gz$", "Album/Music/Scene/Omake Scenario (marca-d'água)", True, "MANTIDO_DECISAO", MD)
regra("12", r"sg_title_disc\.gim\.gz$", "Disc 1 / Disc 2 (título)", True, "EN_RESIDUAL", "inglês do próprio JP na tela de título, sem tratamento nem decisão registrada")
regra("12", r"bd_item1\.gim$", "1up (item do minijogo)", True, "DUVIDOSO", "inglês do JP num item de 16 px; a ajuda PT já diz 'Ganha uma raquete extra' — decidir manter ou trocar")
regra("12", r"(^|/)sg_psp_button\.gim$|first.dat:image_sharing/sg_button\.gim$|image_sharing/sg_button\.gim$", "START / SELECT (nomes dos botões do PSP)", True, "DUVIDOSO",
      "nomes dos botões físicos (recomendação: manter, como no menu do PSP) — sem decisão registrada")
regra("12", r"image_sharing/tt_(bannamu|banpre|cri|guyzware)\.gim$", "BANDAI NAMCO Games / BANPRESTO / CRIWARE / guyzware", True, "MANTIDO_DECISAO", LOGO)
regra("12", r"tt_copyright\.gim\.gz$", "© 伏見つかさ/アスキー・メディアワークス/OIP ©2012 NBGI", True, "MANTIDO_DECISAO", LOGO)
regra("12", r"sg_title_logo\.gim\.gz$", "logotipo do título (JP)", False, "MANTIDO_DECISAO", LOGO)
regra("12", r"^/PSP_GAME/ICON0\.PNG$", "logotipo do título (sem legenda)", False, "MANTIDO_DECISAO", LOGO)
regra("12", r"(sg_number|bd_blno|bd_zano)\.gim$", "algarismos 0–9", False, "SEM_TEXTO", "algarismos (nada a traduzir)")
regra("2", r"os(0[89]|1[0-4])\.gim\.gz$", "???", False, "MANTIDO_DECISAO", "'???' igual em qualquer idioma (RECURSOS_AINDA_EM_JAPONES.tsv)")
# D1
regra("1", r"image_event/CG201A\.gim$", "Changing Perspective / Another Story if route", True, "EN_RESIDUAL",
      "cartão de troca de ponto de vista do D1 (mesma função da CG302A do D2, cor verde do D1); EXIBIDA: bloco 212 (posição 6 = índice 209) no início de 7 cenas de abertura de rota — GIFG_0000A, HKYM_0000E, IYAN_0000E, JROC_0000E, KIFK_0000A, LAKA_0000, MGIM_0000 (+ 7 cópias nas pastas dessas cenas). Correção de 22/11: a 1ª verificação só olhou o bloco 213")
for k, t, en in [(1, "シスカリプス ゲーム大会 (logotipo)", False), (7, "合格祈願 (ema)", False), (8, "勝率UP!", True), (9, "宇宙のラジ館 秋葉原 (loja)", False), (10, "mate / Your dream space. (marca)", True),
                 (11, "SIS×SIS (logotipo)", True), (17, "Heian Animation (marca)", True), (19, "京都", False), (22, "兄だろ?", False), (28, "carimbo (本物)", False), (29, "NEW", True),
                 (37, "俺 / 妹・黒猫", False), (41, "orz", True), (43, "(@ω@)b", True), (46, "×3", False), (50, "メルル (revista)", False), (58, "妹EX (revista)", True), (63, "Photobook", True), (64, "俺の妹がこんなに… (título manuscrito)", False)]:
    regra("1", rf"image_ornament/ORN{k:02d}\.gim$", t, en, "MANTIDO_DECISAO", ORE1)
    regra("1", rf"image_main/ORN{k - 1:02d}\.gim$", t + " (64×48)", en, "MANTIDO_DECISAO", ORE1)
regra("1", r"image_main/ORN66\.gim$", "シスカリプス (logotipo)", False, "MANTIDO_DECISAO", ORE1)
regra("1", r"image_main/ORN00\.gim$", "シスカリプス ゲーム大会 (64×48)", False, "MANTIDO_DECISAO", ORE1)
# D2
for k, t in [(133, "田村屋 …のポイントカード (cartão)"), (134, "恋占いの石 (pedra/amuleto)"), (143, "煩悩 ×N (padrão de kanji)")]:
    regra("2", rf"image_ornament/ORN{k}\.gim$|image_main/ORN{k}\.gim$", t, False, "MANTIDO_DECISAO", ORE2)
regra("2", r"image_ornament/ORN199\.gim$|image_main/ORN199\.gim$", "槇島沙織 (nome em cartão)", False, "DUVIDOSO",
      "nome próprio em JP; USO NÃO DETERMINADO: os ícones O.R.E. são todos globais (não há cópia por cena para nenhum), então a ausência de cópia não prova nada; o 199 fica fora da faixa dos Records do D2 (100–155); decidir romanizar ou manter")
regra("2", r"CUT_PCUT(0[6-9]|10)\.gim$", "田村屋 …のポイントカード (cartão de pontos, cut-in)", False, "DUVIDOSO",
      "objeto diegético, mas é o FOCO de um cut-in exibido (cenas _EMAN_0006A/0011A/0020A/0021A/0023T); o EN manteve; decidir")
regra("2", r"CUT_PCUT11\.gim$", "MAD CITY (logotipo diegético)", True, "MANTIDO_DECISAO", DIEG + " · sem cópia em cena")
regra("2", r"CUT_PCUT011\.gim$|CUT_PCUT010\.gim$", "capa/cartão com logotipo (diegético)", False, "MANTIDO_DECISAO", DIEG)
regra("2", r"image_bg/BG90A\.gim$", "きりりん＆くろにゃん 劇場 (palco)", False, "DUVIDOSO",
      "letreiro do palco é o TÍTULO de um segmento do jogo (não placa qualquer); o EN manteve; decidir")
regra("2", r"image_tukkomi/(CKUR_0016T[ABC]|CKUR_0020T[BC]|FAYA_0005TC|GSEN_0001TC|GSEN_0005TA|KIFK_0030TA)\.gim$", "balão de réplica (conteúdo reservado)", False,
      "JP_RESIDUAL", "reservado na Fase 14 (decisão de conteúdo do Mike pendente)")
# diegéticos dos fundos e CGs (conferidos em 1:1)
for d, rx, t, en in [("12", r"image_bg/BG05C", "エリール (detergente)", False), ("12", r"image_bg/BG2[0-1][AB]", "letreiros/faixas da rua e da estação", False),
                     ("12", r"image_bg/BG23[ABE]", "カシャポン, POPO (loja)", True), ("12", r"image_bg/BG24[AB]", "letreiros de lojas", False),
                     ("12", r"image_bg/BG25[AB]", "faixas/banners", False), ("12", r"image_bg/BG26A", "preços 1冊 1500円 (evento de doujinshi)", False),
                     ("12", r"image_bg/BG27A", "cartazes", False), ("12", r"image_bg/BG29A", "sinalização da estação", False), ("12", r"image_bg/BG30A", "お茶屋, そば うどん", False),
                     ("12", r"image_bg/BG31A", "lanternas do santuário", False), ("12", r"image_bg/BG32C", "フロント FRONT", True), ("12", r"image_bg/BG33[AB]", "千客万来", False),
                     ("12", r"image_bg/BG35A", "letreiros de lojas (mitee…)", True), ("12", r"image_bg/BG37A", "EXIT (saída) e capas", True),
                     ("12", r"image_bg/BG38[A-D]", "plaquinha 桐乃 na porta", False), ("2", r"image_bg/BG30A1", "お茶屋, そば うどん", False),
                     ("2", r"image_bg/BG58[ABC]", "cartazes do clube", False), ("2", r"image_bg/BG63[AC]", "BARA (parque)", True), ("2", r"image_bg/BG64[A-G]", "letreiros da galeria comercial", False),
                     ("12", r"image_event/CG017[AB]", "Sof… (loja)", True), ("12", r"image_event/CG018[AB]", "letreiro amarelo da loja", False),
                     ("12", r"image_event/CG020[A-C]", "plaquinha 桐乃", False), ("12", r"image_event/CG021A", "caixas de jogos", False), ("12", r"image_event/CG024[A-C]", "faixa do evento", False),
                     ("12", r"image_event/CG033A", "新刊あり (aviso)", False), ("12", r"image_event/CG037C", "Podcasts/Extras/Setting/Shuffle Songs (player)", True),
                     ("12", r"image_event/CG084[A-E]", "AVIO (marca do notebook)", True), ("12", r"image_event/CG13[0-5][A-K]", "tela do jogo しすしす (~6 px; falas traduzidas no diálogo)", False),
                     ("2", r"image_event/CG234A", "COMIC INUNOANA (loja)", True), ("2", r"image_event/CG244[A-F]", "誠 (letreiro)", False), ("2", r"image_event/CG258[A-C]", "努力 (cartazes)", False)]:
    regra(d, rx + r"\.gim$", t, en, "MANTIDO_DECISAO", DIEG)
# first.dat (PNG dos dados salvos) e vídeos — recursos fora dos GIM
EXTRA = {"1": [("first.dat:save/ICON0.PNG", "セーブデータ (EN: SAVE DATA)", False, "JP_RESIDUAL", "ícone dos DADOS SALVOS; o EN traduziu; nunca entrou em inventário/manifesto", 1),
               ("first.dat:save/ICON1.PNG", "インストールデータ (EN: INSTALL DATA)", False, "JP_RESIDUAL", "= /PSP_GAME/INSDIR/ICON0.PNG JP byte a byte (múltiplo destino da candidata aprovada do ICON0); o EN traduziu", 1),
               ("first.dat:save/PIC1.PNG", "fundo (= PIC1 da ISO byte a byte)", False, "DUVIDOSO", "3º destino do mesmo PIC1 (fundo dos dados salvos); o EN pôs os créditos aqui também — decidir", 1),
               ("USRDIR/OIP_OP.pmf", "abertura: logotipo + cartões de nome 高坂桐乃, 黒猫, 沙織・バジーナ, 田村麻奈実, 新垣あやせ", False, "DUVIDOSO", "texto JP nos quadros (nomes); o EN manteve; legendar exigiria reencodar como GEB01/02", 1),
               ("USRDIR/OIP_ED.pmf", "encerramento: créditos da equipe em JP + 'Produced by 株式会社バンダイナムコゲームス'", False, "DUVIDOSO", "créditos em JP nos quadros; o EN manteve", 1),
               ("USRDIR/OIP_GEB01.pmf", "God Eater Burst: HUD (Kyousuke/S.Vageena/BLACK CAT, リスポーンまで あと N) + falas", True, "INTEGRADO", "legenda PT aprovada (24/10), na entrega", 1),
               ("USRDIR/OIP_GEB02.pmf", "idem", True, "INTEGRADO", "legenda PT aprovada (24/10), na entrega", 1),
               ("INSDIR/FONTE.PGF (glifo Á)", "fonte do jogo", False, "AGUARDANDO_APROVACAO", "A10: acento do Á deslocado 2 px (candidata provisória)", 1),
               ("USRDIR/envpsp.dat (HUD do quebra-blocos)", "registros int32 das vidas/contador", False, "APROVADO_NAO_INTEGRADO", "PATCHES_BINARIOS 17/11 (D1: só simulação — minijogo sem acesso no D1)", 1)],
         "2": [("first.dat:save/ICON0.PNG", "セーブデータ (o EN manteve o JP)", False, "JP_RESIDUAL", "ícone dos DADOS SALVOS; nunca entrou em inventário/manifesto", 1),
               ("first.dat:save/ICON1.PNG", "インストールデータ (o EN manteve o JP)", False, "JP_RESIDUAL", "= /PSP_GAME/INSDIR/ICON0.PNG JP byte a byte", 1),
               ("first.dat:save/PIC1.PNG", "fundo (= PIC1 da ISO byte a byte)", False, "DUVIDOSO", "3º destino do mesmo PIC1 (fundo dos dados salvos; o EN do D2 NÃO o trocou) — decidir", 1),
               ("USRDIR/OIP_OP.pmf", "abertura: cartões de nome 高坂桐乃, 黒猫, 槇島沙織, 田村麻奈実, 新垣あやせ, 来栖加奈子, 赤城瀬菜", False, "DUVIDOSO", "texto JP nos quadros; o EN manteve", 1),
               ("USRDIR/OreImo_BS_ED2.pmf", "créditos em JP", False, "DUVIDOSO", "créditos em JP nos quadros; o EN manteve", 1),
               ("USRDIR/OreImo_BS_ED_KA.pmf", "créditos em JP + 「めてお☆いんぱくと」", False, "DUVIDOSO", "créditos/título da música em JP; o EN manteve", 1),
               ("INSDIR/FONTE.PGF (glifo Á)", "fonte do jogo", False, "AGUARDANDO_APROVACAO", "A10", 1),
               ("USRDIR/envpsp.dat (HUD do quebra-blocos)", "registros int32 das vidas/contador", False, "APROVADO_NAO_INTEGRADO", "PATCHES_BINARIOS 17/11 (VISTO H32/H33)", 1)]}
ISO = {("1", "/PSP_GAME/INSDIR/ICON0.PNG"): ("インストールデータ → DADOS DE INSTALAÇÃO", "APROVADO_NAO_INTEGRADO", "manifesto 22/11 (destino corrigido)"),
       ("2", "/PSP_GAME/INSDIR/ICON0.PNG"): ("インストールデータ (o EN pôs, por engano, SAVE DATA)", "JP_RESIDUAL", "ícone dos DADOS DE INSTALAÇÃO do D2: nunca entrou em inventário/manifesto"),
       ("1", "/PSP_GAME/PIC1.PNG"): ("fundo; o EN pôs créditos", "AGUARDANDO_APROVACAO", "candidata de créditos PT (manifesto)"),
       ("1", "/PSP_GAME/INSDIR/PIC1.PNG"): ("fundo; o EN pôs créditos", "AGUARDANDO_APROVACAO", "linha-irmã acrescentada em 22/11"),
       ("2", "/PSP_GAME/PIC1.PNG"): ("fundo; o EN pôs créditos", "AGUARDANDO_APROVACAO", "candidata de créditos PT (manifesto)"),
       ("2", "/PSP_GAME/INSDIR/PIC1.PNG"): ("fundo; o EN pôs créditos", "AGUARDANDO_APROVACAO", "linha-irmã acrescentada em 22/11")}


def anot(d, chave):
    for ds, rx, c in R:
        if d in ds and rx.search(chave):
            return c
    return None


def px_png(p):
    a = np.array(Image.open(p).convert("RGBA")); return E.px_hash(a)


def main():
    man = list(csv.DictReader(open(MAN, encoding="utf-8"), delimiter="\t"))
    numeros = {}
    jp1 = {r["chave"]: r["px_jp"] for r in csv.DictReader(open(D / "recursos_d1.tsv", encoding="utf-8"), delimiter="\t")}
    d2ui = {q.name[:-4].replace("@", "/") for q in (ROOT / "build/imagens/disco2/pt_ui").glob("*.png")}
    classe_d1 = {}
    for d in "12":
        rows = list(csv.DictReader(open(D / f"cobertura_d{d}.tsv", encoding="utf-8"), delimiter="\t"))
        out = []
        for r in rows:
            if r["ocorrencias"] == "0":         # só existe no EN (TKD0080E do D1)
                out.append(dict(disco=d, chave=r["chave"], categoria=r["categoria"], ocorrencias=0, classe="SEM_TEXTO", texto="(só existe no EN; o JP não tem)", motivo="fora do jogo JP")); continue
            a = anot(d, r["chave"]); tem_man = bool(r["manifesto"]); tem_cons = r["construtor"] == "True"
            reuso_d1 = False
            if d == "2" and tem_cons:                       # o construtor do D2 só reaproveita a imagem do D1 se o JP for idêntico (imagens_pt._so_identicas)
                partes = r["chave"].split("/"); proprio = partes[-1] in d2ui or f"{partes[0]}/{partes[-1]}" in d2ui
                reuso_d1 = not proprio and jp1.get(r["chave"]) == r["px_jp"]
                tem_cons = proprio or reuso_d1
            o = dict(disco=d, chave=r["chave"], categoria=r["categoria"], ocorrencias=int(r["ocorrencias"]), en_difere=r["en_difere"],
                     ingles_jp=bool(a and a["ingles_jp"]), texto=(a or {}).get("texto", ""), manifesto=r["manifesto"], construtor=tem_cons, pt_build=r["pt_build"])
            if r["chave"].endswith("bd_thelp01.gim"):
                o.update(texto="ajuda do minijogo (10 linhas)", classe="AGUARDANDO_APROVACAO",
                         motivo="ESCOLHA PENDENTE: PT atual (construtor" + ("; na entrega 01/11" if d == "1" else "; na F14") + ") × corrigida 20/11; sem linha no manifesto")
                out.append(o); continue
            if r["arquivo"] == "ISO" and (d, r["chave"]) in ISO:
                t, c, m = ISO[(d, r["chave"])]; o.update(texto=t, classe=c, motivo=m); out.append(o); continue
            if tem_man:
                linhas = [x.split(":") for x in r["manifesto"].split(";")]
                estados = {e for _, e in linhas}
                cands = [man[int(n) - 2] for n, _ in linhas]
                if d == "1" and r["px_entrega_d1"] and all(px_png(c["caminho_completo"]) == r["px_entrega_d1"] for c in cands if c["recurso"] != "FONTE.PGF (glifo Á)"):
                    o.update(classe="INTEGRADO", motivo="a entrega de 01/11 já tem exatamente a candidata do manifesto")
                elif "pendente" in estados:
                    o.update(classe="AGUARDANDO_APROVACAO", motivo="manifesto 22/11: " + "; ".join(c["aprovacao_visual"][:70] for c in cands))
                else:
                    o.update(classe="APROVADO_NAO_INTEGRADO", motivo=("a entrega tem versão ANTERIOR; " if d == "1" and r["px_entrega_d1"] != r["px_jp"] else "") +
                             "manifesto 22/11 aprovado")
                o["texto"] = o["texto"] or "(texto traduzido — ver manifesto)"
            elif tem_cons and reuso_d1 and classe_d1.get(r["chave"]) in ("INTEGRADO", "APROVADO_NAO_INTEGRADO"):
                o.update(classe="APROVADO_NAO_INTEGRADO", motivo="mesma imagem PT do D1 (" + classe_d1[r["chave"]].lower() + " no D1); JP idêntico nos 2 discos")
                o["texto"] = o["texto"] or "(texto traduzido — imagem do D1)"
            elif tem_cons:
                if d == "1" and r["pt_build"]:
                    o.update(classe="INTEGRADO", motivo="imagem do construtor oficial, já na entrega de 01/11")
                else:
                    o.update(classe="AGUARDANDO_APROVACAO", motivo="só o construtor gera (F14); sem linha aprovada no manifesto")
                o["texto"] = o["texto"] or "(texto traduzido pelo construtor)"
            elif r["pt_build"]:
                o.update(classe="AGUARDANDO_APROVACAO", motivo="PT só no build " + r["pt_build"] + " (sem manifesto/construtor)")
            elif a and a["classe"]:
                o.update(classe=a["classe"], motivo=a["motivo"])
            elif a:
                o.update(classe="DUVIDOSO", motivo="texto anotado sem cobertura nem decisão")
            else:
                o.update(classe="SEM_TEXTO", motivo="conferido visualmente: sem texto")
            out.append(o)
        for nome, t, en, c, m, n in EXTRA[d]:
            out.append(dict(disco=d, chave=nome, categoria="vídeo" if nome.endswith(".pmf") else ("first.dat:save" if "save/" in nome else "outro"), ocorrencias=n,
                            en_difere="", ingles_jp=en, texto=t, classe=c, motivo=m))
        if d == "1":
            classe_d1.update({x["chave"]: x["classe"] for x in out})
        with open(D / f"classificacao_d{d}.tsv", "w", encoding="utf-8", newline="") as fo:
            campos = []
            for x in out:
                campos += [k for k in x if k not in campos]
            w = csv.DictWriter(fo, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
        import collections
        cl = collections.Counter(x["classe"] for x in out)
        com_texto = [x for x in out if x["classe"] != "SEM_TEXTO"]
        numeros[d] = dict(recursos=len(out), ocorrencias=sum(int(x["ocorrencias"]) for x in out), examinados=len(out),
                          com_texto=len(com_texto), ingles_no_jp=sum(bool(x.get("ingles_jp")) for x in out),
                          ingles_no_jp_identico_en=sum(bool(x.get("ingles_jp")) and x.get("en_difere") == "False" for x in out),
                          en_mudou=sum(x.get("en_difere") == "True" for x in out),
                          classes=dict(cl), multi_ocorrencia=sum(int(x["ocorrencias"]) > 1 for x in out))
        print(d, json.dumps(numeros[d], ensure_ascii=False))
    json.dump(numeros, open(D / "numeros.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
