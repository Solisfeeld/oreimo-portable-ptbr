#!/usr/bin/env python3
"""Folha (18/11): tt_cesa APROVADA (endereço com https:// em 2 linhas) × NOVA candidata (endereço sem https:// em 1 linha).
Tela inteira 2× e zoom 4× do bloco a partir da linha do endereço, com o endereço destacado (retângulo) nas duas.
Saída: folhas/tt_cesa_endereco_aprovada_x_nova.png
  build/venv/bin/python folhas_tt_cesa_endereco.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
APROV = OUT / "candidatas/_HISTORICO_TTCESA/tt_cesa_PT_APROVADA_link_em_2_linhas.png"
NOVA = OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png"


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (40, 40, 40, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=24):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def caixa_vermelha(p, y0, y1):
    """caixa da tinta vermelha (endereço) nas linhas y0–y1"""
    a = np.array(Image.open(p).convert("RGB")).astype(int)
    m = (a[..., 0] - a[..., 2] > 60) & (a[..., 0] > 150); m[:y0] = False; m[y1 + 1:] = False; m[:, :64] = False; m[:, 416:] = False
    ys, xs = np.where(m); return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())


def main():
    med = json.load(open(OUT / "candidatas/_testes_TTCESA/medidas_tt_cesa_corrigida.json")); g = med["geometria"]
    ca = caixa_vermelha(APROV, 130, 175); cn = caixa_vermelha(NOVA, 130, 160)
    blocos = []
    for nome, p, cx in (("APROVADA (endereço em 2 linhas)", APROV, ca), ("NOVA candidata (endereço sem https:// em 1 linha)", NOVA, cn)):
        im = sobre(p)
        cheia = im.resize((1024, 544), Image.NEAREST); d = ImageDraw.Draw(cheia)
        d.rectangle([cx[0] * 2 - 4, cx[1] * 2 - 4, cx[2] * 2 + 5, cx[3] * 2 + 5], outline=(0, 120, 255), width=2)
        z = im.crop((62, 120, 418, 262)).resize((356 * 4, 142 * 4), Image.NEAREST); dz = ImageDraw.Draw(z)
        dz.rectangle([(cx[0] - 62) * 4 - 6, (cx[1] - 120) * 4 - 6, (cx[2] - 62) * 4 + 9, (cx[3] - 120) * 4 + 9], outline=(0, 120, 255), width=3)
        dz.line([((409 - 62) * 4, 0), ((409 - 62) * 4, z.size[1])], fill=(230, 0, 140), width=1)
        blocos.append(pilha([rot(nome + " — tela inteira 2×", 1424, FB, 26), cheia,
                             rot(f"zoom 4× (x 62–418, y 120–262) · azul = endereço (tinta x {cx[0]}–{cx[2]}, y {cx[1]}–{cx[3]}) · magenta = limite das linhas x 409", 1424), z], 4))
    a = np.array(Image.open(APROV).convert("RGBA")); b = np.array(Image.open(NOVA).convert("RGBA")); dif = (a != b).any(-1); ys = np.where(dif.any(1))[0]
    info = [f"Endereço exibido: 'solisfeeld.github.io/oreimo-portable-ptbr/' — uma linha, tinta x {cn[0]}–{cn[2]} (limite x 409; sobra {409 - cn[2]} px). "
            f"Mesma fonte/corpo ({g['corpo_texto_px']} px)/peso/espaçamento/cor; nada foi reduzido.",
            f"Mesmo passo entre linhas ({g['passo']} px) e mesmo ritmo; o texto passa de 10 para 9 linhas (as 4 linhas abaixo do endereço sobem uma posição; "
            f"última base y {g['bases_corpo'][-1]}, antes 246).",
            f"Pixels diferentes da aprovada: {int(dif.sum())}, só nas linhas y {ys.min()}–{ys.max()} (do endereço para baixo); título e 4 primeiras linhas "
            f"idênticos; fora do interior do painel: {med['px_alterados_fora_do_interior']} px."]
    folha = pilha([rot("tt_cesa — APROVADA × NOVA: endereço sem https:// em uma única linha (D1 = D2)", 2872, FB, 30), lado(blocos)] +
                  [rot(t, 2872) for t in info], 8)
    folha.save(OUT / "folhas/tt_cesa_endereco_aprovada_x_nova.png"); print(folha.size, cn, ca)


if __name__ == "__main__":
    main()
