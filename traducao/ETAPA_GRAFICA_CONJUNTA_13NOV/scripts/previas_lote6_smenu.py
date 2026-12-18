#!/usr/bin/env python3
"""Etapa gráfica, lote 6: prévias do bd_smenu.gim (Disco 1 e Disco 2).  build/venv/bin/python previas_lote6_smenu.py"""
import glob
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
R, L = E / "RECURSOS_CORRIGIDOS/imagens", E / "PREVIAS_PARA_AVALIACAO/LOTE_06"
L.mkdir(parents=True, exist_ok=True)
F = "/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"
FN, FT, FP = ImageFont.truetype(F, 19), ImageFont.truetype(F, 25), ImageFont.truetype(F, 16)
for f in (FN, FT, FP):
    f.set_variation_by_axes([600])
ld = lambda p: np.array(Image.open(p).convert("RGBA"))
J1, P1 = ld(glob.glob(str(E / "_trabalho/png/d1/jp/*__bd_smenu.gim.png"))[0]), ld(glob.glob(str(E / "_trabalho/png/d1/pt/*__bd_smenu.gim.png"))[0])
V2 = ld(R / "d1_bd_smenu_v2_interrogacao_jp.png")
M18, M17 = ld(R / "d1_bd_smenu_v3_P1_mincho18.png"), ld(R / "d1_bd_smenu_v3_P2_mincho17.png")
J2 = ld(glob.glob(str(E / "_trabalho/png/d2/jp/*__bd_smenu.gim.png"))[0])
A2, B2 = ld(R / "d2_bd_smenu_v1A.png"), ld(R / "d2_bd_smenu_v1B.png")


def fundo(a, cor=(96, 96, 96)):
    q = a.astype(float); t = q[..., 3:] / 255
    return Image.fromarray((q[..., :3] * t + np.array(cor) * (1 - t)).astype(np.uint8))


def sobre(a, bg, x, y):
    out = bg.copy().convert("RGBA"); out.alpha_composite(Image.fromarray(a, "RGBA"), (x, y)); return out.convert("RGB")


def titulo(d, t, s):
    d.text((20, 10), t, fill="black", font=FT); d.text((20, 46), s, fill=(60, 60, 60), font=FN)


def d1_geral():
    Z = 4
    cols = [("JP original (Disco 1)", J1), ("PT atual (entrega)", P1), ("PT atual + “???” do JP", V2),
            ("Proposta 1 — Mincho, maiúsculas 18 px", M18), ("Proposta 2 — Mincho, maiúsculas 17 px", M17)]
    im = Image.new("RGB", (40 + len(cols) * (128 * Z + 14), 120 + 192 * Z + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 1 — nomes da seleção (4×, fundo cinza = transparência)",
           "“???” = pixels do JP, idênticos. Propostas: Noto Serif CJK JP Bold (letras latinas da própria família Mincho), mesmo corpo nos sete nomes.")
    for c, (rot, a) in enumerate(cols):
        x = 20 + c * (128 * Z + 14); d.text((x, 84), rot, fill=(20, 20, 20), font=FN)
        im.paste(fundo(a).resize((128 * Z, 192 * Z), Image.NEAREST), (x, 112))
    im.save(L / "A1_bd_smenu_D1_JP_atual_propostas.png"); print("A1", im.size)


def d1_interrogacao():
    Z = 12
    cols = [("JP original", J1), ("PT atual", P1), ("PT com o “???” do JP", V2)]
    im = Image.new("RGB", (40 + len(cols) * (128 * Z // 2 + 14), 120 + 24 * Z + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 1 — “???” em zoom 12× (x 32–95 da 8ª faixa)",
           "PT atual: pontos maiores, mais espaçados e de outro desenho. Proposta: a faixa japonesa copiada pixel a pixel (idêntica).")
    for c, (rot, a) in enumerate(cols):
        x = 20 + c * (128 * Z // 2 + 14); d.text((x, 84), rot, fill=(20, 20, 20), font=FN)
        im.paste(fundo(a[168:192, 32:96]).resize((64 * Z, 24 * Z), Image.NEAREST), (x, 112))
    im.save(L / "A2_bd_smenu_D1_interrogacao_zoom.png"); print("A2", im.size)


def d1_tracos():
    Z = 10
    linhas = [(1, "黒猫 → Kuroneko"), (4, "あやせ → Ayase"), (6, "インデックス → Index")]
    cols = [("JP original", J1), ("PT atual (P052 Bold)", P1), ("Proposta 1 (Mincho 18)", M18), ("Proposta 2 (Mincho 17)", M17)]
    im = Image.new("RGB", (40 + 2 * (128 * Z + 14), 100 + len(linhas) * 2 * (24 * Z + 36)), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 1 — espessura dos traços em zoom 10×",
           "Hastes verticais: JP 3 px; PT atual 3 px; propostas 3 px. Altura: JP 22–24 px; PT atual 16 px; proposta 1 19–21 px; proposta 2 19 px.")
    y = 84
    for i, nm in linhas:
        d.text((20, y), nm, fill=(20, 20, 20), font=FT); y += 34
        for k, (rot, a) in enumerate(cols):
            x = 20 + (k % 2) * (128 * Z + 14); yy = y + (k // 2) * (24 * Z + 30)
            d.text((x, yy), rot, fill=(60, 60, 60), font=FP)
            im.paste(fundo(a[i * 24:(i + 1) * 24]).resize((128 * Z, 24 * Z), Image.NEAREST), (x, yy + 20))
        y += 2 * (24 * Z + 30) + 10
    im = im.crop((0, 0, im.width, y)); im.save(L / "A3_bd_smenu_D1_tracos_zoom.png"); print("A3", im.size)


def d1_nativo():
    cols = [("JP", J1), ("PT atual", P1), ("PT + ??? JP", V2), ("Proposta 1", M18), ("Proposta 2", M17)]
    im = Image.new("RGB", (40 + len(cols) * (256 + 14), 100 + 192 + 30 + 384 + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 1 — resolução real (1×, em cima) e 2× (embaixo)", "Fundo cinza neutro: a posição na tela do minijogo não é conhecida.")
    for c, (rot, a) in enumerate(cols):
        x = 20 + c * (256 + 14); d.text((x, 80), rot, fill=(20, 20, 20), font=FN)
        im.paste(fundo(a), (x, 106)); im.paste(fundo(a).resize((256, 384), Image.NEAREST), (x, 106 + 192 + 20))
    im.save(L / "A4_bd_smenu_D1_resolucao_real.png"); print("A4", im.size)


def d1_ayase():
    Z = 10
    cols = [("PT atual: faixa de Kanako (y 120–143)", P1), ("PT corrigido (v2): faixa de Kanako", V2)]
    im = Image.new("RGB", (40 + 2 * (80 * Z + 14), 110 + 26 * Z + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 1 — os 4 pixels do “y” de Ayase (zoom 10×, x 24–103)",
           "Cada faixa é exibida isolada: os 4 pixels apareceriam soltos no alto da faixa de Kanako. A correção apaga só eles.")
    for c, (rot, a) in enumerate(cols):
        x = 20 + c * (80 * Z + 14); d.text((x, 80), rot, fill=(20, 20, 20), font=FN)
        im.paste(fundo(a[120:146, 24:104]).resize((80 * Z, 26 * Z), Image.NEAREST), (x, 106))
    im.save(L / "A5_bd_smenu_D1_pixels_Ayase.png"); print("A5", im.size)


def d2_nativo():
    bg = Image.open(glob.glob(str(E / "_trabalho/png/d2/jp/*__bd_sbg.gim.png"))[0]).convert("RGBA").crop((0, 0, 480, 272))
    cols = [("JP original", J2), ("PT proposta A (corpo 19)", A2), ("PT proposta B (corpo 21)", B2)]
    im = Image.new("RGB", (40 + 3 * (480 + 14), 110 + 272 + 30 + 208 * 3 + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 2 — A × B em 480×272 (1×) e a 3×: SIMULAÇÃO sobre o fundo da tela de seleção (bd_sbg)",
           "A posição real no jogo não é conhecida (minijogo fora do alcance dos roteiros). Embaixo, a 3× sobre o mesmo fundo.")
    for c, (rot, a) in enumerate(cols):
        x = 20 + c * (480 + 14); d.text((x, 80), rot, fill=(20, 20, 20), font=FN)
        tela = sobre(a, bg, 160, 32)
        im.paste(tela, (x, 106))
        im.paste(tela.crop((160, 32, 288, 240)).resize((384, 624), Image.NEAREST), (x + 48, 106 + 272 + 20))
    im.save(L / "B1_bd_smenu_D2_A_x_B_resolucao_real.png"); print("B1", im.size)


def d2_transparencia():
    import refazer_smenu_d2 as S
    plate, conh, cores, prop = S.analisar(J2)
    Z = 6
    im = Image.new("RGB", (40 + 3 * (128 * Z + 14), 110 + 208 * Z + 20), "white"); d = ImageDraw.Draw(im)
    titulo(d, "bd_smenu.gim do Disco 2 — onde a área antes coberta pelos kanji ficou transparente (6×)",
           "Magenta = pixel que no JP era nome/brilho e que nenhuma faixa japonesa mostra por baixo; no jogo, aí aparece o fundo.")
    for c, (rot, a) in enumerate((("JP original", J2), ("PT proposta A", A2), ("PT proposta B", B2))):
        x = 20 + c * (128 * Z + 14); d.text((x, 80), rot, fill=(20, 20, 20), font=FN)
        v = np.array(fundo(a))
        if c:
            for i in range(7):
                j, o = J2[i * 26:(i + 1) * 26].astype(int), a[i * 26:(i + 1) * 26].astype(int)
                m = (j[..., 3] > 128) & (o[..., 3] < 40) & ~conh
                v[i * 26:(i + 1) * 26][m] = (255, 0, 255)
        im.paste(Image.fromarray(v).resize((128 * Z, 208 * Z), Image.NEAREST), (x, 106))
    im.save(L / "B2_bd_smenu_D2_transparencia_diagnostico.png"); print("B2", im.size)


if __name__ == "__main__":
    d1_geral(); d1_interrogacao(); d1_tracos(); d1_nativo(); d1_ayase(); d2_nativo(); d2_transparencia()
