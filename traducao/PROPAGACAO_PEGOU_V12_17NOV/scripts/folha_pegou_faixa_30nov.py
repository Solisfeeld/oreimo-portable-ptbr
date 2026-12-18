#!/usr/bin/env python3
"""Folha (30/11) da MATRIZ CORRIGIDA "faixa" do 'Pegou!': GET! JP | Pegou! anterior à expansão (aprovado) | candidata "area" (REJEITADA:
expandia o preenchimento) | NOVA matriz. 1×, 6×, 12×, 24× sem interpolação; mapa das 3 regiões (preenchimento congelado / faixa /
contorno branco) e mapa dos pixels alterados (aprovado → nova)."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); PP = ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV"; CC = PP / "correcao_cor_29nov"
M = CC / "matriz_faixa_30nov"; M146 = M / "rodada_146_base_records"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
F = ImageFont.truetype(FN, 18); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 22)
AM = [("2", 146, "D2 CUT_ORN146 — LOLICON (fundo vermelho)", ROOT / "build/imagens/disco2/jp/image_cutin__CUT_ORN146.gim.png", M146),
      ("2", 113, "D2 CUT_ORN113 — fundo claro", ROOT / "build/imagens/disco2/jp/image_cutin__CUT_ORN113.gim.png", M),
      ("1", 5, "D1 CUT_ORN05 — verde, fundo branco/cinza/azul", ROOT / "build/imagens/jp/image_cutin__CUT_ORN05.gim.png", M),
      ("1", 10, "D1 CUT_ORN10", ROOT / "build/imagens/jp/image_cutin__CUT_ORN10.gim.png", M),
      ("1", 40, "D1 CUT_ORN40", ROOT / "build/imagens/jp/image_cutin__CUT_ORN40.gim.png", M)]
ROT = ["GET! JP original", "Pegou! anterior à expansão (aprovado)", "candidata 'area' — REJEITADA (laranja na faixa)", "NOVA matriz 'faixa'"]


def xadrez(w, h, k=8):
    y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // k) + (y // k)) % 2 == 0, 150, 110).astype(np.uint8)
    return Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")


def sobre(im):
    bg = xadrez(*im.size, 4); bg.alpha_composite(im); return bg.convert("RGB")


def amp(im, box, k, grade=False):
    c = im.crop(box).resize(((box[2] - box[0]) * k, (box[3] - box[1]) * k), Image.NEAREST)
    if grade:
        d = ImageDraw.Draw(c)
        for x in range(0, c.width, k): d.line([(x, 0), (x, c.height)], fill=(90, 90, 90))
        for y in range(0, c.height, k): d.line([(0, y), (c.width, y)], fill=(90, 90, 90))
    return c


W = 3400; can = Image.new("RGB", (W, 30000), "white"); d = ImageDraw.Draw(can); y = 10
d.text((10, y), "'Pegou!' — MATRIZ CORRIGIDA 'faixa' (30/11): GET! JP | anterior à expansão (aprovado) | 'area' REJEITADA | NOVA", font=FB, fill="black"); y += 32
for t in ["Regra: a máscara do PREENCHIMENTO fica congelada (nenhum pixel muda); na FAIXA entre o preenchimento e o contorno branco o resíduo do fundo é trocado",
          "pela transição do GET! JP (no máximo 0,38 da cor do preenchimento, resto branco — medido em todos os CUT_ORN JP dos 2 discos); contorno branco, sombra,",
          "fundo e arte = aprovado, intocados; sem requantização (cores fora da faixa exatas). A 'area' dava à faixa a cobertura inteira da letra (até 0,87) → virava preenchimento."]:
    d.text((10, y), t, font=F, fill="black"); y += 24
y += 10
med = {}
for disco, k, nome, jp_p, base_dir in AM:
    ap = PP / ("final/candidatas/D%s/CUT_ORN%02d.png" % (disco, k)) if k != 146 else ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/cutins/D2/CUT_ORN146.png"
    ar = CC / ("candidata_area_30nov/D%s/CUT_ORN%02d.png" % (disco, k)); nv = base_dir / ("final/D%s/CUT_ORN%02d.png" % (disco, k))
    ims = [Image.open(p).convert("RGBA") for p in (jp_p, ap, ar, nv)]
    rg = np.load(base_dir / f"final/D{disco}/regioes_{k}.npz"); Fm, Bm, Wm = rg["F"], rg["B"], rg["W"]
    med[k] = json.loads((base_dir / f"final/medidas_final_d{disco}.json").read_text())[str(k)]
    d.text((10, y), nome, font=FB, fill="black"); y += 30
    # 1×
    x = 10
    for r, im in zip(ROT, ims):
        d.text((x, y), r + " — 1×", font=F, fill="black"); can.paste(sobre(im), (x, y + 24)); x += 128 + 260
    y += 128 + 36
    grandes = [(6, (0, 60, 128, 128), False), (12, (0, 74, 44, 128), True), (24, (18, 84, 46, 112), True)] if k in (146, 113, 5) else [(6, (0, 60, 128, 128), False)]
    for kk, box, gr in grandes:
        d.text((10, y), f"{kk}×" + (" com grade" if gr else "") + f" — recorte x {box[0]}–{box[2]}, y {box[1]}–{box[3]}", font=FB, fill="black"); y += 28
        x = 10; hmax = 0
        for r, im in zip(ROT, ims):
            c = amp(sobre(im), box, kk, gr)
            if x + c.width > W:
                x = 10; y += hmax + 34; hmax = 0
            d.text((x, y), r, font=F, fill="black"); can.paste(c, (x, y + 24)); x += c.width + 20; hmax = max(hmax, c.height)
        y += hmax + 40
    # mapas
    reg = np.full(Fm.shape + (3,), 60, np.uint8); reg[Wm] = (235, 235, 235); reg[Bm] = (0, 200, 255); reg[Fm] = (255, 150, 0)
    a0 = np.array(ims[1]).astype(int); a1 = np.array(ims[3]).astype(int); mud = (a0 != a1).any(-1)
    mp = np.full(Fm.shape + (3,), 60, np.uint8); mp[Bm] = (0, 90, 120); mp[mud & Bm] = (230, 0, 200); mp[mud & ~Bm] = (255, 0, 0)
    d.text((10, y), "Regiões (6×): laranja = PREENCHIMENTO congelado | azul = FAIXA intermediária | branco = CONTORNO | cinza = resto.   "
                    f"Alterados (6×): magenta = pixel da faixa alterado; vermelho = alterado FORA da faixa → {int((mud & ~Bm).sum())}", font=F, fill="black"); y += 26
    for i_, arr in enumerate((reg, mp)):
        can.paste(Image.fromarray(arr[60:128]).resize((128 * 6, 68 * 6), Image.NEAREST), (10 + i_ * (128 * 6 + 30), y))
    y += 68 * 6 + 16
    m = med[k]
    d.text((10, y), (f"Preenchimento {m['px_preenchimento']} px (alterados {m['px_preenchimento_mudados']}); faixa {m['px_faixa']} px (alterados {m['px_mudados']}); "
                     f"contorno {m['px_contorno']} px; fora da faixa alterados 0. Fração do preenchimento na faixa: antes mediana {m['fracao_preench_faixa_antes_p50_max'][0]} "
                     f"(máx {m['fracao_preench_faixa_antes_p50_max'][1]}) → nova {m['fracao_preench_faixa_depois_p50_max'][0]} (máx {m['fracao_preench_faixa_depois_p50_max'][1]}; "
                     f"GET! JP 0,38). Pixels da faixa que viraram preenchimento: {m['px_faixa_que_viraram_preenchimento']}. Resíduo do fundo na faixa: "
                     f"{m['residuo_fundo_faixa_coberta_antes_medio_max'][0]} → {m['residuo_fundo_faixa_coberta_depois_medio_max'][0]} (médio)."), font=F, fill="black")
    y += 50
out = CC / "PEGOU_matriz_faixa_30nov.png"; assert not out.exists(), out
can.crop((0, 0, W, y + 10)).save(out); out.chmod(0o444); print(out, y)
