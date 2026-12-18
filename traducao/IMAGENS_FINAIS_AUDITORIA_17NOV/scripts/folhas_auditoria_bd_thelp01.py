#!/usr/bin/env python3
"""Folhas da AUDITORIA de image_block/title/bd_thelp01.gim (Block Kuzushi, instruções) — 20/11, só diagnóstico.
Lê candidatas/_testes_BLOCO/{D1_JP,D1_EN,D2_JP,D2_EN,D1_PT,D2_PT}.png e auditoria_bd_thelp01.json (auditoria_bd_thelp01.py).
Saídas (folhas/):
  BLOCO_D1_JP_EN_PT.png, BLOCO_D2_JP_EN_PT.png — por disco: textura inteira 1:1 (3 colunas) + comandos 8×;
  BLOCO_D1_itens_8x.png, BLOCO_D2_itens_8x.png — as 8 descrições, 8×, JP · EN · PT linha a linha;
  BLOCO_letras_EN_x_PT_12x.png — letras/palavras equivalentes (START, Ball×bola, Blocks×blocos, Button×Botão) 12×;
  BLOCO_D1PT_x_D2PT.png — D1 PT-BR × D2 PT-BR (1:1);
  BLOCO_diagnostico_bases.png — folha SEPARADA com marcações (linhas de base medidas) dos comandos EN × PT, 6×;
  e a tabela traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/AUDITORIA_BLOCO_KUZUSHI.tsv
  build/venv/bin/python folhas_auditoria_bd_thelp01.py
"""
import csv, json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent; T = OUT / "candidatas/_testes_BLOCO"; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
FJ = ImageFont.truetype("/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf", 15)


def img(n):
    im = Image.open(T / f"{n}.png").convert("RGBA"); bg = Image.new("RGBA", im.size, (0, 0, 0, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=14):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def z(im, caixa, s):
    x0, y0, x1, y1 = caixa; return im.crop(caixa).resize(((x1 - x0) * s, (y1 - y0) * s), Image.NEAREST)


def palavras(im, faixa):
    """caixas das palavras (vãos ≥ 4 px) dentro da faixa (x0,y0,x1,y1)"""
    x0, y0, x1, y1 = faixa; a = np.array(im.crop(faixa)).mean(-1) > 90; col = a.any(0); xs = np.where(col)[0]; out = []; s = xs[0]; ant = xs[0]
    for x in xs[1:]:
        if x - ant > 4:
            out.append((x0 + s, y0, x0 + ant + 1, y1)); s = x
        ant = x
    out.append((x0 + s, y0, x0 + ant + 1, y1)); return out


def main():
    m = json.load(open(T / "auditoria_bd_thelp01.json")); C = m["campos"]
    for d in ("1", "2"):
        V = [("JP ORIGINAL", f"D{d}_JP"), ("EN ORIGINAL" + (" (= JP: o EN do D1 não traduziu esta tela)" if d == "1" else ""), f"D{d}_EN"), ("PT-BR ATUAL (na ISO)", f"D{d}_PT")]
        nat = lado([pilha([rot(f"DISCO {d} — {n}", 512, FT, 26), img(k)], 0) for n, k in V])
        cmd = pilha([pilha([rot(f"DISCO {d} — {n} — comandos 8× (x 150–479, y 12–61)", 2640), z(img(k), (150, 12, 480, 62), 8)], 0) for n, k in V], 8)
        folha = pilha([rot(f"BLOCK KUZUSHI — image_block/title/bd_thelp01.gim — DISCO {d}: JP × EN × PT-BR (1:1 e comandos 8×, vizinho mais próximo, sem marcações)", 2640, FB, 30), nat, cmd], 10)
        folha.save(F / f"BLOCO_D{d}_JP_EN_PT.png")
        faixas_jp = [(r["caixa"][1], r["caixa"][3]) for r in C[f"D{d}_JP"][6:]]
        tiras = []
        for i in range(8):
            for n, k in V:
                y0, y1 = C[k][6 + i]["caixa"][1], C[k][6 + i]["caixa"][3]
                yc = (faixas_jp[i][0] + faixas_jp[i][1]) // 2; caixa = (150, yc - 9, 480, yc + 9)
                tiras.append(pilha([rot(f"item {i + 1} — DISCO {d} — {n.split(' (')[0]}", 2640, FT, 22), z(img(k), caixa, 8)], 0))
        pilha([rot(f"BLOCK KUZUSHI — DISCO {d} — as 8 descrições dos itens, 8× (x 150–479), JP · EN · PT-BR", 2640, FB, 30)] + tiras, 4).save(F / f"BLOCO_D{d}_itens_8x.png")
    # letras equivalentes (EN do D2 × PT)
    en, pt = img("D2_EN"), img("D1_PT")
    pe = palavras(en, (150, 46, 246, 62)); pp = palavras(pt, (150, 46, 246, 62))          # START Button / Botão START
    e2 = palavras(en, (150, 98, 480, 113)); p2 = palavras(pt, (150, 98, 480, 113))         # Ball Penetrates Blocks! / A bola atravessa os blocos!
    pares = [("START (EN)", en, pe[0]), ("START (PT)", pt, pp[1]), ("Button (EN)", en, pe[1]), ("Botão (PT)", pt, pp[0]),
             ("Ball (EN)", en, e2[0]), ("bola (PT)", pt, p2[1]), ("Blocks! (EN)", en, e2[2]), ("blocos! (PT)", pt, p2[4])]
    cel = [pilha([rot(n, max(140, (b[2] - b[0]) * 12)), z(im, b, 12)], 0) for n, im, b in pares]
    pilha([rot("Letras equivalentes, 12× (vizinho mais próximo): EN do D2 × PT-BR atual — mesma escala", 1600, FB, 30), lado(cel[:4], 30), lado(cel[4:], 30)], 12).save(F / "BLOCO_letras_EN_x_PT_12x.png")
    lado([pilha([rot("DISCO 1 — PT-BR (ISO entregue)", 512), img("D1_PT")], 0), pilha([rot("DISCO 2 — PT-BR (ISO de teste V4_INTEG)", 512), img("D2_PT")], 0)]).save(F / "BLOCO_D1PT_x_D2PT.png")
    # diagnóstico separado: bases medidas
    diag = []
    for n, k in (("EN do D2", "D2_EN"), ("PT-BR atual", "D1_PT")):
        im = z(img(k), (150, 12, 480, 62), 6); d_ = ImageDraw.Draw(im)
        for r in C[k][:6]:
            x0, x1 = r["caixa"][0], r["caixa"][2]; yb = r["base"] + 1
            d_.line([((x0 - 150) * 6, (yb - 12) * 6), ((x1 - 150) * 6, (yb - 12) * 6)], fill=(255, 0, 0), width=2)
            d_.text(((x0 - 150) * 6, (yb - 12) * 6 + 2), f"base {r['base']}", fill=(255, 80, 80), font=FT)
        diag.append(pilha([rot(f"DIAGNÓSTICO — {n}: vermelho = linha de base medida (borda inferior da linha {''}de base)", 1980), im], 0))
    pilha(diag, 10).save(F / "BLOCO_diagnostico_bases.png")
    # tabela
    with open(OUT / "AUDITORIA_BLOCO_KUZUSHI.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["disco", "arquivo", "campo", "JP", "EN (D2)", "PT-BR atual", "fonte igual à do EN?", "maiúscula EN×PT (px)", "altura-x EN×PT (px)",
                    "haste EN×PT (px)", "vão letras EN×PT (px)", "vão palavras EN×PT (px)", "base EN×PT (y)", "largura EN×PT (px)", "branco núcleo EN×PT",
                    "meio-tom EN×PT", "problemas", "correção recomendada (não aplicada)"])
        for d in ("1", "2"):
            for i, (j, e, p) in enumerate(zip(C[f"D{d}_JP"], C["D2_EN"], C[f"D{d}_PT"])):
                prob = ["fonte diferente (Noto Sans CJK Regular × fonte quadrada do EN)"]
                if p["altura_maiuscula"] and e["altura_maiuscula"] and p["altura_maiuscula"] > e["altura_maiuscula"]:
                    prob.append(f"maiúsculas {p['altura_maiuscula'] - e['altura_maiuscula']} px mais altas")
                if p["haste"] and e["haste"] and p["haste"] < e["haste"]:
                    prob.append("hastes mais finas")
                if p["meio_tom"] > e["meio_tom"] + 0.08:
                    prob.append("antisserrilhado mais suave (mais meio-tom)")
                if i < 6 and i % 2 == 0 and C[f"D{d}_PT"][i]["base"] != C[f"D{d}_PT"][i + 1]["base"]:
                    prob.append(f"base desalinhada da coluna da direita ({C[f'D{d}_PT'][i]['base']} × {C[f'D{d}_PT'][i + 1]['base']})")
                w.writerow([d, "image_block/title/bd_thelp01.gim", ("comando " if i < 6 else "item ") + str(i // 2 + 1 if i < 6 else i - 5), j["texto"], e["texto"], p["texto"],
                            "DIFERENTE", f"{e['altura_maiuscula']}×{p['altura_maiuscula']}", f"{e['altura_x']}×{p['altura_x']}", f"{e['haste']}×{p['haste']}",
                            f"{e['vao_letras']}×{p['vao_letras']}", f"{e['vao_palavras']}×{p['vao_palavras']}", f"{e['base']}×{p['base']}", f"{e['largura']}×{p['largura']}",
                            f"{e['cor_nucleo'][0] if e['cor_nucleo'] else '—'}×{p['cor_nucleo'][0] if p['cor_nucleo'] else '—'}", f"{e['meio_tom']}×{p['meio_tom']}",
                            "; ".join(prob), "refazer o texto com os glifos do EN do D2 (transplante pixel a pixel) + os 10 caracteres ausentes desenhados no mesmo estilo; bases e colunas do EN"])
    print("ok")


if __name__ == "__main__":
    main()
