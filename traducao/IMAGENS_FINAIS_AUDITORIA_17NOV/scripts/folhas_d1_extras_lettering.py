#!/usr/bin/env python3
"""Folha (20/11) — D1 image_title/et_bg.gim.gz, lettering refeito pixel a pixel:
1 JP · 2 EN · 3 PT rejeitada (camadas) · 4 PT atual antes do refinamento (estilo EN) · 5 PT NOVA, em 1:1; ampliação 12× (vizinho mais
próximo) das palavras imouto, 1º nai, wake, kawaii, tsuzuku, omake nas 5 versões; D1 nova × D2 EN lado a lado em 1:1 e 4×; o alfabeto
de pixel usado (16×). Sem guias sobre as imagens. Saída: folhas/D1_extras_lettering.png
  build/venv/bin/python folhas_d1_extras_lettering.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import d1_extras_lettering as LET  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent; B = ROOT / "build/imagens"; H = OUT / "candidatas/_HISTORICO_ETBG"
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); Ht = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, Ht), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=14):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); Ht = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, Ht), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def sobre(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (90, 90, 90, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def main():
    m = json.load(open(OUT / "candidatas/medidas_d1_extras_lettering.json"))
    V = [("1. JP original", B / "jp/image_title__image_title__et_bg.gim.gz.png"), ("2. EN original", B / "en/image_title__image_title__et_bg.gim.gz.png"),
         ("3. PT rejeitada (camadas)", H / "d1_et_bg.gim.gz_camadas_REJEITADA.png"), ("4. PT atual antes do refinamento", H / "d1_et_bg.gim.gz_estilo_EN_antes_do_refinamento.png"),
         ("5. PT NOVA (lettering pixel a pixel)", OUT / "candidatas/d1/et_bg.gim.gz.png")]
    ims = [(n, sobre(p)) for n, p in V]
    nat = lado([pilha([rot(n, 512), im], 0) for n, im in ims])
    # palavras
    txt = m["frase"].replace(" ", ""); pos = m["posicoes"]; S = 12
    alvos = []
    for w in ("imouto", "nai", "wake", "kawaii", "tsuzuku", "omake"):
        i = txt.find(w); alvos.append((w if w != "nai" else "1º nai", pos[i][1] - 4, pos[i + len(w) - 1][2] + 5))
    linhas = []
    for n, im in ims:
        cel = [im.crop((a, 159, b, 177)).resize(((b - a) * S, 18 * S), Image.NEAREST) for _, a, b in alvos]
        linhas.append(pilha([rot(n, 600), lado(cel, 10)], 0))
    cab = lado([rot(f"{w} (x {a}–{b - 1}, y 159–176)", (b - a) * S) for w, a, b in alvos], 10)
    zoom = pilha([cab] + linhas, 6)
    d2 = sobre(B / "disco2/en/image_title__image_title__et_bg2.gim.gz.png"); d1 = ims[-1][1]
    par = lado([pilha([rot("D1 PT NOVA — 1:1", 512), d1], 0), pilha([rot("D2 EN (referência) — 1:1", 512), d2], 0)])
    par4 = pilha([rot("D1 PT NOVA — 4× (x 96–385, y 156–177)", 1160), d1.crop((96, 156, 386, 178)).resize((1160, 88), Image.NEAREST),
                  rot("D2 EN — 4× (x 41–330, y 156–177)", 1160), d2.crop((41, 156, 331, 178)).resize((1160, 88), Image.NEAREST)], 2)
    # alfabeto
    alf = sorted(LET.ALFABETO); W = sum(len(LET.ALFABETO[c][0]) + 2 for c in alf) + 2
    a = np.zeros((11, W, 3)); a[:] = np.array(m["placa"]["168"], float); x = 1
    for c in alf:
        g = LET.ALFABETO[c]
        for i, l in enumerate(g):
            for k, ch in enumerate(l):
                if ch == "#":
                    a[1 + i, x + k] = LET.NUCLEO
                    if not (i + 1 < len(g) and k + 1 < len(l) and g[i + 1][k + 1] == "#"):
                        if a[2 + i, x + k + 1].tolist() != list(LET.NUCLEO): a[2 + i, x + k + 1] = LET.SOMBRA
        x += len(g[0]) + 2
    alfa = Image.fromarray(a.astype(np.uint8)).resize((W * 16, 11 * 16), Image.NEAREST)
    txtl = [f"Lettering: fonte de pixel desenhada à mão no estilo do EN do D2 (letras de 3 px, m/w 5, i/l 1, r/t 2; altura-x 5, ascendente 2, descendente 2; hastes de 1 px), "
            f"núcleo (98,96,93) e sombra creme (251,239,229) a +1,+1 do EN do D2 — sem antisserrilhado borrado, sem desfoque, sem interpolação; {m['px_nucleo']} px de núcleo, {m['px_sombra']} de sombra.",
            f"Romanização do EN do D1 sem nenhuma mudança. Espaço: 1 px entre letras, {m['vao_palavra']} px entre palavras (como o D2), \"_\" encaixado sob o vão; texto x {m['x_texto'][0]}–{m['x_texto'][1]} "
            f"({m['largura_com_sombra']} px com a sombra) — cabe entre o coração e a ponta arredondada.",
            "Corrigidos: \"m\" de imouto (miolo virou bloco no EN), \"n\" do 1º nai (parecia \"r\"), \"a\" de wake (parecia \"o\"), letras coladas do EN do D1 (agora 1 px entre todas as letras).",
            f"Placa rosa das linhas 164–171 com as cores medidas no JP; linha 172: {m['linha172_arte_D2']} px com a arte verdadeira do D2 sob a faixa e {m['linha172_cor_da_linha']} com a cor da linha "
            f"(só onde havia resto das letras JP). Fora: {m['fora_px_alterados']} px de ajuste de paleta, máx. {m['fora_dif_max']} níveis; núcleo/sombra com cores exatas: {m['cores_exatas_nucleo_sombra']}; "
            f"{m['cores']} cores; alfa = JP: {m['alfa_igual_JP']}."]
    folha = pilha([rot("DISCO 1 — image_title/et_bg.gim.gz — lettering refeito pixel a pixel (romanização do EN, acabamento do EN do D2, base JP)", 2700, FB, 30), nat] +
                  [rot(t, 2700) for t in txtl] + [rot("Ampliação 12× (vizinho mais próximo) dos trechos problemáticos", 1200, FB, 28), zoom,
                  rot("D1 nova × D2 EN (mesmo padrão de acabamento)", 1200, FB, 28), par, par4, rot("Alfabeto de pixel usado (16×, sobre a cor da placa)", 1200, FB, 28), alfa], 8)
    folha.save(OUT / "folhas/D1_extras_lettering.png"); print(folha.size)


if __name__ == "__main__":
    main()
