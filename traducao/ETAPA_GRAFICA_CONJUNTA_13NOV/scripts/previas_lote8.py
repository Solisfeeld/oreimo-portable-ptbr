#!/usr/bin/env python3
"""Lote 8: prévias para a avaliação geral (PREVIAS_PARA_AVALIACAO/LOTE_08). Cada folha: JP × EN (quando existe e
difere do JP) × PT anterior × PT proposto, em resolução real e ampliada. Só leitura dos recursos."""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
L = E / "PREVIAS_PARA_AVALIACAO/LOTE_08"; R = E / "RECURSOS_CORRIGIDOS/imagens"
sys.path.insert(0, str(E / "scripts"))
from textura_jp import textura  # noqa: E402
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
FN = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15)
CINZA = (70, 70, 80)


def png(d, v, n):
    g = glob.glob(str(E / f"_trabalho/png/d{d}/{v}/*__{n}.png"))
    return Image.open(g[0]).convert("RGBA") if g else None


def ch(im, cor=CINZA):
    b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im.convert("RGBA")); return b.convert("RGB")


def folha(nome, titulo, sub, colunas, linhas, celula, z=1, recorte=None, cor=CINZA, extra=0):
    """linhas: [(rótulo da linha, [imagens RGBA/None por coluna])]"""
    w, h = celula
    im = Image.new("RGB", (40 + 150 + len(colunas) * (w * z + 10), 110 + len(linhas) * (h * z + 10) + extra), "white")
    d = ImageDraw.Draw(im)
    d.text((20, 10), titulo, fill="black", font=FT)
    for i, s in enumerate(sub if isinstance(sub, (list, tuple)) else [sub]):
        d.text((20, 44 + i * 20), s, fill=(60, 60, 60), font=FN)
    for c, t in enumerate(colunas):
        d.text((170 + c * (w * z + 10), 86), t, fill=(20, 20, 20), font=FN)
    for r, (rot, ims) in enumerate(linhas):
        y = 110 + r * (h * z + 10)
        for k, parte in enumerate(rot.split("\n")):
            d.text((20, y + 4 + k * 18), parte, fill=(20, 20, 20), font=FN)
        for c, a in enumerate(ims):
            if a is None:
                d.text((170 + c * (w * z + 10) + 6, y + 6), "(não existe / igual ao JP)", fill=(150, 150, 150), font=FN); continue
            a = ch(a, cor)
            if recorte: a = a.crop(recorte)
            im.paste(a.resize((w * z, h * z), Image.NEAREST if z > 1 else Image.LANCZOS), (170 + c * (w * z + 10), y))
    im.save(L / nome); print(nome, im.size)
    return im


def pegou():
    lin = []
    for d, k in ((1, "CUT_ORN01"), (1, "CUT_ORN05"), (1, "CUT_ORN10"), (1, "CUT_ORN64"), (2, "CUT_ORN102"), (2, "CUT_ORN130"), (2, "CUT_ORN153")):
        lin.append((f"Disco {d}\n{k}", [png(d, "jp", k + ".gim"), png(d, "pt", k + ".gim"), Image.open(R / f"pegou_v2/d{d}/{k}.png").convert("RGBA")]))
    folha("P1_Pegou_JP_anterior_v2.png", "“Pegou!” — “g” compacto (3×, metade de baixo do cut-in)",
          ["EN = JP (“Get!” mantido). PT: decisão do Mike de 25/10 (“Pegou!”); v2 só muda o desenho: a descendente do “g” foi de 91 para 58",
           "unidades, e as outras letras cresceram até a altura do “Get!”. Contorno, sombra e degradê: os de cada “Get!” (gerador aprovado)."],
          ["JP original", "PT anterior", "PT v2 (g compacto)"], lin, (128, 64), 3, (0, 64, 128, 128))
    lin = []
    for d, k in ((1, "CUT_ORN05"), (2, "CUT_ORN130")):
        lin.append((f"Disco {d}\n{k}", [png(d, "pt", k + ".gim"), Image.open(R / f"pegou_v2/d{d}/{k}.png").convert("RGBA")]))
    folha("P2_Pegou_zoom_g.png", "“Pegou!” — a letra “g” ampliada (9×)", "Esquerda: PT anterior. Direita: PT v2.", ["PT anterior", "PT v2"], lin, (40, 58), 9, (36, 70, 76, 128))
    # PPSSPP
    q1 = sorted(glob.glob(str(X / "L8_pegou_d1/f/*.png")))[-2]
    f2 = sorted(glob.glob(str(X / "L8_pegou_d2/f/*.png")))
    q2a, q2b = f2[28], f2[32]
    im = Image.new("RGB", (40 + 3 * 490, 100 + 272 + 20), "white"); d = ImageDraw.Draw(im)
    d.text((20, 10), "“Pegou!” v2 no PPSSPP — capturas reais (1×)", fill="black", font=FT)
    d.text((20, 44), "Disco 1: AKYO_0030A (CUT_ORN01). Disco 2: _GSEN_0024A (dois cut-ins). O jogo desenha o cut-in reduzido.", fill=(60, 60, 60), font=FN)
    for i, (q, t) in enumerate(((q1, "Disco 1"), (q2a, "Disco 2 (1º cut-in)"), (q2b, "Disco 2 (2º cut-in)"))):
        d.text((20 + i * 490, 76), t, fill=(20, 20, 20), font=FN); im.paste(Image.open(q).convert("RGB"), (20 + i * 490, 98))
    im.save(L / "P3_Pegou_PPSSPP.png"); print("P3", im.size)


def menus():
    lin = []
    for d in (1, 2):
        for n in ("bd_tmenu", "bd_pmenu"):
            lin.append((f"Disco {d}\n{n}", [png(d, "jp", n + ".gim"), png(d, "pt", n + ".gim"), Image.open(R / f"d{d}_{n}_v1.png").convert("RGBA")]))
    for n, alt in (("bd_tmenu", 168), ("bd_pmenu", 280)):
        folha(f"B1_{n}_JP_anterior_v1.png", f"{n} — botões do minijogo (2×)",
              ["EN = JP (a versão inglesa não mexeu). PT: peça única já decidida. v1: cores exatas do JP de cada disco (o verde selecionado do Disco 1",
               "vinha de uma constante do gerador) e, no bd_tmenu, traço um peso abaixo (hastes de 4 px, como o inglês do JP)."],
              ["JP original", "PT anterior", "PT v1"], [l for l in lin if n in l[0]], (256, alt), 2)


def hud():
    f = sorted(glob.glob(str(X / "L8_minijogo_antes/f/*jogo_sem_raquete*.png")))[20]
    fr = np.array(Image.open(f).convert("RGB")).astype(int)
    jp = np.array(textura(2, "image_block/game_sharing/bd_gbg.gim").convert("RGB")).astype(int)[:272, :480]
    dig = np.abs(fr - jp).max(-1) > 40
    def sim(p):
        a = np.array(Image.open(p).convert("RGB")).astype(int)[:272, :480]; a[dig] = fr[dig]; return Image.fromarray(a.astype(np.uint8)).convert("RGBA")
    en = png(2, "en", "bd_gbg.gim"); ea = np.array(en.convert("RGB")).astype(int)[:272, :480]; ea[dig] = fr[dig]
    cols = [Image.fromarray(fr.astype(np.uint8)).convert("RGBA"), Image.fromarray(ea.astype(np.uint8)).convert("RGBA"), sim(R / "d2_bd_gbg_v1.png"), sim(R / "d2_bd_gbg_v2.png"), sim(R / "d2_bd_gbg_v2_alt_horario.png")]
    folha("H1_HUD_minijogo_D2_zoom.png", "HUD do quebra-blocos (Disco 2) — “bloco” e “vidas” (6×)",
          ["JP: captura real do jogo (L8). As outras colunas: a textura com os números REAIS do jogo sobrepostos (o jogo desenha “137” abaixo de “block”",
           "e o nº de vidas à direita de 「残」). EN: manteve “block” e trocou 「残」 por “left”. v2: “bloco” no singular + “vidas” a 90° à esquerda do número."],
          ["JP (captura real)", "EN", "PT anterior (v1)", "PT v2 (padrão)", "PT v2 alternativa (sentido horário)"], [("região do HUD", cols)], (90, 70), 6, (390, 145, 480, 215))
    folha("H2_HUD_minijogo_D2_resolucao_real.png", "HUD do quebra-blocos (Disco 2) — resolução real (1×)", "Mesmas versões, tela inteira de 480×272.",
          ["JP (captura real)", "EN", "PT anterior (v1)", "PT v2 (padrão)", "PT v2 alternativa"], [("tela", cols)], (480, 272), 1)


def extras():
    lin = [("et_icon\n(6 ícones)", [png(2, "jp", "et_icon.gim.gz"), png(2, "en", "et_icon.gim.gz"), Image.open(R / "d2_et_icon_v1.png").convert("RGBA")]),
           ("et_icon2\n(7 ícones)", [png(2, "jp", "et_icon2.gim.gz"), png(2, "en", "et_icon2.gim.gz"), Image.open(R / "d2_et_icon2_v1.png").convert("RGBA")])]
    folha("X1_Extras_rotulos_D2.png", "Rótulos dos Extras do Disco 2 (2×)",
          ["Rótulos de menu (função informativa): o EN traduziu; PT no estilo dos rótulos do Disco 1 já aprovados. Ícones: pixels do JP.",
           "TROCA-ROUPA / QUEBRA-BLOCOS = 着せ替え／ブロック崩し (GLOSSARIO); CENÁRIOS / EXTRAS = おまけ／シナリオ (envpsp do Disco 2)."],
          ["JP original", "EN", "PT v1"], lin, (400, 56), 2, (0, 0, 400, 56), cor=(255, 255, 255))


def cgs():
    jp, en = png(2, "jp", "CG226B.gim"), png(2, "en", "CG226B.gim")
    ant = Image.open(R / "_superadas/d2_CG226B_v2_Te_amo_so_comparacao.png").convert("RGBA")
    v3 = Image.open(R / "d2_CG226B_v3_love_en.png").convert("RGBA")
    cols = ["JP original", "EN usado como base", "PT anterior (“Te amo!”) — só comparação", "candidata final: “Love”"]
    folha("C1_CG226B_JP_EN_anterior_candidata.png", "CG226B (Disco 2) — 「大好き」 ×2 na foto da cabine (1×)",
          ["Decisão do Mike (15/11), só para este recurso: manter o “Love” da versão inglesa. Candidata = imagem JP inteira + só as áreas das duas inscrições vindas do EN,",
           "sem renderizar letras de novo (fora dessas áreas, idêntica ao JP). No EN a inscrição rosa desce na diagonal em dois níveis (LO / VE), como a diagonal do 「大好き」; a vermelha fica numa linha."],
          cols, [("imagem inteira", [jp, en, ant, v3])], (480, 272), 1, (0, 0, 480, 272))
    folha("C1b_CG226B_zoom_vermelho.png", "CG226B — inscrição vermelha (2,5×)", "", cols, [("vermelho", [a.crop((285, 0, 480, 110)).resize((479, 270), Image.LANCZOS) for a in (jp, en, ant, v3)])], (479, 270), 1)
    folha("C1c_CG226B_zoom_rosa.png", "CG226B — inscrição rosa (2,1×)", "", cols, [("rosa", [a.crop((0, 118, 226, 246)).resize((477, 270), Image.LANCZOS) for a in (jp, en, ant, v3)])], (477, 270), 1)
    folha("C2_CG312A_JP_EN_v1.png", "CG312A (Disco 2) — título da rota do Daisuke (1×)",
          ["Função: letreiro que dá nome ao quadro (paródia da “Sala de conselhos de vida” do Kyousuke). EN: traduziu. PT v1: papel reconstruído com a própria textura",
           "da imagem; “De Kousaka Daisuke, na porrada: / SALA DE CONSELHOS DE VIDA”. Alternativa: outra fonte de pincel. Também é possível manter o JP."],
          ["JP original", "EN", "PT v1 (Permanent Marker)", "PT v1 alternativa (Sedgwick Ave)"],
          [("imagem inteira", [png(2, "jp", "CG312A.gim"), png(2, "en", "CG312A.gim"), Image.open(R / "d2_CG312A_v1.png").convert("RGBA"), Image.open(R / "d2_CG312A_v1_alt_sedgwick.png").convert("RGBA")])],
          (480, 272), 1, (0, 0, 480, 272))


def cartoes():
    lin, lz = [], []
    cols = ["JP original", "EN existente", "PT anterior (= JP)", "tentativa REJEITADA", "PT candidata (nome do EN)"]
    T = E / "_trabalho/lote8/tentativas_rejeitadas/os_cartoes_d2_v1_manchas"
    for k, nome in enumerate(("Kirino", "Kuroneko", "Saori", "Manami", "Ayase", "Kanako", "Sena"), 1):
        jp = textura(2, f"image_title/image_title/os{k:02d}.gim.gz")
        v = [jp, png(2, "en", f"os0{k}.gim.gz"), png(2, "pt", f"os0{k}.gim.gz") or jp, Image.open(T / f"d2_os{k:02d}_v1.png").convert("RGBA"), Image.open(R / f"os_cartoes_d2_en/d2_os{k:02d}_v2_en.png").convert("RGBA")]
        lin.append((f"os{k:02d}\n{nome}", v))
    # folha deitada: uma coluna por cartão, uma linha por versão
    w, h, z = 66, 212, 2
    im = Image.new("RGB", (40 + 230 + 7 * (w * z + 8), 100 + 5 * (h * z + 8)), "white"); d = ImageDraw.Draw(im)
    d.text((20, 10), "Cartões dos Cenários extras (Disco 2, os01–os07) — nomes (2×)", fill="black", font=FT)
    d.text((20, 44), "Candidata: cartão JP inteiro + só a coluna do nome vinda do EN (sem nova renderização). Fora dessa coluna, idêntico ao JP.", fill=(60, 60, 60), font=FN)
    for r, t in enumerate(cols):
        d.text((20, 100 + r * (h * z + 8) + 8), t, fill=(20, 20, 20), font=FN)
        for c, (_, v) in enumerate(lin):
            im.paste(ch(v[r]).crop((0, 0, w, h)).resize((w * z, h * z), Image.LANCZOS), (250 + c * (w * z + 8), 100 + r * (h * z + 8)))
    im.save(L / "O1_cartoes_JP_EN_anterior_candidata.png"); print("O1", im.size)
    w, h, z = 66, 100, 4
    im = Image.new("RGB", (40 + 230 + 7 * (w * z + 8), 100 + 3 * (h * z + 8)), "white"); d = ImageDraw.Draw(im)
    d.text((20, 10), "Cartões — região dos nomes ampliada (4×): nitidez, alinhamento vertical e resíduos", fill="black", font=FT)
    for r, (t, i) in enumerate((("JP original", 0), ("EN existente", 1), ("PT candidata (nome do EN)", 4))):
        d.text((20, 100 + r * (h * z + 8) + 8), t, fill=(20, 20, 20), font=FN)
        for c, (_, v) in enumerate(lin):
            im.paste(ch(v[i]).crop((0, 106, w, 206)).resize((w * z, h * z), Image.NEAREST), (250 + c * (w * z + 8), 100 + r * (h * z + 8)))
    im.save(L / "O2_cartoes_zoom_nomes.png"); print("O2", im.size)


if __name__ == "__main__":
    L.mkdir(parents=True, exist_ok=True)
    alvo = sys.argv[1:] or ["pegou", "menus", "hud", "extras", "cgs", "cartoes"]
    for a in alvo:
        globals()[a]()
