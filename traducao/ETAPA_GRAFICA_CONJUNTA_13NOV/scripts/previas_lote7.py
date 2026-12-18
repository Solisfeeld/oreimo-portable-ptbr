#!/usr/bin/env python3
"""Etapa gráfica, lote 7: prévias do bd_smenu (D1 principal, D2 v3B, Ayase), da missão do Disco 2 e do ESCOLHA v2.
  build/venv/bin/python previas_lote7.py [--escolha]"""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
R, L = E / "RECURSOS_CORRIGIDOS/imagens", E / "PREVIAS_PARA_AVALIACAO/LOTE_07"
L.mkdir(parents=True, exist_ok=True)
F = "/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"
FN, FT, FP = ImageFont.truetype(F, 19), ImageFont.truetype(F, 25), ImageFont.truetype(F, 16)
for f in (FN, FT, FP):
    f.set_variation_by_axes([600])
ld = lambda p: np.array(Image.open(p).convert("RGBA"))
jp = lambda d, n: ld(glob.glob(str(E / f"_trabalho/png/d{d}/jp/*__{n}.gim.png"))[0])
pt = lambda d, n: ld(glob.glob(str(E / f"_trabalho/png/d{d}/pt/*__{n}.gim.png"))[0])


def sobre(a, cor):
    q = a.astype(float); t = q[..., 3:] / 255
    return Image.fromarray((q[..., :3] * t + np.array(cor) * (1 - t)).astype(np.uint8))


def titulo(d, t, s, s2=None):
    d.text((20, 10), t, fill="black", font=FT); d.text((20, 46), s, fill=(60, 60, 60), font=FN)
    if s2:
        d.text((20, 72), s2, fill=(60, 60, 60), font=FN)


def smenu_d2():
    J, V1, V3 = jp(2, "bd_smenu"), ld(R / "d2_bd_smenu_v1B.png"), ld(R / "d2_bd_smenu_v3B.png")
    # 1) visão geral 4× sobre cinza e sobre o fundo do menu achatado em branco (a área branca do bd_sbg é transparente)
    Z = 4
    cols = [("JP original", J), ("PT anterior (v1B)", V1), ("PT corrigido (v3B)", V3)]
    im = Image.new("RGB", (40 + 6 * (128 * Z // 2 + 10), 140 + 208 * Z // 2 + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 2 — B (corpo 21): v1B × v3B (2×; cinza e branco)",
           "v3B: cor de cada nome = cor dominante do JP (Ayase 245,51,60) e restos fracos do brilho dos kanji removidos.",
           "Os pontos magenta do lote 6 eram da minha simulação (fundo transparente), não da textura.")
    for c, (rot, a) in enumerate(cols):
        for k, cor in enumerate(((96, 96, 96), (255, 255, 255))):
            x = 20 + (2 * c + k) * (128 * Z // 2 + 10)
            d.text((x, 104), f"{rot} — {'cinza' if k == 0 else 'branco'}", fill=(20, 20, 20), font=FP)
            im.paste(sobre(a, cor).resize((128 * Z // 2, 208 * Z // 2), Image.NEAREST), (x, 128))
    im.save(L / "A1_bd_smenu_D2_v1B_x_v3B.png"); print("A1", im.size)
    # 2) Ayase: JP × PT anterior × corrigido, 10×, + amostras de cor
    Z = 10; i = 4
    im = Image.new("RGB", (40 + 128 * Z, 110 + 3 * (26 * Z + 34) + 120), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 2 — faixa de Ayase (あやせ) em zoom 10×",
           "PT anterior: cor tirada pela média das letras JP com as bordas suavizadas (246,103,111, rosado). Corrigido: cor dominante (245,51,60).")
    y = 92
    for rot, a in cols:
        d.text((20, y), rot, fill=(20, 20, 20), font=FN)
        im.paste(sobre(a[i * 26:(i + 1) * 26], (96, 96, 96)).resize((128 * Z, 26 * Z), Image.NEAREST), (20, y + 26)); y += 26 * Z + 34
    for k, (rot, c) in enumerate((("JP 245,51,60", (245, 51, 60)), ("PT anterior 246,103,111", (246, 103, 111)), ("PT corrigido 245,51,60", (245, 51, 60)))):
        d.rectangle([20 + k * 420, y, 20 + k * 420 + 120, y + 80], fill=c); d.text((150 + k * 420, y + 28), rot, fill=(20, 20, 20), font=FN)
    im.save(L / "A2_bd_smenu_D2_Ayase_cor.png"); print("A2", im.size)
    # 3) cores dos sete nomes
    from collections import Counter
    import refazer_smenu_d2 as S
    N = ["Kirino", "Kuroneko", "Saori", "Manami", "Ayase", "Kanako", "Sena"]
    im = Image.new("RGB", (40 + 4 * 300, 110 + 7 * 60), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 2 — cor das letras de cada nome (cor dominante do miolo)", "Mesmo defeito, em grau menor, em 5 dos outros 6 nomes; Kanako já estava certa.")
    for c, t in enumerate(("nome", "JP", "PT anterior (v1B)", "PT corrigido (v3B)")):
        d.text((20 + c * 300, 84), t, fill=(20, 20, 20), font=FN)
    for r_, nm in enumerate(N):
        y = 112 + r_ * 60
        d.text((20, y + 14), nm, fill=(20, 20, 20), font=FN)
        for c, a in enumerate((J, V1, V3)):
            rr = a[r_ * 26:(r_ + 1) * 26].astype(int); _, letra = S.mascaras(rr.astype(float))
            cor = Counter(map(tuple, rr[letra][:, :3])).most_common(1)[0][0]
            x = 20 + (c + 1) * 300
            d.rectangle([x, y, x + 60, y + 48], fill=tuple(int(v) for v in cor)); d.text((x + 70, y + 14), ",".join(str(int(v)) for v in cor), fill=(40, 40, 40), font=FP)
    im.save(L / "A3_bd_smenu_D2_cores_dos_nomes.png"); print("A3", im.size)


def smenu_d1():
    J, P, P1 = jp(1, "bd_smenu"), pt(1, "bd_smenu"), ld(R / "d1_bd_smenu_v3_P1_mincho18.png")
    Z = 4
    im = Image.new("RGB", (40 + 3 * (128 * Z + 14), 120 + 192 * Z + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 1 — candidata principal: proposta 1 (Mincho 18) (4×)",
           "“???” do JP pixel a pixel; 4 pixels de Ayase removidos; cores idênticas às do JP nas 8 faixas (conferido, inclusive Ayase 245,51,60).")
    for c, (rot, a) in enumerate((("JP original", J), ("PT atual (entrega)", P), ("Candidata principal (proposta 1)", P1))):
        x = 20 + c * (128 * Z + 14); d.text((x, 84), rot, fill=(20, 20, 20), font=FN)
        im.paste(sobre(a, (96, 96, 96)).resize((128 * Z, 192 * Z), Image.NEAREST), (x, 112))
    im.save(L / "A4_bd_smenu_D1_candidata_principal.png"); print("A4", im.size)


def missao():
    gbg = Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__bd_gbg.gim.png"))[0]).convert("RGBA").crop((0, 0, 480, 272))
    fundo_jogo = Image.new("RGBA", gbg.size, (36, 36, 44, 255)); fundo_jogo.alpha_composite(gbg)   # áreas transparentes: escuro
    for n, nome, ing in (("bd_mclear", "Missão Cumprida!", "Success!"), ("bd_mlost", "Missão Fracassada!", "Failure!")):
        cols = [("JP original", jp(2, n)), ("PT anterior", pt(2, n)), ("PT proposto (v2)", ld(R / f"d2_{n}_v2.png"))]
        Z = 3
        im = Image.new("RGB", (40 + 256 * Z, 120 + 3 * (104 * Z + 40)), "white"); d = ImageDraw.Draw(im)
        titulo(d, f"{n}.gim (Disco 2) — 3×, fundo escuro",
               f"“{nome}” no estilo de “{ing}”: fonte Bowlby One, letras brancas,",
               "brilho com alfa e cor da linha inglesa do JP; maiúsculas de 23 px.")
        for k, (rot, a) in enumerate(cols):
            y = 108 + k * (104 * Z + 40)
            d.text((20, y), rot, fill=(20, 20, 20), font=FN)
            im.paste(sobre(a, (36, 36, 44)).resize((256 * Z, 104 * Z), Image.NEAREST), (20, y + 26))
        im.save(L / f"B1_{n}_JP_anterior_proposto.png"); print("B1", n, im.size)
        # zoom 6×: palavra inglesa do JP × início da 2ª linha PT (mesma escala)
        Z = 6
        im = Image.new("RGB", (40 + 2 * (110 * Z + 14), 110 + 50 * Z + 20), "white"); d = ImageDraw.Draw(im)
        titulo(d, f"{n}.gim — letras, contorno e brilho em zoom 6×", f"Esquerda: “{ing}” do JP (x 0–109, y 50–99). Direita: “{nome.split()[1]}” do PT proposto, mesmo recorte.")
        for k, (rot, a) in enumerate((cols[0], cols[2])):
            x = 20 + k * (110 * Z + 14); d.text((x, 80), rot, fill=(20, 20, 20), font=FN)
            im.paste(sobre(a, (36, 36, 44)).crop((0, 50, 110, 100)).resize((110 * Z, 50 * Z), Image.NEAREST), (x, 104))
        im.save(L / f"B2_{n}_zoom_letras_e_brilho.png"); print("B2", n, im.size)
        # 480×272: simulação sobre o fundo do minijogo (bd_gbg), centrada
        im = Image.new("RGB", (40 + 3 * (480 + 14), 120 + 272 + 20), "white"); d = ImageDraw.Draw(im)
        titulo(d, f"{n}.gim — simulação em 480×272 (1×) sobre o fundo do minijogo (bd_gbg)",
               "SIMULAÇÃO: posição real não conhecida (minijogo fora do alcance dos roteiros); recurso centrado na tela.")
        for k, (rot, a) in enumerate(cols):
            t = fundo_jogo.copy(); t.alpha_composite(Image.fromarray(a, "RGBA"), (112, 84))
            x = 20 + k * (480 + 14); d.text((x, 84), rot, fill=(20, 20, 20), font=FN); im.paste(t.convert("RGB"), (x, 110))
        im.save(L / f"B3_{n}_480x272_simulacao.png"); print("B3", n, im.size)


def escolha():
    cap = lambda run: Image.open(sorted(glob.glob(str(X / run / "q" / "*_GSEN_0025A_b0058_pedido2_cursor_right.png")))[0]).convert("RGB")
    runs = [("ANTES — candidata F14", "L6_icones_antes"), ("v1 (lote 6)", "L6_icones_depois"), ("v2 — letras de 7 linhas, O/H/A com 4 px", "L6b_icones_v2")]
    box = (48, 26, 96, 66)
    im = Image.new("RGB", (40 + 3 * (480 + 14), 120 + 272 + 30 + 40 * 8 + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "ESCOLHA no PPSSPP (Disco 2, _GSEN_0025A) — capturas reais",
           "Em cima: tela a 1× (tamanho real do PSP). Embaixo: o ícone a 8× com ampliação INTEIRA (cada pixel vira 8×8).",
           "A captura é idêntica à textura, pixel a pixel: o jogo não suaviza o ícone.")
    for k, (rot, run) in enumerate(runs):
        q = cap(run); x = 20 + k * (480 + 14)
        d.text((x, 104), rot, fill=(20, 20, 20), font=FN)
        im.paste(q, (x, 130)); im.paste(q.crop(box).resize((48 * 8, 40 * 8), Image.NEAREST), (x, 130 + 272 + 20))
    im.save(L / "C1_ESCOLHA_PPSSPP_v1_x_v2.png"); print("C1", im.size)


if __name__ == "__main__":
    sys.path.insert(0, str(E / "scripts"))
    if "--escolha" in sys.argv:
        escolha()
    elif "--missao" in sys.argv:
        missao()
    else:
        smenu_d2(); smenu_d1(); missao()
