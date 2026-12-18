#!/usr/bin/env python3
"""Folha (29/11): "Pegou!" — GET! JP × Pegou! atual (aprovado) × Pegou! com composição corrigida, em Records representativos dos 2 discos
(D2 146 LOLICON vermelho, D2 113 amostra, D1 05/10 amostras, D1 40). 1× inteiro; 6× da faixa do letreiro; 12× e 24× de um trecho; perfil do
preenchimento linha a linha (faixas de cor); pixels avermelhados encostados no preenchimento marcados em ciano."""
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
R = Path("/home/mike/Documentos/Oreimo"); T = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
CASOS = [("D2 CUT_ORN146 (LOLICON, fundo vermelho)", "2", 146, R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/ORN146_ornament.png"),
         ("D2 CUT_ORN113", "2", 113, None), ("D1 CUT_ORN05", "1", 5, None), ("D1 CUT_ORN10", "1", 10, None), ("D1 CUT_ORN40", "1", 40, None)]


def paths(d, k, base):
    nome = f"CUT_ORN{k:02d}" if d == "1" else f"CUT_ORN{k}"
    jp = R / ("build/imagens/jp" if d == "1" else "build/imagens/disco2/jp") / f"image_cutin__{nome}.gim.png"
    b = base or R / ("build/imagens/jp" if d == "1" else "build/imagens/disco2/jp") / f"image_ornament__ORN{k:02d}.gim.png" if d == "1" else (base or R / f"build/imagens/disco2/jp/image_ornament__ORN{k}.gim.png")
    return [jp, T / f"antiga/D{d}/{nome}.png", T / f"corrigida/D{d}/{nome}.png"], b


def rgba(p): return np.array(Image.open(p).convert("RGBA")).astype(int)


def z(a, e, box=None, bg=(255, 255, 255), marca=None):
    im = Image.fromarray(a.astype(np.uint8), "RGBA"); im = im.crop(box) if box else im; im = im.resize((im.width * e, im.height * e), Image.NEAREST)
    b = Image.new("RGBA", im.size, bg + (255,)); b.alpha_composite(im); o = b.convert("RGB")
    if marca is not None:
        d = ImageDraw.Draw(o); x0, y0 = (box[0], box[1]) if box else (0, 0)
        for y, x in zip(*np.where(marca)):
            if box and not (box[0] <= x < box[2] and box[1] <= y < box[3]): continue
            d.rectangle([(x - x0) * e, (y - y0) * e, (x - x0) * e + e - 1, (y - y0) * e + e - 1], outline=(0, 230, 255), width=max(1, e // 6))
    return o


def vermelhos(C, B):
    red = (C[..., 0] > 150) & (C[..., 1] < 120) & (C[..., 2] < 110) & (C[..., 3] > 200); mud = np.abs(C - B).max(-1) > 30
    lar = (C[..., 0] - C[..., 2] > 60) & (C[..., 0] > 180) & (C[..., 1] > 130); pf = cv2.dilate(lar.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    r = red & mud & pf; r[:72] = False; return r


def perfil(C):
    """cor média do preenchimento (laranja→creme, sem contorno) por linha → faixa"""
    lar = (C[..., 0] - C[..., 2] > 40) & (C[..., 0] > 200) & (C[..., 1] > 120) & (C[..., 3] > 200)
    linhas = []
    for y in range(72, 128):
        linhas.append(C[y, lar[y], :3].mean(0) if lar[y].sum() >= 3 else np.array([255, 255, 255]))
    return np.array(linhas)


W = 3 * (128 * 6 + 16) + 20; can = Image.new("RGB", (W, 9000), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "'Pegou!' — composição corrigida (matriz única v12 final; só a ordem de composição muda) — 29/11", font=FB, fill="black")
d.text((10, 32), "Causa: contorno branco composto com cobertura (forma − letra) e miolo por cima → nos pixels de borda letra/contorno ~25 % do fundo atravessava "
       "(franja da cor do fundo; borda interna escura). Corrigido: contorno = forma inteira (opaco sob a letra), miolo por cima.", font=F, fill="black")
y = 64; COL = 128 * 6 + 16
for rot, dsc, k, base in CASOS:
    ps, bp = paths(dsc, k, base); A = [rgba(p) for p in ps]; B = rgba(bp); M = [None] + [vermelhos(a, B) for a in A[1:]]
    d.text((10, y), rot + "   —   colunas: GET! JP  |  Pegou! atual (aprovado)  |  Pegou! corrigido", font=FB, fill="black"); y += 26
    for i, a in enumerate(A): can.paste(z(a, 1), (10 + i * COL, y)); can.paste(z(a, 1, bg=(30, 30, 30)), (10 + i * COL + 140, y))
    y += 136
    for i, a in enumerate(A): can.paste(z(a, 6, (0, 72, 128, 128), marca=M[i]), (10 + i * COL, y))
    y += 56 * 6 + 4
    d.text((10, y), f"6× (linhas 72–127). Ciano = pixel avermelhado encostado no preenchimento — atual {int(M[1].sum())} · corrigido {int(M[2].sum())} "
           "(os restantes do corrigido são a borda externa contra o fundo e o fundo dentro das contraformas, como no GET!).", font=F, fill="black"); y += 24
    for i, a in enumerate(A):
        can.paste(z(a, 12, (2, 86, 34, 104), marca=M[i]), (10 + i * COL, y)); can.paste(z(a, 24, (8, 92, 22, 101), marca=M[i]), (10 + i * COL + 32 * 12 + 8, y))
    y += 18 * 12 + 4; d.text((10, y), "12× (x 2–33, y 86–103) e 24× (x 8–21, y 92–100)", font=F, fill="black"); y += 24
    d.text((10, y), "Preenchimento linha a linha (72–127), cor média de cada linha:", font=F, fill="black"); y += 22
    for i, a in enumerate(A):
        pf = perfil(a); strip = np.repeat(np.repeat(pf[:, None, :], 120, 1), 4, 0).astype(np.uint8); can.paste(Image.fromarray(strip), (10 + i * COL, y))
    y += 56 * 4 + 30
out = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/PEGOU_composicao_corrigida_29nov.png"; can.crop((0, 0, W, y)).save(out); print(out, y)
