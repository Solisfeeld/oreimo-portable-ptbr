#!/usr/bin/env python3
"""G-11 (17/12) — conferência tipográfica do subtítulo do bd_tbg: mede, letra a letra, o romaji JP ("kise kae block kuzushi") contra a Jost
nos parâmetros da V3 (corpo 10,75, peso 525, entreletra −0,1, base 103,75, início 229,5), com o "a" padrão (2 andares) e o "a" ss01
(a.alt, 1 andar). Só leitura. Saída: AG/G11_BD_TBG_TIPOGRAFIA_17DEZ/analise_letras.json (+ resumo no stdout)."""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); T = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_V3_D1_17DEZ/texturas"
OUT = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/G11_BD_TBG_TIPOGRAFIA_17DEZ"
FONTE = ROOT / "ferramentas/fontes/jost/Jost[wght].ttf"
CORPO, PESO, TRACK, BASE, X0, K = 10.75, 525, -0.1, 103.75, 229.5, 8
H, W = 272, 512


def fonte():
    f = ImageFont.truetype(str(FONTE), int(round(CORPO * K))); f.set_variation_by_axes([PESO]); return f


def letras(txt, ss01=False, x0=X0, track=TRACK):
    """cobertura de cada letra (lista de (char, x_inicial, mapa HxW))"""
    f = fonte(); x = x0 * K; out = []
    for ch in txt:
        feat = ["ss01"] if (ss01 and ch == "a") else None
        im = Image.new("L", (W * K, H * K), 0); d = ImageDraw.Draw(im)
        if ch != " ":
            d.text((x, BASE * K), ch, font=f, anchor="ls", fill=255, features=feat)
        cov = (np.array(im, float) / 255).reshape(H, K, W, K).mean((1, 3))
        out.append((ch, x / K, cov)); x += f.getlength(ch, features=feat) + track * K
    return out, x / K


def cob_jp(a, canal, den):
    return np.clip((255 - a[..., canal].astype(float)) / den, 0, 1)


def main():
    res = {}
    for disco, arq, canal, den in (("D2", "D2_JP_bd_tbg.png", 1, 155.0), ("D1", "D1_JP_bd_tbg.png", 2, 255.0)):
        j = np.array(Image.open(T / arq).convert("RGBA")); cj = cob_jp(j, canal, den)
        faixa = np.zeros((H, W), bool); faixa[94:107, 230:354] = True       # sem o ■ (x 218–229)
        r = {}
        for nome, ss in (("padrao", False), ("ss01", True)):
            ls, fim = letras("kise kae block kuzushi", ss)
            tot = sum(c for _, _, c in ls)
            r[nome] = dict(erro_total=round(float(np.abs(tot - cj)[faixa].sum()), 2), fim_x=round(fim, 2))
            # erro por letra: região = pixels onde a letra domina (cobertura própria > 0,02 e maior que a das vizinhas)
            pil = np.stack([c for _, _, c in ls]); dom = pil.argmax(0)
            por = []
            for i, (ch, x, c) in enumerate(ls):
                if ch == " ":
                    continue
                m = (dom == i) & ((c > 0.02) | (cj > 0.02)) & faixa & (pil.max(0) > 0.02)
                por.append(dict(letra=ch, x=round(x, 2), erro=round(float(np.abs(c - cj)[m].sum()), 2),
                                tinta_jp=round(float(cj[m].sum()), 2), tinta_jost=round(float(c[m].sum()), 2)))
            r[nome]["letras"] = por
        res[disco] = r
    # largura da linha PT nas duas variantes
    for nome, ss in (("padrao", False), ("ss01", True)):
        ls, fim = letras("quebra-blocos troca-roupa", ss); tot = sum(c for _, _, c in ls)
        xs = np.where((tot > 0.02).any(0))[0]
        res.setdefault("PT", {})[nome] = dict(fim_avanco=round(fim, 2), tinta_x=[int(xs.min()), int(xs.max())])
    OUT.joinpath("analise_letras.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    for d in ("D2", "D1"):
        for n in ("padrao", "ss01"):
            print(d, n, "erro total", res[d][n]["erro_total"], "| a:", [l for l in res[d][n]["letras"] if l["letra"] == "a"])
        print(d, "por letra (padrão):", [(l["letra"], l["erro"], l["tinta_jp"]) for l in res[d]["padrao"]["letras"]])
    print("PT:", res["PT"])


if __name__ == "__main__":
    main()
