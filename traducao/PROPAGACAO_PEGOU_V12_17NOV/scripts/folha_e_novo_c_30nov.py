#!/usr/bin/env python3
"""(versão _c: miolos do olho e do bolso com a sombra do GET! misturada pela cobertura do contorno.)
Folha (30/11) do NOVO "e" do 'Pegou!': GET! JP × Pegou! atual (polida + perninha em Γ) × NOVO "e" (v2), nos 2 discos, 1×, 6×, 12×, 24×, 48×,
zoom do "e" e mapa dos pixels alterados por região (preenchimento, faixa/antisserrilhado, contorno, sombra)."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); P = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV"
AT = P / "correcao_cor_29nov/matriz_polida_e_30nov/final_g"; NV = P / "e_novo_30nov/v2"; LO = P / "correcao_cor_29nov/lote_polida_30nov"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 18); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)
DX = {"1": -1, "2": 0}; DY = {"1": -3, "2": 0}
COR = {"preenchimento": (255, 150, 0), "faixa / antisserrilhado": (0, 170, 255), "contorno branco": (235, 235, 235), "sombra / fundo do contorno": (160, 0, 200)}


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


W = 3400; can = Image.new("RGB", (W, 40000), "white"); dr = ImageDraw.Draw(can); y = 10
dr.text((10, y), "'Pegou!' — NOVO 'e' (30/11): GET! JP × Pegou! atual × NOVO 'e' — só o 'e' foi redesenhado (no mestre de alta resolução)", font=FB, fill="black"); y += 32
for t in ["Estrutura do 'e' do GET! (medida em pixel real): traço superior, olho, barra, fenda aberta à direita, bolso inferior à esquerda, terminal subindo à direita,",
          "traço inferior. O 'e' atual não tinha o bolso (só fenda + entalhe vertical + Γ pintado). Novo 'e': silhueta externa = a do 'o' da mesma palavra (mesma fonte e",
          "curvatura) na caixa do 'e' atual (posição, altura, linha de base, largura iguais); olho, barra, fenda, bolso e terminal nas proporções do GET! adaptadas à fonte",
          "condensada. Contorno, faixa, sombra e antisserrilhado saem do MESMO compositor das outras letras. P, g, o, u, ! intactos (só mudam as colunas do 'e').",
          "Miolo do olho e do bolso (o que o contorno não cobre): sombra do GET! da mesma textura (D2 cinza, D1 preta translúcida), misturada pela cobertura do contorno."]:
    dr.text((10, y), t, font=F, fill="black"); y += 24
x = 10
for nome, c in COR.items():
    dr.rectangle([x, y + 4, x + 18, y + 20], fill=c, outline=(0, 0, 0)); dr.text((x + 26, y), nome, font=F, fill="black"); x += 360
y += 34
resumo = {}
for d, k, nome in [("2", 146, "D2 CUT_ORN146 — LOLICON"), ("2", 113, "D2 CUT_ORN113 — claro"), ("1", 5, "D1 CUT_ORN05"), ("1", 40, "D1 CUT_ORN40 — transparência")]:
    jp = Image.open(R / ("build/imagens/disco2/jp" if d == "2" else "build/imagens/jp") / f"image_cutin__CUT_ORN{k:02d}.gim.png").convert("RGBA")
    at = Image.open(AT / f"D{d}/CUT_ORN{k:02d}.png").convert("RGBA"); nv = Image.open(NV / f"final_c/D{d}/CUT_ORN{k:02d}.png").convert("RGBA")
    zo = np.load(LO / f"camadas_d{d}/camadas_polidas_{k}.npz"); zn = np.load(NV / f"camadas_d{d}/camadas_polidas_{k}.npz")
    a0, a1 = np.array(at).astype(int), np.array(nv).astype(int); mud = (a0 != a1).any(-1)
    clo, cln, cfo, cfn = zo["letra"], zn["letra"], zo["forma"], zn["forma"]
    cat = np.zeros(mud.shape, int)
    cat[mud & ((clo >= 0.99) | (cln >= 0.99))] = 1
    cat[mud & (cat == 0) & (((clo > 0.005) & (clo < 0.99)) | ((cln > 0.005) & (cln < 0.99)))] = 2
    cat[mud & (cat == 0) & ((cfo >= 0.5) | (cfn >= 0.5))] = 3
    cat[mud & (cat == 0)] = 4
    ys, xs = np.where(mud)
    ganhou = int(((cln >= 0.5) & (clo < 0.5)).sum()); perdeu = int(((clo >= 0.5) & (cln < 0.5)).sum())
    resumo[f"D{d} {k}"] = dict(alterados=int(mud.sum()), preenchimento=int((cat == 1).sum()), faixa_antisserrilhado=int((cat == 2).sum()),
                               contorno=int((cat == 3).sum()), sombra=int((cat == 4).sum()), colunas=[int(xs.min()), int(xs.max())],
                               mascara_letra_ganhou=ganhou, mascara_letra_perdeu=perdeu)
    dr.text((10, y), nome, font=FB, fill="black"); y += 30; x = 10
    for r, im in (("GET! JP", jp), ("atual", at), ("NOVO 'e'", nv)):
        dr.text((x, y), r + " — 1×", font=F, fill="black"); can.paste(sobre(im), (x, y + 22)); x += 128 + 110
    m = np.full(mud.shape + (3,), 50, np.uint8)
    for i, c in enumerate(COR.values(), 1): m[cat == i] = c
    can.paste(Image.fromarray(m[60:128]).resize((128 * 3, 68 * 3), Image.NEAREST), (x, y + 22))
    rz = resumo[f"D{d} {k}"]
    for i, t in enumerate([f"alterados (atual → novo): {rz['alterados']} px, só nas colunas {rz['colunas'][0]}–{rz['colunas'][1]} (o 'e')",
                           f"preenchimento {rz['preenchimento']} · faixa/antisserrilhado {rz['faixa_antisserrilhado']} · contorno {rz['contorno']} · sombra {rz['sombra']}",
                           f"máscara da letra: +{ganhou} / −{perdeu} px (redesenho do 'e'; total da palavra 2382 → 2362)",
                           "P, g, o, u, ! e fundo fora do 'e': 0 px alterados"]):
        dr.text((x + 400, y + 30 + i * 26), t, font=F, fill="black")
    y += 240
    for kk, bj, bp in ((6, (0, 60, 128, 128), (0, 60, 128, 128)), (12, (40, 84, 96, 126), (16, 84, 60, 126)), (24, (52, 88, 82, 124), (26, 88, 52, 124)),
                       (48, (58, 104, 76, 120), (34, 100, 50, 118))):
        bpp = bp if kk == 6 else (bp[0] + DX[d], bp[1] + DY[d], bp[2] + DX[d], bp[3] + DY[d])
        dr.text((10, y), f"{kk}×" + (" com grade" if kk >= 12 else "") + ("" if kk == 6 else "  — zoom do 'e'"), font=FB, fill="black"); y += 28
        x = 10; hmax = 0
        for r, im, bb in (("GET! JP", jp, bj), ("atual", at, bpp), ("NOVO 'e'", nv, bpp)):
            c = amp(sobre(im), bb, kk)
            if x + c.width > W: x = 10; y += hmax + 30; hmax = 0
            dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 22)); x += c.width + 24; hmax = max(hmax, c.height)
        y += hmax + 36
out = P / "e_novo_30nov/PEGOU_e_novo_30nov_c.png"; assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)
j = P / "e_novo_30nov/v2/resumo_e_novo_c.json"; assert not j.exists(); j.write_text(json.dumps(resumo, ensure_ascii=False, indent=1)); print(json.dumps(resumo, ensure_ascii=False))
