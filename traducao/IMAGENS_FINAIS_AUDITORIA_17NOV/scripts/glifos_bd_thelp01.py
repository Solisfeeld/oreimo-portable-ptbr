#!/usr/bin/env python3
"""AUDITORIA POR GLIFO (20/11, só diagnóstico) — bd_thelp01 (Block Kuzushi): EN do D2 × PT-BR atual (igual nos dois discos).
Cada campo de texto é dividido em glifos pelas colunas com tinta (lum·alfa > 90) e pareado com os caracteres do texto (sem espaços);
o campo só entra se o nº de glifos = nº de caracteres (senão é listado como não pareado). Para cada glifo:
  largura = colunas com tinta forte (> 128) no glifo (não depende do limiar usado só para separar letras encostadas), corpo = maior bloco vertical de linhas com tinta (os sinais SEPARADOS por linha vazia — til, acento —
  ficam de fora e são medidos à parte), topo/base do corpo, altura do corpo (linhas com tinta > 128), haste = mediana das corridas
  horizontais de tinta > 128 no corpo; "ç": a cedilha (abaixo da linha de base) é medida à parte.
Saídas: candidatas/_testes_BLOCO/glifos_bd_thelp01.json; folhas/BLOCO_glifos_EN_x_PT_12x.png (mesmos caracteres lado a lado,
12×, vizinho mais próximo, sem marcações); AUDITORIA_BLOCO_KUZUSHI_GLIFOS.tsv
  build/venv/bin/python glifos_bd_thelp01.py
"""
import csv, json, sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import auditoria_bd_thelp01 as A  # noqa: E402

OUT = A.OUT; T = A.SAI; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)


def lum_de(n):
    a = np.array(Image.open(T / f"{n}.png").convert("RGBA")).astype(float); return a[..., :3].mean(-1) * a[..., 3] / 255


def glifos(lum, caixa, texto):
    """tenta limiares crescentes de tinta para separar letras que encostam pelo antisserrilhado"""
    for lim in (90, 110, 128, 150, 170, 190):
        r = _glifos(lum, caixa, texto, lim)
        if r[0] is not None:
            return r
    return r


def _glifos(lum, caixa, texto, lim):
    x0, y0, x1, y1 = caixa; x1 += 1; y1 += 1
    y0 -= 4; y1 += 3                                           # margem para sinais acima/abaixo
    sub = lum[y0:y1, x0:x1]; ink = sub > lim; col = ink.any(0); segs = []; i = 0
    while i < len(col):
        if col[i]:
            s = i
            while i < len(col) and col[i]:
                i += 1
            segs.append((s, i - 1))
        else:
            i += 1
    chars = [c for c in texto if c != " "]
    if len(segs) != len(chars):
        return None, len(segs), len(chars)
    out = []
    for c, (a, b) in zip(chars, segs):
        g = ink[:, a:b + 1]; linhas = np.where(g.any(1))[0]
        blocos = np.split(linhas, np.where(np.diff(linhas) > 1)[0] + 1)
        corpo = max(blocos, key=len); sinais = [bl for bl in blocos if bl is not corpo]
        forte = sub[corpo[0]:corpo[-1] + 1, a:b + 1] > 128; fr = np.where(forte.any(1))[0]
        top, bot = y0 + corpo[0], y0 + corpo[-1]
        ced = None
        if c == "ç":                                           # a cedilha encosta: corpo até a base das vizinhas
            ced = bot
        corr = []
        for row in forte:
            n = 0
            for v in list(row) + [False]:
                if v:
                    n += 1
                elif n:
                    corr.append(n); n = 0
        # largura medida com o limiar padrão (90) dentro da faixa do glifo ± 1 coluna (o antisserrilhado conta como largura)
        nucleo_cols = int((sub[corpo[0]:corpo[-1] + 1, a:b + 1] > 128).any(0).sum())
        out.append(dict(c=c, x=[x0 + a, x0 + b], largura=nucleo_cols, largura_bruta=int(b - a + 1), limiar_separacao=lim, topo=int(top), base=int(bot),
                        altura=int(fr.max() - fr.min() + 1) if len(fr) else 0, haste=float(np.median(corr)) if corr else None,
                        sinais=[[int(y0 + bl[0]), int(y0 + bl[-1])] for bl in sinais], cedilha_ate=ced))
    return out, len(segs), len(chars)


def main():
    m = json.load(open(T / "auditoria_bd_thelp01.json")); C = m["campos"]; res = {}; nao = {}
    for nome in ("D2_EN", "D1_PT"):
        lum = lum_de(nome); res[nome] = []; nao[nome] = []
        for r in C[nome]:
            g, ns, nc = glifos(lum, r["caixa"], r["texto"])
            if g is None:
                nao[nome].append(f"{r['texto']} ({ns} glifos × {nc} caracteres)")
            else:
                res[nome] += [dict(campo=r["texto"], **x) for x in g]
    por = {n: defaultdict(list) for n in res}
    for n, L in res.items():
        for g in L:
            por[n][g["c"]].append(g)
    # "B", "P" e "S" da PT só aparecem em campos que não parearam ("Botão", "Pausar", "START"): a 1ª letra de cada palavra
    # é isolada (a letra seguinte fica ≥ 1 coluna à direita) e medida do mesmo jeito
    lumPT = lum_de("D1_PT")
    def primeira_letra(campo, palavra, c):
        r = next(x for x in C["D1_PT"] if x["texto"] == campo); x0, y0, x1, y1 = r["caixa"]
        ink = (lumPT[y0 - 4:y1 + 4, x0:x1 + 1] > 90).any(0); xs = np.where(ink)[0]
        # início das palavras: vãos ≥ 4
        inicios = [xs[0]] + [xs[k] for k in range(1, len(xs)) if xs[k] - xs[k - 1] > 4]
        a = inicios[palavra]; fim = [xs[k - 1] for k in range(1, len(xs)) if xs[k] - xs[k - 1] > 4 and xs[k - 1] >= a]
        b = fim[0] if fim else xs[-1]
        texto_palavra = campo.split(" ")[palavra]
        g, _, _ = glifos(lumPT, (x0 + a, y0, x0 + b, y1), texto_palavra)            # palavra inteira, separação adaptativa
        if g is None:                    # ex.: "START" (o T sobrepõe o A): isola só a 1ª letra, subindo o limiar
            for lim in (90, 110, 128, 150, 170, 190):
                sub = lumPT[y0:y1 + 1, x0 + a:x0 + b + 1] > lim; colw = sub.any(0); e = 0
                while e + 1 < len(colw) and colw[e + 1]:
                    e += 1
                if e + 1 <= 9:
                    g, _, _ = _glifos(lumPT, (x0 + a, y0, x0 + a + e, y1), c, lim); break
        if g:
            g[0]["campo"] = campo; por["D1_PT"][c].append(g[0])
    primeira_letra("Botão ○", 0, "B"); primeira_letra("Pausar o jogo", 0, "P"); primeira_letra("Botão START", 1, "S")
    comuns = sorted(set(por["D2_EN"]) & set(por["D1_PT"]), key=lambda c: (not c.isupper(), c))
    resumo = {}
    for c in comuns:
        e, p = por["D2_EN"][c], por["D1_PT"][c]
        med = lambda L, k: float(np.median([g[k] for g in L if g[k] is not None])) if any(g[k] is not None for g in L) else None
        resumo[c] = dict(n_en=len(e), n_pt=len(p), largura=[med(e, "largura"), med(p, "largura")], altura=[med(e, "altura"), med(p, "altura")],
                         haste=[med(e, "haste"), med(p, "haste")])
    so_pt = sorted(set(por["D1_PT"]) - set(por["D2_EN"]))
    json.dump(dict(glifos=res, nao_pareados=nao, resumo=resumo, so_pt=so_pt), open(T / "glifos_bd_thelp01.json", "w"), indent=1, ensure_ascii=False, default=int)
    with open(OUT / "AUDITORIA_BLOCO_KUZUSHI_GLIFOS.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["caractere", "ocorrências EN", "ocorrências PT", "largura EN→PT (px)", "altura do corpo EN→PT (px)", "haste EN→PT (px)", "igual?"])
        for c, r in resumo.items():
            igual = "IGUAL" if r["largura"][0] == r["largura"][1] and r["altura"][0] == r["altura"][1] and r["haste"][0] == r["haste"][1] else "DIFERENTE"
            w.writerow([c, r["n_en"], r["n_pt"], f"{r['largura'][0]}→{r['largura'][1]}", f"{r['altura'][0]}→{r['altura'][1]}", f"{r['haste'][0]}→{r['haste'][1]}", igual])
    # folha 12×: 1ª ocorrência de cada caractere comum, EN em cima e PT embaixo, mesma escala
    S = 12; cel = []
    img = {n: Image.open(T / f"{n}.png").convert("RGBA") for n in res}
    def recorte(n, g):
        im = img[n]; bg = Image.new("RGBA", im.size, (0, 0, 0, 255)); bg.alpha_composite(im)
        x0, x1 = g["x"]; return bg.convert("RGB").crop((x0 - 1, g["topo"] - 5, x1 + 2, g["topo"] + 14)).resize(((x1 - x0 + 3) * S, 19 * S), Image.NEAREST)
    pref = [c for c in "aeonBPS" if c in resumo] + [c for c in resumo if c not in "aeonBPS"]
    for c in pref:
        e = por["D2_EN"][c][0]; p = por["D1_PT"][c][0]; r = resumo[c]
        ie, ip = recorte("D2_EN", e), recorte("D1_PT", p)
        W = max(ie.size[0], ip.size[0], 150); o = Image.new("RGB", (W, ie.size[1] * 2 + 70), "white"); d = ImageDraw.Draw(o)
        d.text((2, 2), f"'{c}' EN (\"{e['campo'][:14]}\")", fill="black", font=FT); o.paste(ie, (0, 20))
        d.text((2, ie.size[1] + 24), f"'{c}' PT (\"{p['campo'][:14]}\")", fill="black", font=FT); o.paste(ip, (0, ie.size[1] + 42))
        d.text((2, ie.size[1] * 2 + 46), f"larg {r['largura'][0]}→{r['largura'][1]} alt {r['altura'][0]}→{r['altura'][1]} haste {r['haste'][0]}→{r['haste'][1]}", fill="black", font=FT)
        cel.append(o)
    linhas = [cel[i:i + 7] for i in range(0, len(cel), 7)]
    blocos = []
    for L in linhas:
        Wl = sum(c.size[0] + 16 for c in L); Hl = max(c.size[1] for c in L); b = Image.new("RGB", (Wl, Hl), "white"); x = 0
        for c in L:
            b.paste(c, (x, 0)); x += c.size[0] + 16
        blocos.append(b)
    Wf = max(b.size[0] for b in blocos); Hf = sum(b.size[1] + 20 for b in blocos) + 40
    f = Image.new("RGB", (Wf, Hf), "white"); ImageDraw.Draw(f).text((4, 8), "Mesmos caracteres EN (D2) × PT-BR atual, 12×, vizinho mais próximo (1ª ocorrência de cada um)", fill="black", font=FB); y = 40
    for b in blocos:
        f.paste(b, (0, y)); y += b.size[1] + 20
    f.save(F / "BLOCO_glifos_EN_x_PT_12x.png")
    print("não pareados:", json.dumps(nao, ensure_ascii=False)); print("só na PT:", so_pt)
    for c, r in resumo.items():
        print(f"  {c!r:5} EN×{r['n_en']:2d} PT×{r['n_pt']:2d}  largura {r['largura'][0]}→{r['largura'][1]}  altura {r['altura'][0]}→{r['altura'][1]}  haste {r['haste'][0]}→{r['haste'][1]}")


if __name__ == "__main__":
    main()
