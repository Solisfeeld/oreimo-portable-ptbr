#!/usr/bin/env python3
"""Folha de AVALIAÇÃO (30/11): GET! JP × 'Pegou!' candidata atual (polida + perninha em Γ), nos 2 discos, 1×, 6×, 12×, 24×, 48×, com o mapa
dos pixels alterados em relação ao aprovado (22NOV_k) por região. Conclusão da análise: nenhuma proposta alternativa superior dentro das regras."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); C = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
E = C / "matriz_polida_e_30nov"; L = C / "lote_polida_30nov"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 18); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)
DX = {"1": -1, "2": 0}; DY = {"1": -3, "2": 0}
conf = json.loads((L / "conferencia_lote_b.json").read_text())


def xadrez(w, h, k=4):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def sobre(im):
    bg = xadrez(*im.size); bg.alpha_composite(im); return bg.convert("RGB")


def amp(im, box, k):
    c = im.crop(box).resize(((box[2] - box[0]) * k, (box[3] - box[1]) * k), Image.NEAREST)
    if k >= 12:
        d = ImageDraw.Draw(c)
        for x in range(0, c.width + 1, k): d.line([(x, 0), (x, c.height)], fill=(70, 70, 70))
        for y in range(0, c.height + 1, k): d.line([(0, y), (c.width, y)], fill=(70, 70, 70))
    return c


W = 3400; can = Image.new("RGB", (W, 30000), "white"); dr = ImageDraw.Draw(can); y = 10
dr.text((10, y), "'Pegou!' — AVALIAÇÃO GERAL (30/11): GET! JP × candidata atual (polida + perninha em Γ). Nenhuma alternativa superior encontrada dentro das regras.", font=FB, fill="black"); y += 32
for t in ["Medidas (texturas com fundo transparente/escuro, D2 116/131, D1 40/41): contorno branco GET! p50 1,0 / média 1,26–1,48 × Pegou! 1,0 / 1,33–1,52; sombra (px, alfa, L) equivalente;",
          "degradê/brilho por linha: Δ médio 4,7–7,3 níveis (só a 1ª linha do topo difere: borda parcial do desenho aprovado). Diferenças restantes = desenho aprovado: 6 letras em 118 px",
          "(GET!: 4 em 101 px), traço 8 px (GET! 7–10), letras mais juntas (menos branco entre elas). Mudá-las exigiria engrossar/redesenhar os glifos — proibido.",
          "Mapa (aprovado 22NOV_k → atual): laranja = preenchimento cheio (0 px alterados); azul = faixa/borda recomposta; magenta = alterado; vermelho = alterado FORA do lettering (0)."]:
    dr.text((10, y), t, font=F, fill="black"); y += 24
y += 8
for d, k, nome in [("2", 146, "D2 CUT_ORN146 — LOLICON"), ("2", 113, "D2 CUT_ORN113 — claro"), ("1", 5, "D1 CUT_ORN05"), ("1", 40, "D1 CUT_ORN40 — transparência")]:
    jp = Image.open(R / ("build/imagens/disco2/jp" if d == "2" else "build/imagens/jp") / f"image_cutin__CUT_ORN{k:02d}.gim.png").convert("RGBA")
    at = Image.open(E / f"final_g/D{d}/CUT_ORN{k:02d}.png").convert("RGBA")
    ap = Image.open(conf[f"D{d} CUT_ORN{k:02d}"]["aprovado_abs"]).convert("RGBA")
    z = np.load(L / f"camadas_d{d}/camadas_polidas_{k}.npz"); cl, cf = z["letra"], z["forma"]
    dr.text((10, y), nome, font=FB, fill="black"); y += 30; x = 10
    for r, im in (("GET! JP", jp), ("candidata atual", at)):
        dr.text((x, y), r + " — 1×", font=F, fill="black"); can.paste(sobre(im), (x, y + 22)); x += 128 + 140
    a0, a1 = np.array(ap).astype(int), np.array(at).astype(int); mud = (a0 != a1).any(-1)
    m = np.full(cl.shape + (3,), 60, np.uint8); letra = (cf > 0.005) | (cl > 0.005)
    m[(cl > 0.005) & (cl < 0.99)] = (0, 150, 220); m[cl >= 0.99] = (255, 150, 0); m[mud & letra] = (230, 0, 200); m[mud & ~letra] = (255, 0, 0)
    fora = int((mud & ~letra).sum()); cheios = int((mud & (cl >= 0.99)).sum())
    can.paste(Image.fromarray(m[60:128]).resize((128 * 3, 68 * 3), Image.NEAREST), (x, y + 22))
    dr.text((x + 400, y + 40), f"alterados vs. aprovado: {int(mud.sum())} px", font=F, fill="black")
    dr.text((x + 400, y + 66), f"preenchimento cheio alterado: {cheios} px", font=F, fill="black")
    dr.text((x + 400, y + 92), f"fora do lettering: {fora} px", font=F, fill="black")
    y += 240
    for kk, b in ((6, (0, 60, 128, 128)), (12, (0, 74, 50, 128)), (24, (24, 86, 50, 122)), (48, (34, 100, 50, 116))):
        bp = b if kk == 6 else (b[0] + DX[d], b[1] + DY[d], b[2] + DX[d], b[3] + DY[d])
        bg = b if kk == 6 else {12: (8, 74, 58, 128), 24: (56, 88, 82, 124), 48: (60, 106, 76, 122)}[kk]
        dr.text((10, y), f"{kk}×" + (" com grade" if kk >= 12 else "") + ("" if kk == 6 else "  (GET!: região equivalente do 'G'/'e'; Pegou!: 'P'/'e')"), font=FB, fill="black"); y += 28
        x = 10; hmax = 0
        for r, im, bb in (("GET! JP", jp, bg), ("candidata atual", at, bp)):
            c = amp(sobre(im), bb, kk)
            if x + c.width > W: x = 10; y += hmax + 30; hmax = 0
            dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 22)); x += c.width + 24; hmax = max(hmax, c.height)
        y += hmax + 36
out = C / "PEGOU_avaliacao_get_x_atual_30nov.png"; assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)
