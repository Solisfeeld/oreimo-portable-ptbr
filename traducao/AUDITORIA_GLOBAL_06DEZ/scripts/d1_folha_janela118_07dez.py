#!/usr/bin/env python3
"""D1 AKYO_0030A, janela de Record do bloco 118 (07/12/2026, noite 4): folha JP × entrega × EXP dos ícones da janela
(os_icon "USAR?"/"USOU!!" + ícone do Record), em software 1× (capturas) e OpenGL 2× (quadro do vídeo mais parecido com a
captura sw1x ampliada, na região do ícone). Só leitura.
Uso: SAIDA SESSOES_DIR VIDEO_DIR  (sessões s72–s74 *_sw1x_janela118 e s75–s77 *_gl2x_janela118 de testes/visuais/etapaE_07dez)"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw
saida, ses, vid = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); saida.mkdir(parents=True, exist_ok=True)
VER = {"JP": ("s74", "s77"), "ENTREGA": ("s73", "s76"), "EXP": ("s72", "s75")}
ALVOS = {"janela_USAR": ("wL2", (0, 0, 120, 60)), "janela_USOU": ("wQ", (0, 0, 120, 60))}


def sessao(prefixo, modo):
    return next(ses.glob(f"{prefixo}_d1INSP_AKYO0030A_*_{modo}_janela118"))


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
    x0, y0, x1, y1 = caixa; w, h = x1 - x0, y1 - y0; z = 4
    F = Image.new("RGB", (3 * w * z, 2 * h * z + 50), "white"); dr = ImageDraw.Draw(F)
    for i, (v, (ps, pg)) in enumerate(VER.items()):
        s = np.array(Image.open(sessao(ps, "sw1x") / f"capturas/{cap}_a.png").convert("RGB"))
        F.paste(Image.fromarray(s[y0:y1, x0:x1]).resize((w * z, h * z), Image.NEAREST), (i * w * z, 20))
        dr.text((i * w * z + 4, 4), f"{v} sw1x ({cap}) x{z}", fill="black")
        try:
            nome = (sessao(pg, "gl2x") / "VIDEO.txt").read_text().strip()
            d, g = quadro_video(vid / nome, s, caixa)
            F.paste(Image.fromarray(g).resize((w * z, h * z), Image.NEAREST), (i * w * z, h * z + 50))
            dr.text((i * w * z + 4, h * z + 32), f"{v} OpenGL 2x (quadro mais parecido, dist {d:.1f}) x{z / 2:g}", fill="black")
        except StopIteration:
            dr.text((i * w * z + 4, h * z + 32), f"{v} OpenGL 2x: sessão ausente", fill="black")
    F.save(saida / f"FOLHA_{alvo}_JP_ENTREGA_EXP_sw1x_gl2x.png")
    print(saida / f"FOLHA_{alvo}_JP_ENTREGA_EXP_sw1x_gl2x.png")
