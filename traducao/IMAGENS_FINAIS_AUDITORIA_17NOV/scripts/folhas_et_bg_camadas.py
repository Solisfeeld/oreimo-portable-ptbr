#!/usr/bin/env python3
"""Folhas (18–20/11) do cabeçalho rosa dos Extras reconstruído em camadas — uma por disco:
JP original × EN original × PT anterior (cópia retangular do EN, embaçada) × PT corrigida (camadas), textura inteira 1:1 e
zoom 8× sem interpolação da faixa onde ela atravessa as personagens (em duas metades), mais as medidas.
Saídas: folhas/D1_et_bg_camadas.png, folhas/D2_et_bg2_camadas.png
  build/venv/bin/python folhas_et_bg_camadas.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=16):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (90, 90, 90, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def main():
    med = json.load(open(OUT / "candidatas/medidas_et_bg_camadas.json"))
    for d, chave, saida, metades in (("1", "d1/et_bg.gim.gz", "D1_et_bg_camadas.png", ((95, 245), (240, 390))),
                                     ("2", "d2/et_bg2.gim.gz", "D2_et_bg2_camadas.png", ((38, 205), (200, 367)))):
        m = med[chave]; nome = chave.split("/")[1]
        fontes = [("JP original", ROOT / m["jp"]), ("EN original", ROOT / m["en"]),
                  ("PT anterior (cópia retangular do EN — embaçada)", OUT / f"candidatas/_HISTORICO_ETBG/d{d}_{nome}_retangulo_EN_embacada.png"),
                  ("PT corrigida (camadas)", OUT / f"candidatas/{chave}.png")]
        nat = lado([pilha([rot(n + " — 1:1", 512, FT), sobre(p)], 0) for n, p in fontes])
        zooms = []
        for x0, x1 in metades:
            linhas = [pilha([rot(f"{n} — zoom 8× (x {x0}–{x1 - 1}, y 152–177)", (x1 - x0) * 8), sobre(p).crop((x0, 152, x1, 178)).resize(((x1 - x0) * 8, 26 * 8), Image.NEAREST)], 0)
                      for n, p in fontes]
            zooms.append(pilha(linhas, 4))
        info = [f"Faixa medida no JP (D1 contra a mesma arte descoberta no D2): camada rosa semitransparente P = α·S + (1−α)·A — linhas 161–162 α 0,75; "
                f"linhas 164–173 α 0,76; S = (251,195,220); linha 163 = borda quase opaca do JP (mantida). A arte aparece a ~24 % através da faixa.",
                f"Por que o EN/PT anterior ficou embaçado: nas linhas do texto (164–172) o EN trocou a arte por rosa liso pontilhado — as personagens somem ali.",
                f"Arte atrás das letras JP (linhas 164–172, x {m['regiao_x'][0]}–{m['regiao_x'][1]}): "
                + (f"{m['colunas_arte_do_D2']} colunas com a MESMA arte descoberta no D2 et_bg2 (deslocamento −51, −15; validada acima e abaixo da faixa); " if d == "1" else "")
                + f"{m['colunas_invertidas_apos_texto_jp']} colunas depois do texto JP por inversão exata da camada; demais por preenchimento só a partir de pixels reais "
                  f"vizinhos (no espaço da arte, antes de recompor a faixa).",
                f"Letras: {m['px_letra_EN']} px do EN {'do D1' if d == '1' else 'do D2'} (só letra: núcleo + contorno + antisserrilhado, sem o fundo inglês) — "
                f"{'IDÊNTICOS' if m['letras_identicas_ao_EN'] else 'DIFERENTES'} ao EN ({m['px_letras_diferentes_do_EN']} px diferentes). Coração = o do JP.",
                f"Fora da região: {m['fora_px_alterados']} px só por ajuste de paleta P8 (máx. {m['fora_dif_max']} níveis de 255, média {m['fora_dif_media']}); "
                f"região reconstruída quantizada na paleta: erro máx. {m['regiao_erro_paleta_max']}, médio {m['regiao_erro_paleta_medio']}; "
                f"{m['cores']} cores; alfa = JP: {m['alfa_igual_JP']}; dimensões {m['dimensoes'][0]}×{m['dimensoes'][1]}."]
        folha = pilha([rot(f"DISCO {d} — image_title/{nome} — cabeçalho rosa em camadas (arte · faixa semitransparente · letras do EN)", 4200, FB, 30),
                       nat, lado(zooms, 24)] + [rot(t, 4200) for t in info], 8)
        folha.save(OUT / "folhas" / saida); print(saida, folha.size)


if __name__ == "__main__":
    main()
