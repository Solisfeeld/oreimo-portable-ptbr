#!/usr/bin/env python3
"""Retomada 16/11: folha do HUD do quebra-blocos do DISCO 1 — JP original × PT anterior (v3) × v4 (recusada: "vidas"
pequeno) × v5 ("vidas" no lugar e no tamanho do 残; número menor), cada uma com 3/2/1/0 vidas (SIMULAÇÃO: bd_gbg +
célula do bd_zano desenhada onde o jogo a desenha, x 453 y 176; contador de blocos copiado de uma captura real) e as
capturas reais do PPSSPP (H16 = v4, H17 = v5; minijogo do D2 com as texturas do D1)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image
E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"); N = E / "RETOMADA_CORRECOES_15NOV"
R = E / "RECURSOS_CORRIGIDOS/imagens"
sys.path.insert(0, str(E / "scripts")); sys.path.insert(0, str(N / "scripts"))
from textura_jp import textura  # noqa: E402
from comparacoes import folha  # noqa: E402
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes")
CAIXA = (395, 150, 485, 205); Z = 5

def rgba(p): return p.convert("RGBA") if isinstance(p, Image.Image) else Image.open(p).convert("RGBA")

# contador de blocos ("101") de uma captura real da v4, sobre a textura v4
fr = np.array(Image.open(X / "H16_hud_d1_v4/f/067_partida_0143.5.png").convert("RGB")).astype(int)
g4 = np.array(Image.open(N / "recursos/d1_bd_gbg_v4.png").convert("RGB")).astype(int)[:272, :480]
blk = np.abs(fr - g4).max(-1) > 40; blk[:, 440:] = False; blk[:155] = False

def sim(gbg, zano, n):
    g = rgba(gbg).crop((0, 0, 480, 272)); a = np.array(g.convert("RGB")); a[blk] = fr[blk].astype(np.uint8)
    im = Image.fromarray(a).convert("RGBA")
    im.alpha_composite(rgba(zano).crop((0, 20 * n, 16, 20 * n + 20)), (453, 176))
    return im.convert("RGB").crop(CAIXA).resize(((CAIXA[2] - CAIXA[0]) * Z, (CAIXA[3] - CAIXA[1]) * Z), Image.NEAREST)

VERS = [("JP original (残)", textura(1, "image_block/game_sharing/bd_gbg.gim"), textura(1, "image_block/game_sharing/bd_zano.gim")),
        ("PT anterior (v3)", R / "d1_bd_gbg_v3.png", N / "recursos/d1_bd_zano_v1.png") if (R / "d1_bd_gbg_v3.png").exists() else
        ("PT anterior (v3)", N / "recursos/d1_bd_gbg_v3.png", N / "recursos/d1_bd_zano_v1.png"),
        ("v4 (recusada: “vidas” pequeno)", N / "recursos/d1_bd_gbg_v4.png", N / "recursos/d1_bd_zano_v2.png"),
        ("v5 NOVA: “vidas” do tamanho do 残, número menor", N / "recursos/d1_bd_gbg_v5.png", N / "recursos/d1_bd_zano_v3.png")]
cel = []
for rot, g, z in VERS:
    for n in (3, 2, 1, 0):
        cel.append((f"{rot} — {n}", sim(g, z, n)))

def capt(pasta, nomes):
    out = []
    for f in nomes:
        im = Image.open(f).convert("RGB").crop(CAIXA)
        out.append(im.resize((im.width * Z, im.height * Z), Image.NEAREST))
    return out

def achar(pasta):
    """um quadro por valor de vidas (o 1º de cada mudança da célula), na ordem em que aparecem"""
    fs = sorted(glob.glob(str(X / pasta / "f/*_bola_*.png"))) + sorted(glob.glob(str(X / pasta / "f/*partida*.png")))
    vis, prev = [], None
    for f in fs:
        a = np.array(Image.open(f).convert("RGB")).astype(int)
        if a[136, 240].sum() < 60 and a[5, 5].sum() < 60: continue
        c = a[176:196, 453:469]
        if c.mean() < 60: continue            # tela escurecida (fim)
        if (a[165:176, 406:430].min(-1) > 200).sum() < 20: continue   # transição: contador de blocos apagado
        h = int((c.min(-1) > 200).sum())
        if prev is None or abs(h - prev) > 4: vis.append(f)
        prev = h
    return vis[:4]

for nome, pasta in (("captura real PPSSPP v4 (H16)", "H16_hud_d1_v4"), ("captura real PPSSPP v5 (H17)", "H17_hud_d1_v5")):
    fs = achar(pasta)
    for i, (f, im) in enumerate(zip(fs, capt(pasta, fs))):
        cel.append((f"{nome} — {Path(f).name.split('_')[0]}", im))
    for _ in range(4 - len(fs)): cel.append((nome + " — (sem quadro)", None))

folha("H2_HUD_D1_JP_v3_v4_v5_capturas.png", "HUD do quebra-blocos (Disco 1) — “vidas” no lugar do 残; número menor (5×)",
      ["Linhas 1–4: SIMULAÇÃO (textura + célula de dígitos onde o jogo a desenha) com 3, 2, 1 e 0. Linhas 5–6: capturas reais do PPSSPP",
       "(minijogo do Disco 2 com as texturas do Disco 1 — o do D1 não abre pelo jogo). v5: “vidas” x 438–457, y 183–190 (残 JP: x 440–451, y 181–191);",
       "número 7×9 px em x 462–468 (4 px de folga), mesma base de “vidas”."],
      cel, 90 * Z, 55 * Z, ncol=4)
