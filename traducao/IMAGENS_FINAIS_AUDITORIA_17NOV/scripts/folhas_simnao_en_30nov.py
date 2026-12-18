#!/usr/bin/env python3
"""Folhas de comparação do SIM/NÃO harmonizado com o EN (30/11). Só leitura das candidatas; gera PNGs novos (recusa sobrescrever).
1) Uma folha por arquivo (image_ornament/ORN100 128×128, image_main/ORN100 64×48, image_ornament/ORN101, image_main/ORN101):
   JP | EN | Figma (captura) | candidata(s) — em 1×, 6×, 12× e ampliação do lettering (24× no 128, 36× no 64×48).
   Figma: só existe a captura 322×124 do Mike (ícones 64×48 a ~2,37×, fundo cinza, sem alfa) → mostrada como referência, reamostrada para a
   escala de cada linha (no 128×128 é a mesma captura do pequeno: não existe 128 do Figma).
2) Complemento do espaçamento: YES (EN) | SIM atual (v1) | SIM corrigido (v2) em 1×, 6×, 12× e 24× (128×128 e 64×48).
Uso: build/venv/bin/python folhas_simnao_en_30nov.py   (sufixo _b: 1ª geração sem o espaçamento mínimo dos rótulos, preservada)"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; B = R / "build/imagens/disco2"
C = IF / "candidatas/d2/simnao_en_30nov"; OUTD = IF / "folhas"
CAP = Path("/home/mike/Imagens/Capturas de tela/Captura de tela de 2026-11-29 18-58-03.png")
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 26)
FIGMA = {100: (4, 7, 155, 121), 101: (167, 7, 319, 121)}     # painéis da captura (64×48 a ~2,37×)
LETRAS = {"ornament": (14, 34, 102, 90), "main": (4, 12, 40, 36)}   # recorte do lettering


def xadrez(w, h, k):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def ampliar(im, k, caixa=None):
    """amplia por vizinho mais próximo e só DEPOIS põe o xadrez (o xadrez acompanha a ampliação: 1 casa = 4 px nativos)"""
    im = im.convert("RGBA")
    if caixa: im = im.crop(caixa)
    g = im.resize((im.width * k, im.height * k), Image.NEAREST); bg = xadrez(g.width, g.height, 4 * k); bg.alpha_composite(g)
    return bg.convert("RGB")


def figma(k, tipo):
    """captura → imagem do tamanho do recurso (64×48; para o 128 o mesmo painel, sem equivalente real)"""
    p = Image.open(CAP).convert("RGBA").crop(FIGMA[k])
    if tipo == "main":
        return p.resize((64, 48), Image.LANCZOS)
    q = Image.new("RGBA", (128, 128), (0, 0, 0, 0)); r = p.resize((128, 96), Image.LANCZOS); q.paste(r, (0, 16)); return q


def folha(nome, titulo, notas, colunas, tipo):
    """colunas = [(rótulo, Image)]; linhas: 1×, 6×, 12×, lettering"""
    esc = [("1×", 1, None), ("6×", 6, None), ("12×", 12, None if tipo == "main" else LETRAS["ornament"]),
           ("ampliação do lettering " + ("36×" if tipo == "main" else "24×"), 36 if tipo == "main" else 24, LETRAS[tipo])]
    linhas = [[ampliar(im, k, cx) for _, im in colunas] for _, k, cx in esc]
    W = max(sum(max(i.width, 330) for i in l) + 30 * len(l) for l in linhas) + 20
    H = 60 + 26 * len(notas) + sum(max(i.height for i in l) + 70 for l in linhas)
    can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
    d.text((10, y), titulo, font=FB, fill="black"); y += 40
    for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
    for (rot, k, cx), l in zip(esc, linhas):
        y += 12; d.text((10, y), rot + ("" if cx is None else f" (recorte x {cx[0]}–{cx[2]}, y {cx[1]}–{cx[3]})"), font=FB, fill=(150, 0, 0)); y += 32
        x = 10
        for (cr, _), im in zip(colunas, l):
            d.text((x, y), cr, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 330) + 30
        y += max(i.height for i in l) + 26
    out = OUTD / nome; assert not out.exists(), out
    can.save(out); out.chmod(0o444); print(out, can.size)


def main():
    for k, txt, en_txt in ((100, "SIM", "YES"), (101, "NÃO", "NO")):
        for tipo, dim in (("ornament", "128×128"), ("main", "64×48")):
            cols = [("JP", Image.open(B / f"jp/image_{tipo}__ORN{k}.gim.png")), (f"EN ({en_txt})", Image.open(B / f"en/image_{tipo}__ORN{k}.gim.png")),
                    ("Figma (captura" + (", sem 128 real)" if tipo == "ornament" else ")"), figma(k, tipo))]
            if k == 100:
                cols += [("SIM v1 (atual)", Image.open(C / f"ORN100_{tipo}_SIM_v1.png")), ("SIM v2 (espaçamento do YES)", Image.open(C / f"ORN100_{tipo}_SIM_v2_espaco.png"))]
            else:
                cols += [("NÃO — nova candidata", Image.open(C / f"ORN101_{tipo}_NAO_v1.png"))]
            notas = [f"Destino: RES.DAT image_{tipo}/ORN{k}.gim ({dim}). Candidata harmonizada com o lettering do EN: traço 3,72 px, itálico e ritmo decrescente medidos no EN;"
                     " fundo = faixa do EN sem as letras; alfa = EN; ≤ 256 cores; PNG → GIM → PNG 0 px. NÃO aprovada; fora do manifesto e dos cut-ins."]
            if tipo == "main":
                notas.append("64×48 = redução 0,375 do 128 (mesmo método dos Records e do próprio EN): traço ≈ 1,4 px; mesma geometria, só a escala muda.")
            folha(f"SIMNAO_EN_ORN{k}_{tipo}_30nov_b.png", f"ORN{k} {txt} — image_{tipo} {dim}: JP | EN | Figma | candidata", notas, cols, tipo)
    for tipo, dim in (("ornament", "128×128"), ("main", "64×48")):
        cols = [("YES (EN original)", Image.open(B / f"en/image_{tipo}__ORN100.gim.png")), ("SIM atual (v1)", Image.open(C / f"ORN100_{tipo}_SIM_v1.png")),
                ("SIM corrigido (v2)", Image.open(C / f"ORN100_{tipo}_SIM_v2_espaco.png"))]
        notas = ["Vão visual médio (mínimo) entre letras, 128×128: YES Y–E 12,8 (8) · E–S 21,9 (12) | SIM v1 S–I 10,3 (4) · I–M 5,5 (5) | SIM v2 S–I 12,8 (7) · I–M 12,3 (12).",
                 "Alturas (esqueleto) S / I / M: v1 26,5 / 23,1 / 18,7 | v2 26,5 / 22,7 / 18,7 (I = 0,857 × S, a proporção E/Y do YES); nenhuma letra comprimida.",
                 "Pés v2 78,3 / 70,4 / 63,7 (YES 79,2 / 71,5 / 63,8). Palavra centrada em x 55,3 (YES 58,0): mais à direita a faixa encolheria o M."]
        esc_cols = cols
        linhas = [("1×", 1, None), ("6×", 6, None), ("12×", 12, None), ("24×", 24, LETRAS[tipo])]
        imgs = [[ampliar(im, k, cx) for _, im in esc_cols] for _, k, cx in linhas]
        W = max(sum(max(i.width, 330) for i in l) + 30 * len(l) for l in imgs) + 20; H = 60 + 26 * len(notas) + sum(max(i.height for i in l) + 70 for l in imgs)
        can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
        d.text((10, y), f"ORN100 — espaçamento do SIM ({dim}): YES original × SIM atual × SIM corrigido", font=FB, fill="black"); y += 40
        for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
        for (rot, k, cx), l in zip(linhas, imgs):
            y += 12; d.text((10, y), rot + ("" if cx is None else f" (recorte x {cx[0]}–{cx[2]}, y {cx[1]}–{cx[3]})"), font=FB, fill=(150, 0, 0)); y += 32; x = 10
            for (cr, _), im in zip(esc_cols, l):
                d.text((x, y), cr, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 330) + 30
            y += max(i.height for i in l) + 26
        out = OUTD / f"SIM_espacamento_YES_v1_v2_{tipo}_30nov_b.png"; assert not out.exists(), out
        can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
