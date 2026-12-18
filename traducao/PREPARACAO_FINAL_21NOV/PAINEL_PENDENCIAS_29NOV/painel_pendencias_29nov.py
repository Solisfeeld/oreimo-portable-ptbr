#!/usr/bin/env python3
"""Painel de visualização das pendências gráficas que NÃO são candidatas prontas (29/11, pedido do Mike). Só monta imagens já existentes
(ZIP OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip, lido sem extrair, + folhas existentes); nada é reconstruído nem alterado.
PAINEL_1: sem tradução (dependem de decisão traduzir × manter). PAINEL_2: defeito real · candidatas rejeitadas · recuo · escolha de versão."""
import io, zipfile
from pathlib import Path
from PIL import Image
T = Path(__file__).resolve().parents[2]                     # traducao/
from PIL import ImageDraw, ImageFont
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)


def txt(lin, fonte=FT, cor=(0, 0, 0), larg=1500):      # mesmos utilitários de folha_icones_disco_v1u.py (sem dependência de cv2)
    h = sum(fonte.getbbox(t or " ")[3] + 6 for t in lin); im = Image.new("RGB", (larg, h + 6), "white"); d = ImageDraw.Draw(im); y = 3
    for t in lin:
        d.text((8, y), t, font=fonte, fill=cor); y += fonte.getbbox(t or " ")[3] + 6
    return im


def pilha(ims, gap=10, fundo="white"):
    W = max(i.width for i in ims); H = sum(i.height for i in ims) + gap * (len(ims) - 1); o = Image.new("RGB", (W, H), fundo); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.height + gap
    return o


def lado(ims, gap=14, fundo="white"):
    H = max(i.height for i in ims); W = sum(i.width for i in ims) + gap * (len(ims) - 1); o = Image.new("RGB", (W, H), fundo); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.width + gap
    return o

AQUI = Path(__file__).resolve().parent; Z = zipfile.ZipFile(T / "PREPARACAO_FINAL_21NOV/OREIMO_PENDENCIAS_GRAFICAS_22NOV.zip"); P = "OREIMO_PENDENCIAS_GRAFICAS_22NOV/"
FUNDO = (150, 150, 150)


def zimg(pasta, nome):
    n = [x for x in Z.namelist() if x.startswith(P + pasta) and x.endswith("/" + nome)]; assert len(n) == 1, (pasta, nome, n)
    return Image.open(io.BytesIO(Z.read(n[0]))).convert("RGBA")


def esc(im, e):
    if e != 1:
        im = im.resize((round(im.width * e), round(im.height * e)), Image.NEAREST if e >= 1 else Image.LANCZOS)
    f = Image.new("RGBA", im.size, FUNDO + (255,)); f.alpha_composite(im); return f.convert("RGB")


def cel(im, rotulo, e):
    i = esc(im, e); return pilha([txt([rotulo], FT, larg=max(i.width, FT.getbbox(rotulo)[2] + 16)), i], 2)


def item(titulo, linhas, ims):
    cab = txt([titulo] , FB, larg=1700); nota = txt(linhas, FT, larg=1700)
    return pilha([cab, nota] + ([lado(ims, 16)] if ims else []), 4)


A = "A_SEM_TRADUCAO_OU_DECISAO/"; B = "B_PRECISA_CORRECAO/"
p1 = [txt(["PAINEL 1 — IMAGENS SEM TRADUÇÃO (dependem da decisão traduzir × manter; nenhuma tem candidata) — 29/11"], FB, larg=1700),
      txt(["Montado só com os originais do ZIP de 22/11 (fundo cinza = transparência). Escalas: 3× (≤ 64 px), 2× (128 px), 1× (512 px). "
           "Nada foi traduzido ou reconstruído."], FT, larg=1700)]
for d, pa, pb in (("D1", "D1/01_bd_item1___1up__", "D1/02_START_SELECT__sg_psp_button___first_dat_sg_button_"),
                  ("D2", "D2/03_bd_item1___1up__", "D2/04_START_SELECT__sg_psp_button___first_dat_sg_button_")):
    p1.append(item(f"1 · bd_item1 '1up' ({d}) + 2 · START/SELECT ({d})",
                   ["bd_item1: inglês do próprio JP num item de 16 px (a ajuda PT já diz 'Ganha uma raquete extra') — decidir manter ou trocar.",
                    "START/SELECT: nomes dos botões físicos do PSP — orientação provisória: manter (confirmar)."],
                   [cel(zimg(A + pa, "JP_bd_item1.png"), "bd_item1 JP 3×", 3), cel(zimg(A + pb, "JP_sg_psp_button.png"), "sg_psp_button JP 3×", 3),
                    cel(zimg(A + pb, "JP_sg_button.png"), "first.dat sg_button JP 3×", 3)]))
p1.append(item("3 · Vídeos — D1: OIP_OP, OIP_ED · D2: OIP_OP, OreImo_BS_ED2, OreImo_BS_ED_KA",
               ["Texto JP nos quadros (nomes; créditos); o EN manteve. Decidir manter ou legendar (exige reencodar). Sem quadro no ZIP."], []))
p1.append(item("4 · BG90A (D2) — palco 'きりりん＆くろにゃん 劇場'",
               ["Letreiro que é o título de um segmento; o EN manteve. Decidir: título de segmento (traduzir) × letreiro diegético (manter)."],
               [cel(zimg(A + "D2/07_", "JP_BG90A.png"), "BG90A JP 1×", 1)]))
p1.append(item("5 · CUT_PCUT06–10 (D2) — cartão de pontos 田村屋",
               ["Objeto diegético, mas é o foco do cut-in; o EN manteve. Decidir manter ou localizar o título do cartão."],
               [cel(zimg(A + "D2/08_", f"JP_CUT_PCUT{n:02d}.png"), f"PCUT{n:02d} JP 2×", 2) for n in range(6, 11)]))
p1.append(item("6 · ORN199 (D2) — cartão 槇島沙織 (image_ornament 128×128) + ícone image_main 64×48",
               ["Nome próprio em JP; uso no jogo não determinado. Decidir romanizar ou manter. Atenção: o ZIP de 22/11 só traz o image_main 64×48, que é um",
                "ícone 'WARNING!' (inglês do próprio JP, sem o nome); o cartão com o nome é o image_ornament 128×128, mostrado aqui a partir da extração JP do D2."],
               [cel(Image.open(T.parent / "build/imagens/disco2/jp/image_ornament__ORN199.gim.png").convert("RGBA"), "image_ornament JP 2×", 2),
                cel(zimg(A + "D2/09_", "JP_ORN199.png"), "image_main JP 3× (o do ZIP)", 3)]))
bal = ["CKUR_0016TA", "CKUR_0016TB", "CKUR_0016TC", "CKUR_0020TB", "CKUR_0020TC", "FAYA_0005TC", "GSEN_0001TC", "GSEN_0005TA", "KIFK_0030TA"]
lin = [lado([txt([b], FT, larg=150), cel(zimg(A + "D2/10_", f"JP_{b}.png"), "JP", 1), cel(zimg(A + "D2/10_", f"EN_{b}.png"), "EN", 1)], 12) for b in bal]
p1.append(pilha([item("7 · 9 balões de réplica reservados (D2, image_tukkomi)",
                      ["Reservados na Fase 14: o conteúdo PT depende da sua decisão (tukkomi.tsv); só depois se compõe. JP × EN a 1×."], []), pilha(lin, 6)], 4))

p2 = [txt(["PAINEL 2 — DEFEITO REAL · CANDIDATAS REJEITADAS · RECUO · ESCOLHA DE VERSÃO — 29/11"], FB, larg=1700),
      txt(["Montado só com imagens do ZIP de 22/11 e folhas existentes (reduzidas aqui; o caminho da folha original vai em cada item). Nada refeito."], FT, larg=1700)]
p2.append(item("DEFEITO REAL · et_bg (D2, Extras) — PRECISA CORREÇÃO",
               ["A PT de 17/11 está fora do padrão aprovado em 20/11 (fonte de pixel + '_' como o et_bg2). Decisão de 22/11: seguir o padrão, preservando o fundo,",
                "sem aproveitar o lettering do EN. Refazer SÓ com autorização específica. Folha: ZIP B_PRECISA_CORRECAO/D2/11_et_bg__Extras_/FOLHA_et_bg_D2_17nov.png"],
               [cel(zimg(B + "D2/11_", n), r, 1) for n, r in (("JP_et_bg.gim.png", "JP 1×"), ("EN_et_bg.gim.png", "EN 1×"), ("PT_candidata_17nov_et_bg.png", "PT 17/11 (fora do padrão) 1×"))]))
o = B + "D2/12_"
p2.append(item("CANDIDATAS REJEITADAS · ORN100 / ORN101 (D2, Records)",
               ["PT do construtor (Fase 14); você discordou em 04/11. Não é imagem sem tradução: decidir aprovar como estão ou pedir refação."],
               [cel(zimg(o, f"JP_ORN{n}.png"), f"ORN{n} JP 3×", 3) for n in (100, 101)] + [cel(zimg(o, f"EN_ORN{n}.png"), f"ORN{n} EN 3×", 3) for n in (100, 101)]
               + [cel(zimg(o, f"PT_F14_image_main_ORN{n}.png"), f"ORN{n} PT pequeno 3×", 3) for n in (100, 101)]
               + [cel(zimg(o, f"PT_F14_image_ornament_ORN{n}.png"), f"ORN{n} PT 128 2×", 2) for n in (100, 101)]))
F = T / "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN126_recuo.png"
p2.append(item("PROBLEMA DE RECUO · ORN126 'Garotas otaku, unidas!' (D2, 3 arquivos)",
               ["Texto aprovado em 18/11; falta só escolher o recuo da linha. Folha existente (reduzida a 50 %): IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/ORN126_recuo.png",
                "(+ ORN126_recuo_EN_fim_12x.png). À parte: o nome no texto do jogo ainda é 'Garotas Otaku, Juntem-se!' (envpsp 2676) — decisão pendente."],
               [cel(Image.open(F).convert("RGBA"), "ORN126_recuo.png (50 %)", 0.5)]))
F = T / "AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png"
p2.append(item("ESCOLHA DE VERSÃO · bd_thelp01 (D1 e D2, ajuda do minijogo)",
               ["Não falta tradução: há PT (construtor, na ISO entregue do D1) e versões para escolher. Folha existente (reduzida a 62 %):",
                "AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png. Depois da escolha: 2 linhas no manifesto (D1 e D2)."],
               [cel(Image.open(F).convert("RGBA"), "BD_THELP01_escolha.png (62 %)", 0.62)]))
for nome, bl in (("PAINEL_1_SEM_TRADUCAO_29nov.png", p1), ("PAINEL_2_DEFEITO_REJEITADAS_RECUO_ESCOLHA_29nov.png", p2)):
    f = pilha(bl, 22); f.save(AQUI / nome); print(nome, f.size)
