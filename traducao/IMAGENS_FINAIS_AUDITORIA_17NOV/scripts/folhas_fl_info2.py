#!/usr/bin/env python3
"""Folha do fl_info2 (D2): JP × EN × PT anterior × nova — imagem inteira, faixa do título a 8× e o texto a 14×, com guias
(caixa da tinta do JP em azul) e as medidas.  build/venv/bin/python folhas_fl_info2.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def sobre(x, bg=(110, 110, 110)):
    a = x[..., 3:].astype(float) / 255
    return np.clip(x[..., :3] * a + np.array(bg) * (1 - a), 0, 255).astype(np.uint8)


def main():
    itens = [("JP", ROOT / "build/imagens/disco2/jp/image_main__fl_info2.gim.png"), ("EN", ROOT / "build/imagens/disco2/en/image_main__fl_info2.gim.png"),
             ("PT anterior", OUT / "candidatas/_HISTORICO_FLINFO2/fl_info2_PT_anterior.png"), ("NOVA", OUT / "candidatas/d2/fl_info2.gim.gz.png")]
    ims = [(n, sobre(np.array(Image.open(p).convert("RGBA")))) for n, p in itens]
    m = json.load(open(OUT / "candidatas/d2/medidas_fl_info2.json"))
    def guia(a, s):
        z = Image.fromarray(amp(a[0:26, 0:140], s)); d = ImageDraw.Draw(z)
        d.rectangle([8 * s, 6 * s, 112 * s - 1, 17 * s - 1], outline=(0, 90, 255), width=1)       # tinta do JP: x 8–111, y 6–16
        return np.array(z)
    rows = [lin([rot(a, n) for n, a in ims]),
            col([rot(guia(a, 8), f"{n} — faixa do título, 8× (azul = caixa da tinta do JP: x 8–111, y 6–16)") for n, a in ims]),
            col([rot(amp(a[2:23, 4:116], 14), f"{n} — texto, 14×") for n, a in ims[::3]])]
    j, p = m["jp"], m["pt"]
    t = [f"JP (kanas, 9 caracteres): tinta x {j['tinta_x'][0]}–{j['tinta_x'][1]} (largura {j['largura']} px) · y {j['tinta_y'][0]}–{j['tinta_y'][1]} (altura {j['altura']} px) · "
         f"{j['glifos']} caracteres · vão médio {j['vao_medio']} px (vãos {j['vaos']})",
         f"NOVA «Informações»: tinta x {p['tinta_x'][0]}–{p['tinta_x'][1]} (largura {p['largura']} px) · versais (I) y 6–16 (altura 11 px = kanas) · "
         f"tinta total y {p['tinta_y'][0]}–{p['tinta_y'][1]} (til do õ e cedilha do ç inclusos) · {p['letras']} letras · vão médio {p['vao_medio_medido']} px (vãos {p['vaos_medidos']})",
         f"Mesma régua nos dois (colunas sem tinta no tamanho real). Fonte e cor do PT anterior (M PLUS Rounded 1c Black, verde do JP); corpo {m['corpo_px']} px; "
         f"cedilha até y {m['cedilha_ate_y']} (linha pontilhada em y {m['linha_pontilhada_y']}); pixels alterados fora do texto: {m['px_alterados_fora_da_faixa']}"]
    im = Image.new("RGB", (1600, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D2_fl_info2_informacoes.png")
    print("\n".join(t))


if __name__ == "__main__":
    main()
