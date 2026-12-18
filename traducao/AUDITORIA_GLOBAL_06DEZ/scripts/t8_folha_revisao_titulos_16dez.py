#!/usr/bin/env python3
"""T-8 — revisão do diagnóstico dos títulos longos (16/12/2026): números REAIS dos casos do D1 a partir das capturas já feitas (sem
captura nova) + folha visual. Só leitura.

Medida real do título (5 casos): máscara entrega × sem texto da sessão 4 do teste em memória (linhas y < 76). No. 06 (sem captura
"sem texto"): fim do amarelo na captura da sessão 1 + 2 px de contorno (nos 5 casos medidos a diferença amarelo→máscara foi 1–3 px).
Sobreposição real com a arte = px da máscara real sobre texels com alfa > 0 do ORN da entrada colocado em (296, 40).
Uso: t8_folha_revisao_titulos_16dez.py LEVANTAMENTO_DIR S1 S4
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[2]
sys.path.insert(0, str(AQUI))
import t8_dicas_titulos_longos_layout_15dez as T8  # noqa: E402

ULT_X, ICX, ICY = 292, 296, 40
CASOS = [("06", "2534", "orig_no06_p3", None), ("08", "2542", "orig_no08", "08"), ("18", "2578", "orig_no18", "18"),
         ("22", "2593", "orig_no22", "22"), ("46", "2670", "orig_no46", "46"), ("64", "2728", "orig_no64", "64")]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)


def rgb(p):
    return np.asarray(Image.open(p).convert("RGB"), int)


def guias(im):
    d = ImageDraw.Draw(im)
    for x in range(ICX, ICX + 128, 6):
        d.line([(x, ICY), (x + 3, ICY)], fill=(255, 0, 255)); d.line([(x, ICY + 127), (x + 3, ICY + 127)], fill=(255, 0, 255))
    for y in range(ICY, ICY + 128, 6):
        d.line([(ICX, y), (ICX, y + 3)], fill=(255, 0, 255)); d.line([(ICX + 127, y), (ICX + 127, y + 3)], fill=(255, 0, 255))
    d.line([(ULT_X, 30), (ULT_X, 75)], fill=(0, 200, 255))
    return im


def rot(im, txt, w=None):
    w = w or im.width
    c = Image.new("RGB", (w, im.height + 36), (30, 30, 30)); d = ImageDraw.Draw(c)
    for k, l in enumerate(txt.split("\n")[:2]):
        d.text((6, 2 + 16 * k), l, fill=(255, 255, 255), font=F)
    c.paste(im, (0, 36)); return c


def main():
    lev, s1, s4 = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    L = {(l["disco"], l["token"]): l for l in json.load(open(lev / "levantamento.json"))}
    reais, linhas = [], []
    for no, tok, cap, c4 in CASOS:
        l = L[(1, int(tok))]
        ic = np.asarray(Image.open(ROOT / f"build/imagens/jp/image_ornament__ORN{int(no):02d}.gim.png").convert("RGBA"))[..., 3] > 0
        A = np.zeros((272, 480), bool); A[ICY:ICY + 128, ICX:ICX + 128] = ic
        img = Image.open(Path(s1) / "capturas" / f"{cap}_a.png").convert("RGB")
        if c4:
            m = (np.abs(rgb(Path(s4) / "capturas" / f"orig2_no{c4}_a.png") - rgb(Path(s4) / "capturas" / f"vazio_no{c4}_a.png")).max(2) > 12)
            m[76:] = False
            fim = int(np.where(m.any(0))[0].max()); sob = int((m & A).sum()); area = int(m[:, ICX:].sum()); fonte = "medido (máscara real)"
        else:
            a = rgb(Path(s1) / "capturas" / f"{cap}_a.png")[38:62]
            am = (a[..., 0] > 200) & (a[..., 1] > 200) & (a[..., 2] < 90)
            fim = int(np.where(am.any(0))[0].max()) + 2; sob = None; area = None; fonte = "medido (amarelo + 2 px de contorno)"
        r = dict(no=no, token=tok, n_paginas=l["n_paginas"], jp=l["jp"], en=l["en"], pt=l["pt"], largura_disponivel=ULT_X - 55 + 1,
                 fim_x_real=fim, largura_ocupada=fim - 55 + 1, excedente_px=max(0, fim - ULT_X), sobreposicao_arte_real=sob,
                 tinta_alem_x296=area, fim_x_modelo=l.get("fim_x"), sobreposicao_arte_modelo=l.get("sobreposicao_arte_icone"),
                 fonte=fonte, invade=fim > ULT_X)
        reais.append(r)
        fx = img.crop((0, 30, 440, 76)); fx = fx.resize((fx.width * 2, fx.height * 2), Image.NEAREST)
        g = guias(img.copy())
        t1 = f"D1 No. {no} ({tok}) — {l['n_paginas']} página(s) — ENTREGA, captura real sw1x"
        t2 = (f"fim x {fim} | disponível 238 px (x 55–292) | ocupada {fim - 54} px | excedente {max(0, fim - ULT_X)} px | "
              f"sobre a arte do ícone: {sob if sob is not None else 'n/d'} px")
        linhas.append((rot(g, t1 + "\n" + ("INVADE" if fim > ULT_X else "NÃO invade")), rot(fx, t2)))
    # folha
    W = 480 + 8 + 880; H = sum(a.height for a, _ in linhas) + 8 * len(linhas) + 34
    G = Image.new("RGB", (W, H), (18, 18, 18)); ImageDraw.Draw(G).text((8, 8),
        "T-8 — títulos das Dicas do D1 que passam da borda do ícone (capturas reais da entrega; magenta = ícone 128×128 em (296,40); "
        "ciano = x 292)", fill=(255, 255, 255), font=FB)
    y = 34
    for a, b in linhas:
        G.paste(a, (0, y)); G.paste(b, (488, y)); y += a.height + 8
    G.save(lev / "FOLHA_T8_titulos_reais_D1_entrega.png")
    # folha do erro de identificação: página "2536" da folha aprovada × página real (No. 06, pág. 3/3)
    env = {r[0]: r for r in csv.reader(open(ROOT / "traducao/disco1/sistema/envpsp.tsv", encoding="utf-8", newline=""), delimiter="\t")}
    rev = {r["token"]: r for r in csv.DictReader(open(T8.CT.REV, encoding="utf-8"), delimiter="\t") if r["disco"] == "1"}
    cap_jp, cap_pt = Image.open(T8.S.CAP_JP).convert("RGB"), Image.open(T8.S.CAP_PT).convert("RGB")
    P = dict(escala=0.68, x0=55, y0=92.0, passo=24.0, escala_tit=0.81, y_tit=56.0, cap_pt=cap_pt)
    im, _ = T8.pagina(T8.S.tile(cap_jp, 0, 0), (1, "2536"), T8.quebrar(env["2536"][3], P, "2536"), rev["2538"]["pt_revisado"].split("_"),
                      P, "folha 15/12: '2536' como título")
    real = Image.open(Path(s1) / "capturas" / "orig_no06_p3_a.png").convert("RGB")
    E = Image.new("RGB", (480 * 2 + 8, 272 + 36 + 34), (18, 18, 18))
    ImageDraw.Draw(E).text((8, 8), "Erro de identificação corrigido: '2536' não é título (é a descrição da pág. 1 do No. 06)",
                           fill=(255, 255, 255), font=FB)
    E.paste(rot(im.crop((0, 0, 480, 272)), "folha aprovada (15/12), página '2536' + descrição 2538\ntítulo errado (regra automática de 06/12)"), (0, 34))
    E.paste(rot(real, "JOGO (entrega): No. 06, página 3/3 = descrição 2538\ntítulo real = palavra-chave 2534"), (488, 34))
    E.save(lev / "FOLHA_T8_erro_2536_folha_x_jogo.png")
    json.dump(reais, open(lev / "casos_D1_medidos.json", "w"), ensure_ascii=False, indent=1)
    for r in reais:
        print(r["no"], r["token"], r["pt"], "fim", r["fim_x_real"], "(modelo", r["fim_x_modelo"], ") exc", r["excedente_px"],
              "arte real", r["sobreposicao_arte_real"], "(modelo", r["sobreposicao_arte_modelo"], ")")


if __name__ == "__main__":
    main()
