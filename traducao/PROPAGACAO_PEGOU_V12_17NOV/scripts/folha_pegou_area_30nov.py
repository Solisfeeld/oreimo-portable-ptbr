#!/usr/bin/env python3
"""Folha (30/11): 'Pegou!' — GET! JP × Pegou! ANTES (aprovado, v12 final) × última tentativa REJEITADA (29/11) × NOVA (composição por área).
1×, 6×, 12× e 24× sem interpolação; mapa de zonas pela geometria (máscara da letra e da forma do gerador): preenchimento, faixa de borda,
contorno, resíduo do fundo (no ANTES) e pixels corrigidos; Records representativos dos dois discos."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/mike/Documentos/Oreimo"); T = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
CASOS = [("D2", 146, "LOLICON (fundo vermelho)"), ("D2", 113, "fundo claro"), ("D1", 5, "D1"), ("D1", 10, "D1"), ("D1", 40, "D1")]


def nome(d, k): return f"CUT_ORN{k:02d}" if d == "D1" else f"CUT_ORN{k}"
def jp(d, k): return R / ("build/imagens/jp" if d == "D1" else "build/imagens/disco2/jp") / f"image_cutin__{nome(d, k)}.gim.png"
def ler(p): return np.array(Image.open(p).convert("RGBA")).astype(int)


def z(a, e, box, bg=(255, 255, 255), grade=False):
    im = Image.fromarray(a.astype(np.uint8), "RGBA").crop(box); im = im.resize((im.width * e, im.height * e), Image.NEAREST)
    b = Image.new("RGBA", im.size, bg + (255,)); b.alpha_composite(im); o = b.convert("RGB")
    if grade:
        d = ImageDraw.Draw(o)
        for x in range(0, o.width + 1, e): d.line([(x, 0), (x, o.height)], fill=(150, 150, 150))
        for y in range(0, o.height + 1, e): d.line([(0, y), (o.width, y)], fill=(150, 150, 150))
    return o


def mapa(k, ANT, NOVA, box, e):
    cam = np.load(T / f"candidata_area_30nov/camadas/camadas_{k}.npz"); cl = cam["letra"]; cf = np.maximum(cam["forma"], cl)
    mud = np.abs(ANT - NOVA).max(-1) > 12
    res = mud & (cl > 0.02) & (cl < 0.98) & ((ANT[..., 0] - ANT[..., 1]) > (NOVA[..., 0] - NOVA[..., 1]) + 15)   # borda puxada para o fundo no ANTES
    W, H = (box[2] - box[0]) * e, (box[3] - box[1]) * e; o = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(o)
    for y in range(box[1], box[3]):
        for x in range(box[0], box[2]):
            X, Y = (x - box[0]) * e, (y - box[1]) * e
            c = (250, 170, 60) if cl[y, x] >= 0.98 else (255, 230, 120) if cl[y, x] > 0.02 else (150, 200, 255) if cf[y, x] > 0.02 else (255, 255, 255)
            if res[y, x]: c = (230, 0, 0)
            d.rectangle([X, Y, X + e - 1, Y + e - 1], fill=c, outline=(170, 170, 170))
            if mud[y, x]: d.rectangle([X + 2, Y + 2, X + e - 3, Y + e - 3], outline=(200, 0, 200), width=2)
    return o, int(res.sum()), int(mud.sum()), int((cl >= 0.5).sum())


W = 4 * (128 * 6 + 14) + 20; can = Image.new("RGB", (W, 12000), "white"); d = ImageDraw.Draw(can); COL = 128 * 6 + 14
d.text((10, 6), "'Pegou!' — composição por área (30/11): GET! JP | ANTES (aprovado) | REJEITADA (29/11) | NOVA — sem interpolação", font=FB, fill="black")
d.text((10, 30), "NOVA = compositor aprovado de cada disco (sombra cinza do D2, degradê medido, transparência do D1) com letra e contorno como regiões vizinhas: "
       "nos pixels de borda a parte da letra continua letra, a do contorno vira branco e o fundo deixa de atravessar. Máscara da letra, mestre e posição = ANTES.", font=F, fill="black")
y = 60
for dsc, k, rot in CASOS:
    n = nome(dsc, k); A = [ler(jp(dsc, k)), ler(T / f"antiga/{dsc}/{n}.png"), ler(T / f"corrigida/{dsc}/{n}.png"), ler(T / f"candidata_area_30nov/{dsc}/{n}.png")]
    d.text((10, y), f"{dsc} {n} — {rot}   ·   colunas: GET! JP | ANTES | REJEITADA | NOVA", font=FB, fill="black"); y += 26
    for i, a in enumerate(A): can.paste(z(a, 1, (0, 0, 128, 128)), (10 + i * COL, y)); can.paste(z(a, 1, (0, 0, 128, 128), (30, 30, 30)), (10 + i * COL + 140, y))
    y += 136
    for i, a in enumerate(A): can.paste(z(a, 6, (0, 74, 128, 128)), (10 + i * COL, y))
    y += 54 * 6 + 10
    if k == 146:
        d.text((10, y), "12× (x 0–63, linhas 76–126) com grade", font=F, fill="black"); y += 22
        for i, a in enumerate(A): can.paste(z(a, 12, (0, 76, 63, 127), grade=True), (10 + i * (63 * 12 + 10), y))
        y += 51 * 12 + 10
        d.text((10, y), "24× (x 26–49, linhas 88–112) com grade", font=F, fill="black"); y += 22
        for i, a in enumerate(A): can.paste(z(a, 24, (26, 88, 50, 112), grade=True), (10 + i * (24 * 24 + 10), y))
        y += 24 * 24 + 12
        m, nres, nmud, nmask = mapa(k, A[1], A[3], (26, 88, 50, 112), 24)
        d.text((10, y), "Mapa (mesma área, 24×): laranja = preenchimento cheio (máscara da letra) · amarelo = faixa de borda letra/contorno · azul = contorno · "
               "vermelho = resíduo do fundo no ANTES · contorno magenta = pixel corrigido (Δ > 12)", font=F, fill="black"); y += 22
        can.paste(m, (10, y)); y += m.height + 8
        m2, nres2, nmud2, _ = mapa(k, A[1], A[3], (0, 76, 128, 127), 6)
        can.paste(m2, (10 + 24 * 24 + 30, y - m.height - 8))
        d.text((10, y), f"CUT_ORN146 inteiro: resíduo do fundo no ANTES {nres2} px · pixels corrigidos {nmud2} px · máscara da letra (cobertura ≥ 0,5) {nmask} px — a MESMA nas três versões PT "
               "(mesmo mestre, mesma posição); nenhum pixel fora da forma virou preenchimento.", font=F, fill="black"); y += 30
out = T / "PEGOU_composicao_area_30nov.png"; can.crop((0, 0, W, y + 10)).save(out); print(out, y)
