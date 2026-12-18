#!/usr/bin/env python3
"""Retomada 16/11: H18a — algarismos JP × atuais (D1 azul v18, D1 vidas v14, D2 vidas v1; D2 azul = JP), 10×, com a
classificação da conferência; H18b — HUD D2 v3 × v4 ("bloco"/"vidas" com o tratamento do D1 v16) e D1 v16 de referência
(6×); H18c — 1× nativo e 2×; H18d — capturas reais do D2 (H31)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud  # noqa: E402
from comparacoes import folha  # noqa: E402
from conferir_numeros import conferir  # noqa: E402
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
from textura_jp import textura  # noqa: E402
R = N / "recursos"
fundo = lambda im, cor: (lambda b: (b.alpha_composite(im), b)[1])(Image.new("RGBA", im.size, cor + (255,)))
cel = []
for rot, disco, nome, cand, n, ch, cw, cor in (("D1 azul", 1, "bd_blno", R / "d1_bd_blno_v4.png", 10, 12, 10, (20, 90, 170)),
                                               ("D1 vidas", 1, "bd_zano", R / "d1_bd_zano_v14.png", 6, 20, 16, (200, 40, 90)),
                                               ("D2 vidas", 2, "bd_zano", R / "d2_bd_zano_v1.png", 6, 20, 16, (230, 160, 90))):
    jp = textura(disco, f"image_block/game_sharing/{nome}.gim").convert("RGBA"); pt = Image.open(cand).convert("RGBA")
    res = {d: (c, det) for d, c, det, _, _ in conferir(disco, nome, cand, n, ch, cw)}
    for d in range(n):
        a = fundo(jp.crop((0, ch * d, cw, ch * d + ch)), cor).convert("RGB")
        b = fundo(pt.crop((0, ch * d, pt.width, ch * d + ch)), cor).convert("RGB")
        if b.width > cw: b = b.crop((b.width - 24, 0, b.width, ch)) if False else b.crop((0, 0, 24, ch))
        z = 10 if ch == 12 else 6
        im = Image.new("RGB", (a.width * z + b.width * z + 8, ch * z), "white")
        im.paste(a.resize((a.width * z, ch * z), Image.NEAREST), (0, 0)); im.paste(b.resize((b.width * z, ch * z), Image.NEAREST), (a.width * z + 8, 0))
        det = res[d][1].replace("correlação ", "corr. ").replace(" com o JP reduzido", "").replace(", dy +0", "")
        cel.append((f"{rot} {d}: {res[d][0].lower()} ({det})", im))
folha("H18a_numeros_JP_x_atuais.png", "Algarismos: JP (esquerda) × atuais (direita) — conferência pixel a pixel",
      ["IDÊNTICO = mesmos pixels e transparências do JP, no máximo deslocados por inteiro na célula; ESCALA = desenho do JP reduzido",
       "(as vidas do D1 precisam caber na área do balão: 14×19 → 11×14). O contador azul do D2 é a textura JP sem alteração."],
      cel, max(c[1].width for c in cel), max(c[1].height for c in cel), ncol=5)
# HUD D2 v3 × v4 (fundo da textura; o D2 desenha o número JP na célula x 452 y 176)
def hud_d2(gbg, n_vidas=3, blocos=101):
    return hud(gbg, textura(2, "image_block/game_sharing/bd_blno.gim"), R / "d2_bd_zano_v1.png", blocos, n_vidas)
cel = []
for rot, im in (("D1 v16 (referência)", hud(R / "d1_bd_gbg_v16.png", R / "d1_bd_blno_v4.png", R / "d1_bd_zano_v14.png", 101, 3, 24, 403, 10)),
                ("D2 v3 (antes)", hud_d2(R / "d2_bd_gbg_v3.png")), ("D2 v4 (depois)", hud_d2(R / "d2_bd_gbg_v4.png"))):
    cel.append((rot, im.crop((392, 140, 480, 212)).resize((528, 432), Image.NEAREST)))
folha("H18b_HUD_D2_v3_v4.png", "HUD do Disco 2 — “bloco”/“vidas” com o mesmo tratamento do Disco 1 v16 (6×)",
      ["v4: M+ Rounded Bold, espaçamento −0,45 px, largura 91 %; alturas e posições do D2 v3 preservadas (“bloco” corpo 10, centro 418;",
       "“vidas” corpo 7,6, fim em x 451,5). Arte pastel, cores e números do D2 intactos. bd_sbg (escolha de personagem) = a mesma imagem."],
      cel, 528, 432, ncol=3)
cel = []
for rot, im in (("D2 v3", hud_d2(R / "d2_bd_gbg_v3.png")), ("D2 v4", hud_d2(R / "d2_bd_gbg_v4.png"))):
    h = im.crop((392, 140, 480, 212)); cel.append((f"{rot} — 1×", h)); cel.append(("2×", h.resize((176, 144), Image.NEAREST)))
folha("H18c_HUD_D2_nativo.png", "HUD do Disco 2 — resolução nativa do PSP (1×) e 2×", "", cel, 176, 144, ncol=4)
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes/H31_hud_d2_v4")
if (X / "f").exists():
    cel = []
    for nome in ("selecao_0", "selecao_3"):
        fs = sorted(glob.glob(str(X / f"sh/*_{nome}.png")))
        if fs: cel.append((f"real — escolha de personagem ({nome}) — bd_sbg", Image.open(fs[0]).convert("RGB").crop((392, 140, 480, 212)).resize((352, 288), Image.NEAREST)))
    for f in sorted(glob.glob(str(X / "f/*partida*.png")))[::12][:4]:
        cel.append((f"real — partida {Path(f).name.split('_')[0]} — bd_gbg", Image.open(f).convert("RGB").crop((392, 140, 480, 212)).resize((352, 288), Image.NEAREST)))
    folha("H18d_HUD_D2_v4_capturas.png", "HUD do Disco 2 v4 — capturas REAIS do PPSSPP (4×), no minijogo do próprio Disco 2", "", cel, 352, 288, ncol=3)
