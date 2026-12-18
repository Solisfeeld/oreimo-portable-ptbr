#!/usr/bin/env python3
"""D1 AKYO_0020T (07/12/2026): folha JP × entrega × EXP do cut-in "Início da Conversa a Dois" (PCUT03) e do balão de réplica
(TKA0020A), em software 1× (capturas) e OpenGL 2× (quadro do vídeo mais parecido com a captura sw1x ampliada). Só leitura.
Uso: SAIDA SESSOES_DIR VIDEO_DIR  (sessões s62_*_sw1x e s63_*_gl2x de testes/visuais/etapaE_07dez)"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
saida, ses, vid = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); saida.mkdir(parents=True, exist_ok=True)
VER = ("JP", "ENTREGA", "EXP")
ALVOS = {"cutin_PCUT03": ("a14", (60, 62, 476, 178)), "balao_TKA0020A": ("r01", (180, 0, 340, 80))}


def quadro_video(v, ref, caixa):
    x0, y0, x1, y1 = (2 * c for c in caixa)
    R = cv2.resize(ref, (960, 544), interpolation=cv2.INTER_NEAREST)[y0:y1, x0:x1].astype(float)
    c = cv2.VideoCapture(str(v)); best = (1e9, None)
    while True:
        ok, f = c.read()
        if not ok:
            break
        f = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
        d = float(np.abs(f[y0:y1, x0:x1].astype(float) - R).mean())
        if d < best[0]:
            best = (d, f[y0:y1, x0:x1].copy())
    return best


for alvo, (cap, caixa) in ALVOS.items():
    x0, y0, x1, y1 = caixa; w, h = x1 - x0, y1 - y0; z = 3
    F = Image.new("RGB", (3 * w * z, 2 * h * z + 50), "white"); dr = ImageDraw.Draw(F)
    for i, v in enumerate(VER):
        s = np.array(Image.open(ses / f"s62_d1INSP_AKYO0020T_{v}_sw1x/capturas/{cap}_a.png").convert("RGB"))
        F.paste(Image.fromarray(s[y0:y1, x0:x1]).resize((w * z, h * z), Image.NEAREST), (i * w * z, 20))
        nome = (ses / f"s63_d1INSP_AKYO0020T_{v}_gl2x/VIDEO.txt").read_text().strip()
        d, g = quadro_video(vid / nome, s, caixa)
        F.paste(Image.fromarray(g).resize((w * z, h * z), Image.LANCZOS if False else Image.NEAREST), (i * w * z, h * z + 50))
        dr.text((i * w * z + 4, 4), f"{v} sw1x ({cap}) x{z}", fill="black")
        dr.text((i * w * z + 4, h * z + 32), f"{v} OpenGL 2x (quadro mais parecido, dist {d:.1f}) x{z / 2:g}", fill="black")
        print(alvo, v, "dist video", round(d, 1), flush=True)
    F.save(saida / f"FOLHA_{alvo}_JP_ENTREGA_EXP_sw1x_gl2x.png")
