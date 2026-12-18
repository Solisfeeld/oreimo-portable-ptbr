#!/usr/bin/env python3
"""Retomada 15/11: folhas de comparação (comparacoes/). JP × EN × PT anterior × PT corrigido, em resolução real e
ampliada. As folhas com capturas reais do PPSSPP (T*) são montadas por comparacoes_ppsspp.py depois dos testes."""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
N = E / "RETOMADA_CORRECOES_15NOV"; R = E / "RECURSOS_CORRIGIDOS/imagens"; C = N / "comparacoes"
sys.path.insert(0, str(E / "scripts"))
from textura_jp import textura  # noqa: E402
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
FN = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15)


def png(d, v, n):
    g = glob.glob(str(E / f"_trabalho/png/d{d}/{v}/*__{n}.png"))
    return Image.open(g[0]).convert("RGBA") if g else None


def ch(im, cor=(70, 70, 80)):
    b = Image.new("RGBA", im.size, cor + (255,)); b.alpha_composite(im.convert("RGBA")); return b.convert("RGB")


def folha(nome, titulo, sub, celulas, larg, alt, ncol=None, cor=(70, 70, 80)):
    """celulas: [(rótulo, imagem RGB já no tamanho final)]"""
    ncol = ncol or len(celulas)
    nlin = (len(celulas) + ncol - 1) // ncol
    sub = sub if isinstance(sub, (list, tuple)) else [sub]
    y0 = 50 + 20 * len(sub) + 6
    im = Image.new("RGB", (40 + ncol * (larg + 10), y0 + nlin * (alt + 30) + 10), "white"); d = ImageDraw.Draw(im)
    d.text((20, 10), titulo, fill="black", font=FT)
    for i, s in enumerate(sub): d.text((20, 44 + i * 20), s, fill=(60, 60, 60), font=FN)
    for i, (rot, a) in enumerate(celulas):
        x, y = 20 + (i % ncol) * (larg + 10), y0 + (i // ncol) * (alt + 30)
        d.text((x, y), rot, fill=(20, 20, 20), font=FN)
        if a is not None: im.paste(a, (x, y + 22))
    im.save(C / nome); print(nome, im.size)


def extras():
    BL = [(71, 132), (124, 185), (180, 241), (233, 294), (290, 351), (346, 407)]
    def sim(tex, sel, z=3):
        im = Image.new("RGBA", (420, 62), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
        b = BL[sel]; d.rounded_rectangle((b[0] - 60, 4, b[1] - 60, 58), 4, fill=(255, 243, 190, 255), outline=(240, 170, 60, 255))
        for bb in BL: d.line((((bb[0] + bb[1]) / 2 - 60, 0, (bb[0] + bb[1]) / 2 - 60, 3)), fill=(255, 0, 0, 255))
        im.alpha_composite(tex.crop((0, 0, 402, 56)), (18, 3)); return im.convert("RGB").resize((420 * z, 62 * z), Image.NEAREST)
    cel = [("JP original (seleção na 1ª)", sim(png(2, "jp", "et_icon.gim.gz"), 0)), ("EN", sim(png(2, "en", "et_icon.gim.gz"), 0)),
           ("PT anterior (v1): 1º rótulo fora do bloco e descentrado", sim(Image.open(R / "d2_et_icon_v1.png").convert("RGBA"), 0)),
           ("PT corrigido (v3): seleção na 1ª opção", sim(Image.open(N / "recursos/d2_et_icon_v3.png").convert("RGBA"), 0)),
           ("PT corrigido (v3): seleção na 4ª opção", sim(Image.open(N / "recursos/d2_et_icon_v3.png").convert("RGBA"), 3)),
           ("alternativa: três linhas, sem condensar", sim(Image.open(N / "recursos/d2_et_icon_v3_alt_tres_linhas.png").convert("RGBA"), 0))]
    folha("1a_Extras_D2_JP_EN_anterior_corrigido.png", "Extras do Disco 2 — rótulos e ícones × seletor amarelo (3×, SIMULAÇÃO da faixa)",
          ["O bloco amarelo está na posição medida no PPSSPP (62 px; textura desenhada em 78,178). Traços vermelhos em cima: centro de cada bloco.",
           "v3: ícones JP deslocados por inteiro para o centro do bloco; rótulos centrados; TROCA-ROUPA / QUEBRA-BLOCOS com −0,35 px de espaçamento e letras a 90 % da largura (corpo mantido)."],
          cel, 1260, 186, ncol=1)


def hud():
    f = sorted(glob.glob("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes/L8_minijogo_antes/f/*jogo_sem_raquete*.png"))[20]
    fr = np.array(Image.open(f).convert("RGB")).astype(int)
    jp = np.array(textura(2, "image_block/game_sharing/bd_gbg.gim").convert("RGB")).astype(int)[:272, :480]
    dig = np.abs(fr - jp).max(-1) > 40
    vid = dig.copy(); vid[:, :440] = False                     # dígito das vidas
    def sim(p, desl=0):
        a = np.array(Image.open(p).convert("RGB")).astype(int)[:272, :480]
        a[dig & ~vid] = fr[dig & ~vid]
        ys, xs = np.where(vid); a[ys, xs + desl] = fr[ys, xs]
        return Image.fromarray(a.astype(np.uint8))
    ena = np.array(png(2, "en", "bd_gbg.gim").convert("RGB")).astype(int)[:272, :480]; ena[dig] = fr[dig]
    cols = [("JP (captura real)", Image.fromarray(fr.astype(np.uint8))), ("EN (“left”)", Image.fromarray(ena.astype(np.uint8))),
            ("PT anterior (v2: “vidas” a 90°)", sim(R / "d2_bd_gbg_v2.png")), ("PT corrigido (v3): “vidas” à esquerda, número +1 px", sim(N / "recursos/d2_bd_gbg_v3.png", 1))]
    folha("2a_HUD_D2_JP_EN_anterior_corrigido_zoom.png", "HUD do quebra-blocos (Disco 2) — 6× (SIMULAÇÃO com os números reais do jogo; captura real em T2)",
          ["“bloco” no singular. 「残」: o contador começa em 3, perde 1 a cada bola perdida e a partida acaba em 0 → vidas restantes (“left” = restantes).",
           "v3: “vidas” pequeno e horizontal à esquerda do número, dentro do círculo; os dígitos (bd_zano) foram deslocados 1 px para a direita na célula."],
          [(r, a.crop((390, 145, 480, 215)).resize((540, 420), Image.NEAREST)) for r, a in cols], 540, 420)
    folha("2b_HUD_D2_resolucao_real.png", "HUD do quebra-blocos (Disco 2) — 480×272 (1×), mesmas versões", "", cols, 480, 272)


def cg312a():
    jp, en = png(2, "jp", "CG312A.gim"), png(2, "en", "CG312A.gim")
    ant = Image.open(N / "_intermediarias/d2_CG312A_v3_nome_noto_traco_fino.png")
    v4 = Image.open(N / "recursos/d2_CG312A_v4.png")
    cols = [("JP original", jp), ("EN original", en), ("PT anterior (v3: nome em outra fonte, traço fino)", ant), ("PT-BR corrigido (v4)", v4)]
    folha("3a_CG312A_JP_EN_anterior_corrigido.png", "CG312A (Disco 2) — título da rota do Daisuke (1×)",
          ["v4: o nome é o letreiro do próprio inglês (“Kousaka” / “Daisuke”, mesma posição, sem o “’s”); título principal engrossado até o peso do inglês",
           "(hastes 10 px × 8 do EN; traços horizontais 11 × 11) e com menos tinta rala, para ficar preto cheio como o inglês. Redação: CONSELHOS DE VIDA / NA BASE DA PORRADA."],
          [(r, ch(a).crop((0, 0, 480, 272))) for r, a in cols], 480, 272, ncol=2)
    folha("3b_CG312A_nome_zoom.png", "CG312A — o nome ampliado (5×): EN × PT anterior × PT corrigido", "No corrigido, “Kousaka” e “Daisuke” são os pixels do letreiro inglês.",
          [(r, ch(a).crop((36, 46, 136, 92)).resize((500, 230), Image.NEAREST)) for r, a in (cols[1], cols[2], cols[3])], 500, 230)
    folha("3c_CG312A_tracos_zoom.png", "CG312A — peso e textura dos traços (2,2×): EN × PT anterior × PT corrigido", "Massa de tinta, irregularidade e borda áspera.",
          [(r, ch(a).crop((30, 88, 250, 212)).resize((484, 273), Image.LANCZOS)) for r, a in (cols[1], cols[2], cols[3])], 484, 273)


def botoes():
    cel = []
    for d in (1, 2):
        for rot, p in (("JP", None), ("PT anterior (v2)", R / f"d{d}_os_icon_v2.png"), ("PT corrigido (v3)", N / f"recursos/d{d}_os_icon_v3.png")):
            im = ch(png(d, "jp", "os_icon.gim") if p is None else Image.open(p))
            t = Image.new("RGB", (40, 122), (70, 70, 80)); t.paste(im.crop((0, 0, 40, 42)), (0, 0)); t.paste(im.crop((0, 80, 40, 122)), (0, 42)); t.paste(im.crop((0, 161, 40, 199)), (0, 84))
            cel.append((f"Disco {d} — {rot}", t.resize((280, 854), Image.NEAREST)))
    folha("4a_botoes_ESCOLHA_USAR_USOU_JP_v2_v3.png", "ESCOLHA / USAR? / USOU!! (os_icon) — 7×",
          ["v3: sombra na cor da sombra real do JP de cada disco (no Disco 1 a de ESCOLHA estava clara e esverdeada) e cantos da plaquinha suavizados como no JP.",
           "Letras, cores e “USOU!!” (edição do Mike) sem mudança. Textos mantidos: SELECT = escolha disponível; SET? = pergunta antes de aplicar; SET!! = ação concluída."],
          cel, 280, 854)


def emblema():
    X = N / "recursos/emblema"
    cel = []
    for k, t in ((153, "LUTAR"), (154, "DEFENDER")):
        jp_c, jp_o, jp_m = textura(2, f"image_cutin/CUT_ORN{k}.gim"), textura(2, f"image_ornament/ORN{k}.gim"), textura(2, f"image_main/ORN{k}.gim")
        en_o = Image.open([g for g in glob.glob(str(E / f"_trabalho/png/d2/en/*image_ornament*ORN{k}.gim.png"))][0])
        def tri(o, c, m):
            im = Image.new("RGB", (128 * 3 + 12 + 128 * 3 + 12 + 64 * 3, 128 * 3), "white")
            im.paste(ch(o).resize((384, 384), Image.NEAREST), (0, 0)); im.paste(ch(c).resize((384, 384), Image.NEAREST), (396, 0)); im.paste(ch(m).resize((192, 144), Image.NEAREST), (792, 0)); return im
        cel.append((f"JP — Record {k}: ícone da Lista O.R.E., cut-in e ícone pequeno", tri(jp_o, jp_c, jp_m)))
        cel.append((f"PT — “{t}”", tri(Image.open(X / f"d2_ORN{k}_ornament_v2.png"), Image.open(X / f"d2_CUT_ORN{k}_v2.png"), Image.open(X / f"d2_ORN{k}_main_v2.png"))))
    cel.append(("EN — “Fight” (referência)", ch(Image.open([g for g in glob.glob(str(E / "_trabalho/png/d2/en/*image_ornament*ORN153.gim.png"))][0])).resize((384, 384), Image.NEAREST)))
    cel.append(("alternativa pronta — “ATACAR”", ch(Image.open(X / "d2_ORN153_ornament_v2_alt_ATACAR.png")).resize((384, 384), Image.NEAREST)))
    folha("5a_emblema_LUTAR_DEFENDER_JP_PT.png", "Emblema de comando dos Records 153 e 154 (Disco 2) — 3×",
          ["Só estes dois emblemas mudam (3 texturas cada); v2: letras de pixel com 16 px de altura (v1: 14). たたかう = LUTAR e ぼうぎょ = DEFENDER: são os nomes que estes Records já têm no texto do jogo e nas falas da cena.",
           "“ATACAR” (preferência inicial do Mike) fica como alternativa pronta: na mesma cena, ATACAR traduz outra palavra (こうげき). ORN155 (ひっさつわざ) e os demais ícones não foram tocados."],
          cel, 984, 384, ncol=2)


if __name__ == "__main__":
    C.mkdir(exist_ok=True)
    for a in (sys.argv[1:] or ["extras", "hud", "cg312a", "botoes", "emblema"]):
        globals()[a]()
