#!/usr/bin/env python3
"""Folha (20/11) — D1 image_title/et_bg.gim.gz, nova PT no método/acabamento do EN do D2:
D1 JP · D2 EN (referência de acabamento) · D1 PT anterior (camadas, rejeitada) · D1 PT nova · D1 EN (fonte do traçado das letras),
em 1:1 e zoom 8× (vizinho mais próximo) da faixa em duas metades; medidas de candidatas/medidas_d1_extras_estilo_en.json.
Saída: folhas/D1_extras_estilo_EN.png
  build/venv/bin/python folhas_d1_extras_estilo_en.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; B = ROOT / "build/imagens"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)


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


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (90, 90, 90, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def main():
    m = json.load(open(OUT / "candidatas/medidas_d1_extras_estilo_en.json"))
    P = [("1. D1 JP original", B / "jp/image_title__image_title__et_bg.gim.gz.png", (95, 385)),
         ("2. D2 EN original (referência de acabamento)", B / "disco2/en/image_title__image_title__et_bg2.gim.gz.png", (40, 330)),
         ("3. D1 PT anterior (camadas — REJEITADA)", OUT / "candidatas/_HISTORICO_ETBG/d1_et_bg.gim.gz_camadas_REJEITADA.png", (95, 385)),
         ("4. D1 PT NOVA (método e acabamento do D2 EN)", OUT / "candidatas/d1/et_bg.gim.gz.png", (95, 385)),
         ("5. D1 EN original (fonte do traçado; m e n estragados)", B / "en/image_title__image_title__et_bg.gim.gz.png", (95, 385))]
    ims = [(n, sobre(p), xr) for n, p, xr in P]
    nat = lado([pilha([rot(n, 512), im], 0) for n, im, _ in ims])
    zs = []
    for parte in (0, 1):
        blocos = []
        for n, im, (x0, x1) in ims:
            meio = (x0 + x1) // 2; a, b = (x0, meio + 2) if parte == 0 else (meio - 2, x1)
            blocos.append(pilha([rot(f"{n.split(' (')[0]} — 8× (x {a}–{b - 1}, y 152–179)", (b - a) * 8), im.crop((a, 152, b, 180)).resize(((b - a) * 8, 28 * 8), Image.NEAREST)], 0))
        zs.append(pilha(blocos, 4))
    pl = m["placa_por_linha"]
    txt = ["O que o EN do D2 fez (análise pixel a pixel): manteve o JP fora da faixa (só ajuste de paleta ≤ 48) e nas linhas 161–163/173; nas linhas do texto (164–171) "
           "pôs um DEGRADÊ ROSA LISO (uma cor por linha) e as letras por cima — não reconstruiu arte. Medido no JP: nessas linhas o original também é uma PLACA OPACA "
           "(linhas 164–166: modelo de cor lisa erra 4–7 níveis × 28–34 do modelo transparente); o EN só refez a placa.",
           "D1 PT nova: placa nas linhas 164–171 (x 107–379) com as cores MEDIDAS NO JP do D1: " + ", ".join(f"{y} {tuple(v['cor'])}" for y, v in pl.items() if int(y) < 172) +
           f"; linha 172 (transparente): só {m['linha172_px_contaminados']} px contaminados pelas letras JP mudam ({m['linha172_px_com_arte_do_D2']} com a arte verdadeira do D2 sob a faixa, "
           f"{m['linha172_px_cor_da_placa']} com a cor da linha).",
           f"Letras: traçado do EN do D1 (o texto do D2 tem 308 px e não cabe nos ~270 px da faixa do D1) — {m['letras_px']} px; o \"m\" de \"imouto\" e o \"n\" do 1º \"nai\" do EN do D1 "
           "estavam estragados (miolo virou bloco liso) e foram trocados pelo \"m\" de \"omake\" e pelo \"n\" de \"no\" do mesmo texto; acabamento do EN do D2: núcleo (98,96,93) "
           f"e sombra creme (251,239,229) a +1,+1 ({m['sombra_px']} px). Sem desfoque, sem preenchimento por vizinhos.",
           f"Resto = JP (coração, borda, linhas 161–163 e 173, ponta arredondada, arte; o link do rodapé do EN do D1 NÃO foi copiado). Paleta P8 {m['cores']} cores; "
           f"erro de paleta na região máx. {m['erro_paleta_regiao_max']} (médio {m['erro_paleta_regiao_medio']}); fora da região {m['fora_px_alterados']} px, máx. {m['fora_dif_max']} níveis; "
           f"alfa = JP: {m['alfa_igual_JP']}."]
    folha = pilha([rot("DISCO 1 — image_title/et_bg.gim.gz — PT nova no método e acabamento do EN do Disco 2", 2700, FB, 30), nat] +
                  [rot(t, 2700) for t in txt] + zs, 8)
    folha.save(OUT / "folhas/D1_extras_estilo_EN.png"); print(folha.size)


if __name__ == "__main__":
    main()
