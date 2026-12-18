#!/usr/bin/env python3
"""Folha (18/11): cabeçalho rosa dos Extras — D1 (et_bg): JP × EN do D1 (fonte dos pixels) × PT nova; D2 (et_bg2): JP × EN × PT nova.
Textura inteira 1:1 (nativa) e zoom 4× sem interpolação da faixa copiada; medidas de medidas_et_bg_cabecalho_exato.json.
Saída: folhas/et_bg_cabecalho_D1_D2.png
  build/venv/bin/python folhas_et_bg_cabecalho.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
FT = ImageFont.truetype(str(ROOT / "ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"), 15)
FB = ImageFont.truetype(str(ROOT / "ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"), 18); FB.set_variation_by_axes([700])


def rot(t, w, fo=FT, h=26):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 2), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=20):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (90, 90, 90, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def main():
    med = json.load(open(OUT / "candidatas/medidas_et_bg_cabecalho_exato.json"))
    partes = [rot("Cabeçalho rosa dos Extras — faixa do texto copiada do inglês pixel a pixel (nada integrado)", 2000, FB, 32)]
    for chave, titulo, extras in (("d1/et_bg.gim.gz", "DISCO 1 — image_title/et_bg.gim.gz (o D1 não tem et_bg2)", "EN do D1 (fonte dos pixels)"),
                                  ("d2/et_bg2.gim.gz", "DISCO 2 — image_title/et_bg2.gim.gz", "EN do D2")):
        m = med[chave]; x0, y0, x1, y1 = m["retangulo_copiado_do_EN"]
        fontes = [("JP original", ROOT / m["jp"]), (extras, ROOT / m["en"]), ("PT nova (candidata)", OUT / f"candidatas/{chave}.png")]
        nat = lado([pilha([rot(n + " — 1:1 nativo", 512), sobre(p)], 0) for n, p in fontes])
        zs = []
        for n, p in fontes:
            z = sobre(p).crop((x0 - 8, y0 - 6, x1 + 8, y1 + 6)); z = z.resize((z.size[0] * 4, z.size[1] * 4), Image.NEAREST)
            d = ImageDraw.Draw(z); d.rectangle([8 * 4 - 1, 6 * 4 - 1, (x1 - x0 + 8) * 4, (y1 - y0 + 6) * 4], outline=(0, 120, 255), width=1)
            zs.append(pilha([rot(n + " — zoom 4× sem interpolação (azul = retângulo copiado)", z.size[0]), z], 0))
        info = [f"Retângulo copiado do EN: x {x0}–{x1 - 1}, y {y0}–{y1 - 1} ({m['px_faixa']} px; do coração ao fim do texto). "
                f"Faixa da candidata × EN: {m['px_faixa_diferentes_do_EN']} px diferentes → {'IDÊNTICA' if m['faixa_identica_ao_EN'] else 'DIFERENTE'} ao EN (RGBA).",
                f"Paleta P8: {m['cores_final']} cores (faixa EN {m['cores_da_faixa_EN']} cores, exatas). Fora da faixa: {m['fora_px_alterados']} px ajustados à paleta, "
                f"diferença máx. {m['fora_dif_max']} níveis (de 255), média {m['fora_dif_media_alterados']}; alfa = JP" + ("; link do rodapé do EN do D1 NÃO copiado." if chave.startswith("d1") else ".")]
        if chave.startswith("d1"):
            info += ["JP do D1 (transcrito da textura): 「俺の妹がこんなに可愛いわけがないポータブルが続くわけがない_おまけ」 — idêntico ao do D2 (comparado nos pixels).",
                     "Romanização (a do EN, no próprio EN do D1): \"ore no imouto ga konna ni kawaii wake ga nai portable ga tsuzuku wake ga nai_omake\" — mesma frase, "
                     "fonte, corpo, cor e acabamento do EN do D2 (o EN do D1 já tinha feito a versão romanizada)."]
        partes += [rot(titulo, 2000, FB, 30), nat, lado(zs, 12)] + [rot(t, 2000) for t in info]
    folha = pilha(partes, 8); folha.save(OUT / "folhas/et_bg_cabecalho_D1_D2.png"); print(folha.size)


if __name__ == "__main__":
    main()
