#!/usr/bin/env python3
"""Etapa gráfica (13/11), lote 3, Grupo A: prévias dos carimbos dourados v10 (fonte 31/26, acabamento do contorno medido no JP).

  build/venv/bin/python previas_lote3_carimbos.py
Gera em PREVIAS_PARA_AVALIACAO/LOTE_03/: A1 (os 7: JP | PT anterior | v10 Bold | v10 Medium), A2 (zoom do contorno + perfil
de opacidade do marrom), A3 (ponta P1 × P2 × P3) e A4 (simulação em 480×272).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
sys.path.insert(0, str(E / "scripts"))
import perfil_contorno_carimbo as pc  # noqa: E402

F = "/home/mike/Documentos/Oreimo/ferramentas/fontes/notosansjp/NotoSansJP[wght].ttf"
FN, FT, FP = ImageFont.truetype(F, 19), ImageFont.truetype(F, 25), ImageFont.truetype(F, 16)
for f in (FN, FT, FP):
    f.set_variation_by_axes([600])
R = E / "RECURSOS_CORRIGIDOS/imagens"
L = E / "PREVIAS_PARA_AVALIACAO/LOTE_03"
FR = {1: "Nem pensar!!", 2: "Hã!?", 3: "Joga fora", 4: "O quê?", 5: "Eu!?", 6: "Idiota!!", 7: "É verdade!"}
ANT = {1: 31, 2: 48, 3: 42, 4: 47, 5: 48, 6: 47, 7: 38}
jp = lambda k: Image.open(E / f"_trabalho/png/d2/jp/image_main__s2_t00{k}.gim.png")
pt = lambda k: Image.open(E / f"_trabalho/png/d2/pt/image_main__s2_t00{k}.gim.png")
v10 = lambda k, peso, pos: Image.open(R / f"d1d2_s2_t00{k}_v10{peso}_{pos}.png")


def xad(im, t=4):
    a = np.array(im.convert("RGBA")).astype(float)
    yy, xx = np.indices(a.shape[:2])
    c = np.where((((yy // t) + (xx // t)) % 2)[..., None] == 0, 205, 170)
    al = a[..., 3:] / 255
    return Image.fromarray((a[..., :3] * al + c * (1 - al)).astype(np.uint8))


def a1():
    S = 2
    W, H = 256 * S + 16, 128 * S + 34
    cols = [("JP original", jp, lambda k: ""), ("PT anterior", pt, lambda k: f"s2_t00{k} “{FR[k]}” — frase {ANT[k]}, nome 26"),
            ("PT corrigido — v10 Bold", lambda k: v10(k, "B", "p3"), lambda k: "frase 31, nome 26"),
            ("Alternativa — v10 Medium", lambda k: v10(k, "M", "p3"), lambda k: "frase 31, nome 26")]
    im = Image.new("RGB", (W * 4 + 30, 140 + H * 7), "white")
    d = ImageDraw.Draw(im)
    d.text((20, 10), "Grupo A — carimbos dourados s2_t001–007 (2×): frases em 31, “Kyousuke” em 26, sem exceções", fill="black", font=FT)
    d.text((20, 44), "v10: letra menos grossa e contorno com o acabamento medido no JP (marrom com franja suave + sombra). Nome na opção P3 nas explosões.",
           fill=(60, 60, 60), font=FN)
    for c, (rot, _, _) in enumerate(cols):
        d.text((20 + c * W, 84), rot, fill=(20, 20, 20), font=FT)
    for r, k in enumerate(range(1, 8)):
        for c, (_, arq, leg) in enumerate(cols):
            x, y = 20 + c * W, 126 + r * H
            im.paste(xad(arq(k)).resize((256 * S, 128 * S), Image.NEAREST), (x, y))
            d.text((x + 2, y + 128 * S + 2), leg(k), fill=(60, 60, 60), font=FN)
    im.save(L / "A1_carimbos_dourados_JP_anterior_corrigido.png"); print("A1", im.size)


def op(c):
    c = np.array(c, float)
    return float(np.clip(((255 - c[0]) / 126 + (255 - c[2]) / 253) / 2, 0, 1))


def a2():
    Z = 10
    cortes = [("frase", {"jp": (5, (58, 44, 106, 84)), "pt": (5, (92, 42, 140, 82))}),
              ("frase", {"jp": (1, (26, 40, 74, 80)), "pt": (1, (24, 44, 72, 84))}),
              ("nome", {"jp": (5, (12, 6, 60, 46)), "pt": (5, (2, 10, 50, 50))})]
    cols = [("JP original", "jp", jp), ("PT anterior", "pt", pt), ("PT corrigido — v10 Bold", "pt", lambda k: v10(k, "B", "p3")),
            ("Alternativa — v10 Medium", "pt", lambda k: v10(k, "M", "p3"))]
    cw, chh = 48 * Z, 40 * Z
    im = Image.new("RGB", (40 + 4 * (cw + 12), 120 + len(cortes) * (chh + 40) + 420), "white")
    d = ImageDraw.Draw(im)
    d.text((20, 10), "Grupo A — contorno das letras em zoom 10× (marrom / amarelo queimado): JP × PT", fill="black", font=FT)
    d.text((20, 44), "No JP o contorno é o marrom (129,95,2) com 1 px cheio e franja suave de ~2 px; à direita e embaixo, sombra de ~1,5 px (frase) e ~0,5 px (nome).",
           fill=(60, 60, 60), font=FN)
    for c, (rot, _, _) in enumerate(cols):
        d.text((20 + c * (cw + 12), 80), rot, fill=(20, 20, 20), font=FT)
    y = 118
    for zona, cx in cortes:
        for c, (_, qual, arq) in enumerate(cols):
            k, box = cx[qual]
            im.paste(xad(arq(k), 2).crop(box).resize((cw, chh), Image.NEAREST), (20 + c * (cw + 12), y))
        d.text((20, y + chh + 4), f"{zona} — s2_t00{cx['jp'][0]}", fill=(60, 60, 60), font=FN)
        y += chh + 40
    # perfil de opacidade do marrom através do contorno (frase, hastes verticais): esquerda (só contorno) e direita (contorno + sombra)
    d.text((20, y), "Opacidade do marrom a cada pixel a partir da borda da letra (mediana das hastes verticais da frase; 0 = fundo, 1 = marrom cheio)", fill=(20, 20, 20), font=FN)
    series = [("JP (7 carimbos)", (0, 150, 0), [E / f"_trabalho/png/d2/jp/image_main__s2_t00{k}.gim.png" for k in range(1, 8)]),
              ("PT anterior", (220, 0, 0), [E / f"_trabalho/png/d2/pt/image_main__s2_t00{k}.gim.png" for k in range(1, 8)]),
              ("v10 Bold", (0, 60, 255), [R / f"d1d2_s2_t00{k}_v10B_p3.png" for k in range(1, 8)]),
              ("v10 Medium", (150, 0, 200), [R / f"d1d2_s2_t00{k}_v10M_p3.png" for k in range(1, 8)])]
    gy, gh, gw = y + 40, 280, 620
    tab = []
    for lado, gx, tit in ((0, 60, "lado ESQUERDO (só contorno): pixels para fora da letra"), (1, 60 + gw + 120, "lado DIREITO (contorno + sombra): pixels para fora da letra")):
        d.text((gx, gy - 6), tit, fill=(60, 60, 60), font=FP)
        d.rectangle([gx, gy + 20, gx + gw, gy + 20 + gh], outline=(120, 120, 120))
        for v in (0, 0.5, 1):
            yy = gy + 20 + gh - v * gh
            d.line([(gx, yy), (gx + gw, yy)], fill=(225, 225, 225)); d.text((gx - 36, yy - 10), f"{v:g}", fill=(60, 60, 60), font=FP)
        for i in range(1, 7):
            d.text((gx + (i - 0.5) / 6 * gw - 20, gy + 24 + gh), f"{i} px", fill=(60, 60, 60), font=FP)
        for nome, cor, arqs in series:
            es, ds = [], []
            for a in arqs:
                e, dd = pc.perfis(str(a))
                if len(e):
                    es.append(e); ds.append(dd)
            e, dd = np.concatenate(es), np.concatenate(ds)
            me, md = np.median(e, 0), np.median(dd, 0)
            vals = [op(me[6 - i]) for i in range(6)] if lado == 0 else [op(md[3 + i]) for i in range(6)]
            pts = [(gx + (i + 0.5) / 6 * gw, gy + 20 + gh - v * gh) for i, v in enumerate(vals)]
            d.line(pts, fill=cor, width=4)
            for p in pts:
                d.ellipse([p[0] - 4, p[1] - 4, p[0] + 4, p[1] + 4], fill=cor)
            if lado == 0:
                tab.append((nome, len(e), vals))
            else:
                tab[[t[0] for t in tab].index(nome)] += (vals,)
    xx = 60
    for nome, cor, _ in series:
        d.rectangle([xx, gy + 60 + gh, xx + 26, gy + 72 + gh], fill=cor); d.text((xx + 34, gy + 54 + gh), nome, fill=(20, 20, 20), font=FN); xx += 260
    im = im.crop((0, 0, im.width, gy + gh + 100))
    im.save(L / "A2_contorno_das_letras_zoom_JP_x_PT.png"); print("A2", im.size)
    for nome, n, ve, vd in tab:
        print(f"   {nome:16s} {n:4d} cortes | esq: " + " ".join(f"{v:.2f}" for v in ve) + " | dir: " + " ".join(f"{v:.2f}" for v in vd))


if __name__ == "__main__":
    a1(); a2()
