#!/usr/bin/env python3
"""Retomada 16/11: demonstração do corte à direita do número de vidas (H23) + algarismos da v12 × JP (Disco 1)."""
import glob, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
N = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV")
sys.path.insert(0, str(N / "scripts"))
from sim_hud_d1 import hud, JP  # noqa: E402
from comparacoes import folha  # noqa: E402
X = Path("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes/H23_corte_zano/f")
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 16)
fundo = lambda im: (lambda b: (b.alpha_composite(im), b)[1])(Image.new("RGBA", im.size, (200, 40, 90, 255)))
tex = fundo(Image.open(N / "_intermediarias/teste_corte/bd_zano_teste_32px.png").convert("RGBA").crop((0, 40, 32, 60))).convert("RGB")
tex = tex.resize((32 * 12, 20 * 12), Image.NEAREST)
d = ImageDraw.Draw(tex); d.line((16 * 12, 0, 16 * 12, 240), fill=(255, 255, 255), width=2)
d.text((4, 2), "colunas 0–15", fill="white", font=F); d.text((16 * 12 + 4, 2), "16–31 (régua)", fill="white", font=F)
f = sorted(glob.glob(str(X / "*bola*.png")))[2]
cap = Image.open(f).convert("RGB").crop((444, 172, 480, 200))
cz = cap.resize((36 * 12, 28 * 12), Image.NEAREST); d = ImageDraw.Draw(cz)
sx = lambda x: (x - 444) * 12
d.line((sx(468), 0, sx(468), cz.height), fill=(255, 255, 0), width=2)
d.text((sx(468) + 4, 4), "x 468 →\nnada da\nrégua", fill=(255, 255, 0), font=F)
d.text((sx(467) - 60, cz.height - 24), "azul = col. 15 em x 467", fill=(255, 255, 255), font=F)
cel = [("1. textura de TESTE enviada (célula do “2”, 12×)", tex),
       (f"2. captura REAL no PPSSPP (H23, quadro {Path(f).name.split('_')[0]}, 12×)", cz)]
folha("H9a_HUD_D1_prova_corte_direita.png", "Prova do limite à direita do número de vidas (Disco 1, H23)",
      ["Textura de teste com o dobro da largura: algarismos atuais nas colunas 0–15 (coluna 15 em azul)",
       "e régua amarela/ciano/verde/magenta nas colunas 16–31. No jogo, a coluna 15 cai em x 467 e NADA",
       "da régua aparece (nem espremida): o motor desenha sempre 16 px (x 452–467) e descarta o resto.",
       "Com a borda esquerda em x 461 (4 px depois de “vidas”), a largura máxima é 7 px — a do 0 atual."],
      cel, 1000, max(tex.height, cz.height), ncol=1)
# algarismos 0–3: JP × v12, 12×
z12 = Image.open(N / "recursos/d1_bd_zano_v10.png").convert("RGBA"); zjp = JP[2]()
cel = []
for nome, z in (("JP (残, 14×19)", zjp), ("v12 (7×16)", z12)):
    for n in range(4):
        cel.append((f"{nome} — {n}", fundo(z.convert("RGBA").crop((0, 20 * n, 16, 20 * n + 20))).convert("RGB").resize((192, 240), Image.NEAREST)))
for n in range(4):
    h = hud(N / "recursos/d1_bd_gbg_v12.png", N / "recursos/d1_bd_blno_v2.png", z12, 101, n).crop((428, 172, 476, 202))
    cel.append((f"v12 no balão (4×) — {n}", h.resize((192, 120), Image.NEAREST)))
folha("H9b_HUD_D1_algarismos_v12_x_JP.png", "Algarismos 0–3 do balão vermelho: JP × v12 (célula inteira, 12×) e no balão",
      ["Mesmo desenho do JP, reduzido para caber nos 7 px entre x 461 (4 px depois de “vidas”)", "e x 467 (último pixel que o motor desenha — prova em H9a)."],
      cel, 192, 240, ncol=4)
