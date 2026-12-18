#!/usr/bin/env python3
"""Folhas (30/11) do POLIMENTO FINAL do 'Pegou!':
A) PEGOU_polida_comparacao_30nov.png — GET! JP | matriz atual 'faixa' | POLIDA; 1×, 6×, 12×, 24×, 48× sem interpolação; 5 amostras
   (vermelho/LOLICON, claro, D1 com branco/cinza/azul); a POLIDA sobre fundos sólidos (escuro, azul, claro, vermelho) e xadrez (transparência).
B) PEGOU_polida_glifos_30nov.png — cada glifo (P, e, g, o, u, !) isolado, antes (faixa) × depois (polida), grade nativa 18×, D2 e D1,
   com os pixels corrigidos marcados por categoria e a explicação do defeito."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo"); CC = ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov"
FX = CC / "matriz_faixa_30nov"; PO = CC / "matriz_polida_30nov"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F = ImageFont.truetype(FN, 18); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)
JP = {("2", 146): ROOT / "build/imagens/disco2/jp/image_cutin__CUT_ORN146.gim.png", ("2", 113): ROOT / "build/imagens/disco2/jp/image_cutin__CUT_ORN113.gim.png",
      ("1", 5): ROOT / "build/imagens/jp/image_cutin__CUT_ORN05.gim.png", ("1", 10): ROOT / "build/imagens/jp/image_cutin__CUT_ORN10.gim.png",
      ("1", 40): ROOT / "build/imagens/jp/image_cutin__CUT_ORN40.gim.png"}
NOME = {146: "D2 CUT_ORN146 — LOLICON (vermelho)", 113: "D2 CUT_ORN113 — fundo claro", 5: "D1 CUT_ORN05 — branco/cinza/azul", 10: "D1 CUT_ORN10", 40: "D1 CUT_ORN40"}
DY = {"1": -3, "2": 0}; DX = {"1": -1, "2": 0}                    # D1 = D2 transladado (−1, −3)
GLIFOS = [("P", 2, 27), ("e", 26, 48), ("g", 46, 72), ("o", 70, 93), ("u", 91, 114), ("!", 111, 127)]   # colunas no D2


def faixa_png(d, k):
    return (FX / "rodada_146_base_records/final/D2/CUT_ORN146.png") if k == 146 else FX / f"final/D{d}/CUT_ORN{k:02d}.png"


def xadrez(w, h, k=4):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def sobre(im, cor=None):
    bg = xadrez(*im.size) if cor is None else Image.new("RGBA", im.size, cor + (255,)); bg.alpha_composite(im); return bg.convert("RGB")


def amp(im, box, k, grade=False):
    c = im.crop(box).resize(((box[2] - box[0]) * k, (box[3] - box[1]) * k), Image.NEAREST)
    if grade:
        d = ImageDraw.Draw(c)
        for x in range(0, c.width + 1, k): d.line([(x, 0), (x, c.height)], fill=(70, 70, 70))
        for y in range(0, c.height + 1, k): d.line([(0, y), (c.width, y)], fill=(70, 70, 70))
    return c


def caixa(d, k):
    return lambda b: (b[0] + DX[d], b[1] + DY[d], b[2] + DX[d], b[3] + DY[d])


# ------------------------------------------------------------------------------------------------ A) comparação geral
W = 3400; can = Image.new("RGB", (W, 40000), "white"); dr = ImageDraw.Draw(can); y = 10
dr.text((10, y), "'Pegou!' — POLIMENTO FINAL (30/11): GET! JP | matriz atual 'faixa' | POLIDA", font=FB, fill="black"); y += 32
for t in ["Correções: (1) borda decidida SÓ pela geometria — a matriz atual decidia pela COR do aprovado (varia com o fundo): hastes retas com pixels alternando",
          "preenchimento/faixa, degraus de limiar (ex.: 2 px no topo do 'o') e 179 pixels de classe diferente entre D1 e D2. Agora: faixa (cobertura < 0,5) ≤ 0,38 da cor",
          "do preenchimento (GET! JP) e rampa contínua 0,38→1 na borda da máscara — nunca acima da cobertura geométrica (o preenchimento não cresce). (2) topo do P aplainado",
          "(saliência de +0,35 px no meio do topo e degrau correspondente no contorno branco), área preservada. Pixels cheios, contorno, sombra, fundo e arte = aprovado."]:
    dr.text((10, y), t, font=F, fill="black"); y += 24
y += 10
ROT = ["GET! JP", "matriz atual 'faixa'", "POLIDA"]
for d, k in [("2", 146), ("2", 113), ("1", 5), ("1", 10), ("1", 40)]:
    ims = [Image.open(p).convert("RGBA") for p in (JP[(d, k)], faixa_png(d, k), PO / f"final/D{d}/CUT_ORN{k:02d}.png")]
    cx = caixa(d, k)
    dr.text((10, y), NOME[k], font=FB, fill="black"); y += 30
    x = 10
    for r, im in zip(ROT, ims):
        dr.text((x, y), r + " — 1×", font=F, fill="black"); can.paste(sobre(im), (x, y + 24)); x += 128 + 200
    y += 128 + 34
    escalas = [(6, (0, 60, 128, 128), False), (12, (0, 74, 48, 128), True), (24, (2, 76, 30, 100), True), (48, (8, 77, 24, 86), True)]
    if k not in (146, 113, 5):
        escalas = escalas[:1]
    for kk, b, gr in escalas:
        bb = cx(b) if kk > 6 else b
        dr.text((10, y), f"{kk}×" + (" com grade" if gr else "") + f" — x {bb[0]}–{bb[2]}, y {bb[1]}–{bb[3]}" + ("  (topo do P)" if kk == 48 else ""), font=FB, fill="black"); y += 28
        x = 10; hmax = 0
        for r, im in zip(ROT, ims):
            c = amp(sobre(im), bb if r != "GET! JP" else b, kk, gr)
            if x + c.width > W: x = 10; y += hmax + 34; hmax = 0
            dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 24)); x += c.width + 20; hmax = max(hmax, c.height)
        y += hmax + 40
    if k in (113, 5):
        dr.text((10, y), "POLIDA sobre fundos sólidos e transparência (6×): escuro | azul | claro | vermelho | xadrez", font=FB, fill="black"); y += 28
        x = 10
        for cor in ((25, 25, 30), (40, 90, 200), (245, 245, 240), (220, 20, 20), None):
            c = amp(sobre(ims[2], cor), (0, 60, 128, 128), 3)
            can.paste(c, (x, y)); x += c.width + 14
        y += 68 * 3 + 30
outA = CC / "PEGOU_polida_comparacao_30nov.png"; assert not outA.exists(), outA
can.crop((0, 0, W, y + 10)).save(outA); outA.chmod(0o444); print(outA, y)

# ------------------------------------------------------------------------------------------------ B) glifos
CAT = [("borda geométrica: pixel da máscara (cobertura ≥ 0,5) que a matriz atual pintava como faixa → haste/curva irregular", (255, 0, 255)),
       ("resíduo do fundo mantido na borda da máscara pela matriz atual (cor fora da reta preenchimento↔branco)", (255, 160, 0)),
       ("faixa (cobertura < 0,5): tom uniformizado pela regra geométrica", (0, 200, 255)),
       ("topo do P / contorno acima: saliência de +0,35 px aplainada (área igual)", (0, 230, 0))]
can = Image.new("RGB", (W, 40000), "white"); dr = ImageDraw.Draw(can); y = 10
dr.text((10, y), "'Pegou!' — glifos isolados, antes (matriz atual 'faixa') × depois (POLIDA), grade nativa 18×; pixels corrigidos marcados", font=FB, fill="black"); y += 32
for t, c in CAT:
    dr.rectangle([10, y + 4, 26, y + 20], outline=c, width=3); dr.text((34, y), t, font=F, fill="black"); y += 24
y += 10
resumo = {}
for d, k in [("2", 113), ("1", 5)]:
    ap, _ = Q.aprovado(d, k); a = np.array(Image.open(ap).convert("RGBA")).astype(int)
    fx = np.array(Image.open(faixa_png(d, k)).convert("RGBA")).astype(int); po = np.array(Image.open(PO / f"final/D{d}/CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
    z = np.load(PO / f"camadas_d{d}/camadas_polidas_{k}.npz"); cl, cf, pl = z["letra"], z["forma"], z["plano"]
    rf = np.load(FX / f"final/D{d}/regioes_{k}.npz")
    Fg, Bg, Wg, Rg, fill = Q.regioes(a, cl, cf, pl)
    t0, r0 = Q.fracao(Q.pm(fx), fill)
    mud = (fx != po).any(-1)
    cat = np.zeros(cl.shape, int)
    cat[mud & Fg & rf["B"]] = 1
    cat[mud & Fg & ~rf["B"] & (r0 > 8)] = 2
    cat[mud & ~Fg & (cl > 0.005)] = 3
    cat[pl] = 4
    resumo[f"D{d}"] = {}
    dr.text((10, y), f"{'D2 (laranja) CUT_ORN113' if d == '2' else 'D1 (verde) CUT_ORN05'}", font=FB, fill="black"); y += 30
    for g, x0, x1 in GLIFOS:
        b = (x0 + DX[d], 76 + DY[d], x1 + DX[d], 127 + DY[d])
        n = {i: int(((cat == i) & mud)[b[1]:b[3], b[0]:b[2]].sum()) if i != 4 else int((cat == 4)[b[1]:b[3], b[0]:b[2]].sum()) for i in (1, 2, 3, 4)}
        outros = int((mud & (cat == 0))[b[1]:b[3], b[0]:b[2]].sum())
        resumo[f"D{d}"][g] = {**{f"cat{i}": n[i] for i in n}, "outros_alterados": outros}
        k_ = 18; ims = []
        for arr, marca in ((fx, False), (po, True)):
            c = amp(sobre(Image.fromarray(arr.astype(np.uint8), "RGBA")), b, k_, True); dd = ImageDraw.Draw(c)
            if marca:
                for yy in range(b[1], b[3]):
                    for xx in range(b[0], b[2]):
                        ci = cat[yy, xx]
                        if ci and (mud[yy, xx] or ci == 4):
                            X, Y = (xx - b[0]) * k_, (yy - b[1]) * k_; dd.rectangle([X + 1, Y + 1, X + k_ - 2, Y + k_ - 2], outline=CAT[ci - 1][1], width=3)
            ims.append(c)
        texto = (f"'{g}': " + (f"{n[1]} px de borda irregular (máscara pintada como faixa); " if n[1] else "") +
                 (f"{n[2]} px com resíduo do fundo na borda; " if n[2] else "") + (f"{n[3]} px da faixa uniformizados; " if n[3] else "") +
                 (f"{n[4]} px do topo aplainados; " if n[4] else "") + ("sem defeito geométrico: só a regra da borda." if not (n[1] or n[2] or n[4]) else ""))
        dr.text((10, y), texto, font=F, fill="black"); y += 26
        x = 10
        for r, c in zip(("antes (matriz atual)", "depois (POLIDA) — corrigidos marcados"), ims):
            dr.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 22)); x += c.width + 30
        y += ims[0].height + 40
outB = CC / "PEGOU_polida_glifos_30nov.png"; assert not outB.exists(), outB
can.crop((0, 0, W, y + 10)).save(outB); outB.chmod(0o444); print(outB, y)
j = PO / "final/resumo_glifos.json"; assert not j.exists(); j.write_text(json.dumps(resumo, ensure_ascii=False, indent=1)); print(json.dumps(resumo, ensure_ascii=False))
