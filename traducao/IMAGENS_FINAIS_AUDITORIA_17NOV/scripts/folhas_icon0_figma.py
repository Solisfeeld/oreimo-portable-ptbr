#!/usr/bin/env python3
"""Folha: ICON0 D1 — referência do Figma × candidata rejeitada × nova (do Figma): 1×, 6×, sobreposição (Figma levado à grade
nativa pelo registro do logotipo × nova) e medidas (topo, base, altura, largura, traço, vãos, centro, distância ao traço).
  build/venv/bin/python folhas_icon0_figma.py"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from folhas_aluna_en import amp, rot, lin, col
from icon0_figma import amostra

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; F = OUT / "folhas"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)


def medidas(cov, escala_x=1.0, escala_y=1.0):
    """em px da TEXTURA: topo/base da tinta sólida, altura das versais (linhas com tinta ≥ 0,5 em ≥ 15 % das colunas), largura,
    traço vertical (mediana das corridas horizontais), vãos entre letras (colunas sem tinta ≥ 0,5 na faixa das versais)"""
    s = cov >= 0.5
    rows = s.sum(1); corpo = np.where(rows >= 0.15 * rows.max())[0]
    y0, y1 = corpo.min(), corpo.max()
    xs = np.where(s.any(0))[0]
    runs = []
    for r in s[y0:y1 + 1]:
        i = 0
        while i < len(r):
            if r[i]:
                j = i
                while j < len(r) and r[j]:
                    j += 1
                runs.append(j - i); i = j
            else:
                i += 1
    c = s[y0:y1 + 1].any(0)[xs.min():xs.max() + 1]; gaps = []; i = 0
    while i < len(c):
        if not c[i]:
            j = i
            while j < len(c) and not c[j]:
                j += 1
            gaps.append(j - i); i = j
        else:
            i += 1
    return dict(topo=round(y0 / escala_y, 2), base=round((y1 + 1) / escala_y, 2), altura=round((y1 - y0 + 1) / escala_y, 2),
                x=[round(xs.min() / escala_x, 2), round((xs.max() + 1) / escala_x, 2)], largura=round((xs.max() - xs.min() + 1) / escala_x, 2),
                traco=round(float(np.median([r for r in runs if r <= 6 * escala_x])) / escala_x, 2),
                vaos=[round(g / escala_x, 1) for g in gaps])


def main():
    ref = np.array(Image.open(OUT / "referencias_mike/ICON0_figma_DADOS_DE_INSTALACAO.png").convert("RGB"))
    nova = np.array(Image.open(OUT / "candidatas/d1/ICON0.PNG").convert("RGB"))
    rej = np.array(Image.open(OUT / "candidatas/_HISTORICO_ICON0/ICON0_DADOS_noto900_rejeitada.png").convert("RGB"))
    m = json.load(open(OUT / "candidatas/d1/medidas_ICON0.json")); rg = m["registro"]
    p = [rg["sx"], rg["sy"], rg["tx"], rg["ty"]]
    figma_nat = np.clip(np.round(amostra(ref.astype(np.float32), p, 0, 80, sub=8)), 0, 255).astype(np.uint8)   # Figma na grade nativa
    rows = [lin([rot(ref, "1. Figma (captura, como enviada)"), rot(rej, "2. candidata rejeitada (1×)"), rot(nova, "3. NOVA, do Figma (1×)")]),
            lin([rot(amp(figma_nat, 6), "1. Figma levado à grade nativa (só para comparar; tem as guias) — 6×"),
                 rot(amp(nova, 6), "3. NOVA — 6×")]),
            lin([rot(amp(rej, 6), "2. rejeitada — 6×")])]
    # sobreposição: diferença Figma(nativo, sem guias na faixa) × nova, na faixa da legenda
    a = figma_nat.astype(int)[60:80]; b = nova.astype(int)[60:80]
    d = np.abs(a - b).max(-1)
    ov = np.zeros((20, 144, 3), np.uint8); ov[..., 0] = 255 - b.mean(-1).astype(np.uint8); ov[..., 1] = 255 - a.mean(-1).astype(np.uint8)
    rows.append(lin([rot(amp(ov, 8), "sobreposição na faixa da legenda (y 60–79), 8× — vermelho = só NOVA · verde = só Figma · amarelo = ambos"),]))
    # medidas
    cfig = np.load(OUT / "candidatas/d1/cobertura_ICON0_figma.npy")
    capcov = np.clip((255 - ref.astype(float).mean(-1)) / (255 - np.array(m["cor_texto"]).mean()), 0, 1)
    ya, yb = m["guias_captura"]["rosa_y"]; capcov[:ya + 1] = 0; capcov[yb:] = 0; capcov[:, :10] = 0; capcov[:, 299:] = 0
    capcov[:, m["guias_captura"]["azul_x"]] = np.maximum(capcov[:, [x - 1 for x in m["guias_captura"]["azul_x"]]], 0)
    mf = medidas(capcov, rg["sx"], rg["sy"]); mf["topo"] = round(mf["topo"] - rg["ty"] / rg["sy"], 2); mf["base"] = round(mf["base"] - rg["ty"] / rg["sy"], 2)
    mf["x"] = [round(v - rg["tx"] / rg["sx"], 2) for v in mf["x"]]
    mn = medidas(cfig)
    t = ["Medidas em px da textura (Figma: captura convertida pelo registro do logotipo; NOVA: na grade nativa 144×80)",
         f"Figma: topo {mf['topo']} · base {mf['base']} · altura das versais {mf['altura']} · x {mf['x'][0]}–{mf['x'][1]} (largura {mf['largura']}) · traço {mf['traco']} · vãos {mf['vaos']}",
         f"NOVA : topo {mn['topo']} · base {mn['base']} · altura das versais {mn['altura']} · x {mn['x'][0]}–{mn['x'][1]} (largura {mn['largura']}) · traço {mn['traco']} · vãos {mn['vaos']}",
         f"NOVA: tinta total x {m['tinta_total_x']} y {m['tinta_total_y']} (acentos/cedilha inclusos) · margens {m['margem_esquerda_px']}/{m['margem_direita_px']} px · centro x {m['centro_texto_x']} "
         f"(guia azul do Figma em x {m['guias_captura']['azul_na_textura_x'][0]}) · 1 linha livre até o traço (y 77) · traço = JP: {m['traco_igual_JP']} · px alterados fora da faixa: {m['px_alterados_fora_da_faixa']}",
         f"Guias do Figma na textura: rosa em y {m['guias_captura']['rosa_na_textura_y']} (o texto fica entre elas) — não incorporadas à textura"]
    im = Image.new("RGB", (1900, 22 * len(t) + 6), (255, 255, 255)); dr = ImageDraw.Draw(im)
    for i, x in enumerate(t):
        dr.text((4, 4 + 22 * i), x, fill=(0, 0, 0), font=FT)
    rows.append(np.array(im))
    Image.fromarray(col(rows)).save(F / "D1_ICON0_figma.png")
    json.dump(dict(figma=mf, nova=mn), open(OUT / "candidatas/d1/medidas_ICON0_figma_x_nova.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(dict(figma=mf, nova=mn), ensure_ascii=False))


if __name__ == "__main__":
    main()
