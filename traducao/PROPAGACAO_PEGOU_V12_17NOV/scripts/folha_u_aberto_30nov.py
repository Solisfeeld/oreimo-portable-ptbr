#!/usr/bin/env python3
"""Folha (30/11) do "u" ABERTO 1 px: GET! JP × Pegou! atual ("e" +1 px) × "u" aberto 1 px, nos 2 discos, 1×, 6×, 12×, 24×, 48×,
zoom do "e" e mapa dos pixels alterados por região (preenchimento, faixa/antisserrilhado, contorno, sombra)."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); P = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV"
AT = P / "e_largo_30nov/final"; NV = P / "eu_largo_30nov"; LO = P / "e_largo_30nov"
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
dr.text((10, y), "'Pegou!' — 'u' ABERTO 1 px (30/11): GET! JP × Pegou! atual ('e' +1 px) × 'u' aberto 1 px — mesma lógica do 'e', sem reconstrução", font=FB, fill="black"); y += 32
for t in ["Base = a versão atual ('e' 1 px mais largo, sem Γ). No mestre de alta resolução, só a faixa de colunas do MIOLO do 'u' (vão entre as hastes) foi esticada",
          "(interpolação suave, sem duplicar coluna) em exatamente 1 px a 1×: hastes, curvas laterais, altura e linha de base iguais; miolo 3 → 4 px; base do 'u' 1 px mais larga.",
          "P, e, g, o idênticos e no mesmo lugar; o '!' anda 1 px para a direita, idêntico. Largura do 'u' 18 → 19 px; altura 26 → 26; espaços o–u 1 → 1 px e u–! 3 → 3 px.",
          "A sombra do '!', agora mais perto da borda direita, é cortada na borda (no compositor ela voltava pela esquerda — corrigido: colunas 0–3 iguais à base)."]:
    dr.text((10, y), t, font=F, fill="black"); y += 24
x = 10
for nome, c in COR.items():
    dr.rectangle([x, y + 4, x + 18, y + 20], fill=c, outline=(0, 0, 0)); dr.text((x + 26, y), nome, font=F, fill="black"); x += 360
y += 34
resumo = {}
for d, k, nome in [("2", 146, "D2 CUT_ORN146 — LOLICON"), ("2", 113, "D2 CUT_ORN113 — claro"), ("1", 5, "D1 CUT_ORN05"), ("1", 40, "D1 CUT_ORN40 — transparência")]:
    jp = Image.open(R / ("build/imagens/disco2/jp" if d == "2" else "build/imagens/jp") / f"image_cutin__CUT_ORN{k:02d}.gim.png").convert("RGBA")
    at = Image.open(AT / f"D{d}/CUT_ORN{k:02d}.png").convert("RGBA"); nv = Image.open(NV / f"final/D{d}/CUT_ORN{k:02d}.png").convert("RGBA")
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
    for r, im in (("GET! JP", jp), ("atual ('e' +1)", at), ("'u' aberto 1 px", nv)):
        dr.text((x, y), r + " — 1×", font=F, fill="black"); can.paste(sobre(im), (x, y + 22)); x += 128 + 110
    m = np.full(mud.shape + (3,), 50, np.uint8)
    for i, c in enumerate(COR.values(), 1): m[cat == i] = c
    can.paste(Image.fromarray(m[60:128]).resize((128 * 3, 68 * 3), Image.NEAREST), (x, y + 22))
    rz = resumo[f"D{d} {k}"]
    for i, t in enumerate([f"alterados (atual → 'u' aberto): {rz['alterados']} px, colunas {rz['colunas'][0]}–{rz['colunas'][1]} (metade direita do 'u' + '!')",
                           f"preenchimento {rz['preenchimento']} · faixa/antisserrilhado {rz['faixa_antisserrilhado']} · contorno {rz['contorno']} · sombra {rz['sombra']}",
                           f"largura do 'u' 18 → 19 px; altura 26 → 26; espaços o–u 1 → 1 px, u–! 3 → 3 px",
                           "P, e, g, o e fundo à esquerda do 'u': 0 px alterados; '!': idêntico, 1 px à direita"]):
        dr.text((x + 400, y + 30 + i * 26), t, font=F, fill="black")
    y += 240
    for kk, bj, bp in ((6, (0, 60, 128, 128), (0, 60, 128, 128)), (12, (78, 84, 126, 126), (84, 84, 128, 126)), (24, (80, 88, 106, 124), (90, 88, 116, 124)),
                       (48, (84, 100, 100, 118), (95, 104, 111, 122))):
        bpp = bp if kk == 6 else (bp[0] + DX[d], bp[1] + DY[d], bp[2] + DX[d], bp[3] + DY[d])
        dr.text((10, y), f"{kk}×" + (" com grade" if kk >= 12 else "") + ("" if kk == 6 else "  — zoom do 'u' (GET!: 't' e '!' como referência de hastes)"), font=FB, fill="black"); y += 28
        x = 10; hmax = 0
        for r, im, bb in (("GET! JP", jp, bj), ("atual ('e' +1)", at, bpp), ("'u' aberto 1 px", nv, bpp)):
            c = amp(sobre(im), bb, kk)
            if x + c.width > W: x = 10; y += hmax + 30; hmax = 0
            dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 22)); x += c.width + 24; hmax = max(hmax, c.height)
        y += hmax + 36
out = P / "eu_largo_30nov/PEGOU_u_aberto_30nov.png"; assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)
j = P / "eu_largo_30nov/resumo_u_aberto.json"; assert not j.exists(); j.write_text(json.dumps(resumo, ensure_ascii=False, indent=1)); print(json.dumps(resumo, ensure_ascii=False))
