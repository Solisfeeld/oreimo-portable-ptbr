#!/usr/bin/env python3
"""G-11 (17/12) — ajuste letra a letra do romaji JP do bd_tbg (D1 e D2): para cada letra de "kise kae block kuzushi", acha o deslocamento
horizontal ótimo (passo 1/16 px) da Jost (padrão e, no "a", ss01) contra a cobertura JP, mantendo as vizinhas no lugar ajustado
(ajuste iterativo, 3 passes). Mede: x ótimo, erro, tinta, e o avanço real entre letras no JP. Só leitura.
Saída: AG/G11_BD_TBG_TIPOGRAFIA_17DEZ/ajuste_letras_{D1,D2}.json."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import g11_tipografia_analise_17dez as G  # noqa: E402

TXT = "kise kae block kuzushi"


def glifo(f, ch, x, ss):
    K = G.K; im = Image.new("L", (G.W * K, 16 * K), 0); d = ImageDraw.Draw(im)
    d.text((x * K, (G.BASE - 92) * K), ch, font=f, anchor="ls", fill=255, features=["ss01"] if ss else None)
    out = np.zeros((G.H, G.W)); out[92:108] = (np.array(im, float) / 255).reshape(16, K, G.W, K).mean((1, 3)); return out


def ajustar(cj, ss_a):
    f = G.fonte(); ls, _ = G.letras(TXT, ss01=ss_a)
    xs = [x for _, x, _ in ls]; ch = [c for c, _, _ in ls]
    cache = {}
    def g(i, x):
        k = (ch[i], round(x * 16)); 
        if k not in cache: cache[k] = glifo(f, ch[i], round(x * 16) / 16, ss_a and ch[i] == "a")
        return cache[k]
    faixa = np.zeros((G.H, G.W), bool); faixa[94:107, 230:354] = True
    for _ in range(3):
        for i in range(len(ch)):
            if ch[i] == " ": continue
            outros = sum(g(k, xs[k]) for k in range(len(ch)) if k != i and ch[k] != " ")
            melhor = min(np.arange(xs[i] - 1.5, xs[i] + 1.5001, 1 / 16), key=lambda x: np.abs(outros + g(i, x) - cj)[faixa].sum())
            xs[i] = round(melhor * 16) / 16
    tot = sum(g(k, xs[k]) for k in range(len(ch)) if ch[k] != " ")
    pil = np.stack([g(k, xs[k]) if ch[k] != " " else np.zeros((G.H, G.W)) for k in range(len(ch))]); dom = pil.argmax(0)
    por = []
    for i in range(len(ch)):
        if ch[i] == " ": continue
        m = (dom == i) & (pil.max(0) > 0.02) & faixa
        por.append(dict(letra=ch[i], x=xs[i], erro=round(float(np.abs(tot - cj)[m].sum()), 2), tinta_jp=round(float(cj[m].sum()), 2)))
    return dict(erro_total=round(float(np.abs(tot - cj)[faixa].sum()), 2), letras=por)


def main():
    for disco, arq, canal, den in (("D2", "D2_JP_bd_tbg.png", 1, 155.0), ("D1", "D1_JP_bd_tbg.png", 2, 255.0)):
        cj = G.cob_jp(np.array(Image.open(G.T / arq).convert("RGBA")), canal, den)
        r = {n: ajustar(cj, s) for n, s in (("padrao", False), ("ss01", True))}
        G.OUT.joinpath(f"ajuste_letras_{disco}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
        for n in r:
            print(disco, n, "erro total", r[n]["erro_total"], [(l["letra"], l["x"], l["erro"]) for l in r[n]["letras"]])


if __name__ == "__main__":
    main()
