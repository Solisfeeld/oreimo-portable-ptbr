#!/usr/bin/env python3
"""AUDITORIA GRÁFICA (21/11) — PASSO 4: folhas de contato para a CONFERÊNCIA VISUAL de TODOS os conteúdos distintos (JP e EN, 2 discos).
Cada miniatura: id do conteúdo (U####), discos/versões e moldura = cobertura PT conhecida
  verde = manifesto/construtor/build PT · laranja = EN mudou e não há PT · cinza = nenhuma cobertura.
Balões de réplica (image_tukkomi) com cobertura PT ficam fora das folhas (todos são texto por definição e têm estado medido);
os sem cobertura entram. Transparência sobre xadrez. Redução com LANCZOS (só para olhar; nada é gravado no jogo).
Saída: folhas/contato/<nn>_<categoria>_<parte>.png  e  dados/folhas_contato_indice.tsv (uid → folha)
"""
import csv, math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

A = Path(__file__).resolve().parent.parent; D = A / "dados"; O = A / "folhas/contato"; O.mkdir(parents=True, exist_ok=True)
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 11); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
COR = {"verde": (40, 170, 60), "laranja": (240, 140, 0), "cinza": (150, 150, 150)}
# categoria → (caixa da miniatura, colunas)
LAYOUT = {"image_bg": ((256, 136), 7), "image_event": ((256, 136), 7), "image_charactor:corpo": ((176, 176), 10), "image_charactor:rosto": ((64, 132), 24),
          "image_cutin": ((128, 128), 13), "image_ornament": ((128, 128), 13), "image_main": ((128, 128), 13), "image_title": ((256, 160), 7),
          "image_block": ((256, 160), 7), "omake": ((192, 192), 9), "live2d": ((192, 192), 9), "image_tukkomi": ((256, 136), 7),
          "first.dat": ((256, 160), 7), "ISO": ((256, 160), 7)}
POR_FOLHA = 70


def xadrez(w, h, t=6):
    a = np.full((h, w, 3), 205, np.uint8); yy, xx = np.mgrid[0:h, 0:w]; a[((yy // t + xx // t) % 2) == 0] = 175; return Image.fromarray(a)


def mini(px, caixa):
    im = Image.open(D / "png" / f"{px}.png").convert("RGBA"); bg = xadrez(*im.size).convert("RGBA"); im = Image.alpha_composite(bg, im).convert("RGB")
    im.thumbnail(caixa, Image.LANCZOS); return im


def grupo(u):
    c = u["categorias"].split(",")[0]
    if c.startswith("first.dat"):
        return "first.dat"
    if c == "image_charactor":
        w, h = map(int, u["dim"].split("x")); return "image_charactor:corpo" if w >= 256 else "image_charactor:rosto"
    return c


def main():
    U = list(csv.DictReader(open(D / "unicos.tsv", encoding="utf-8"), delimiter="\t"))
    sel = [u for u in U if not (u["categorias"].startswith("image_tukkomi") and u["cobertura"])]
    por = {}
    for u in sel:
        por.setdefault(grupo(u), []).append(u)
    idx = []; n = 0
    for g in LAYOUT:
        itens = sorted(por.get(g, []), key=lambda u: u["recursos"])
        if not itens:
            continue
        caixa, cols = LAYOUT[g]; pf = cols * max(1, POR_FOLHA // cols) if caixa[0] <= 128 else cols * 7
        if g == "image_charactor:rosto":
            pf = cols * 6
        for p in range(math.ceil(len(itens) / pf)):
            parte = itens[p * pf:(p + 1) * pf]; n += 1
            cw, ch = caixa[0] + 8, caixa[1] + 30; linhas = math.ceil(len(parte) / cols)
            fol = Image.new("RGB", (cols * cw + 8, linhas * ch + 34), (255, 255, 255)); dr = ImageDraw.Draw(fol)
            dr.text((6, 6), f"{g} — parte {p + 1} ({len(parte)} conteúdos; moldura: verde = PT conhecido, laranja = EN mudou sem PT, cinza = sem cobertura)", font=FB, fill=(0, 0, 0))
            for i, u in enumerate(parte):
                x, y = 4 + (i % cols) * cw, 30 + (i // cols) * ch
                cob = "verde" if u["cobertura"] else ("laranja" if any(v.endswith("en") for v in u["versoes"].split(",")) and not any(v.endswith("jp") for v in u["versoes"].split(",")) else "cinza")
                dr.rectangle([x, y, x + caixa[0] + 3, y + caixa[1] + 3], outline=COR[cob], width=2)
                im = mini(u["px"], caixa); fol.paste(im, (x + 2 + (caixa[0] - im.size[0]) // 2, y + 2 + (caixa[1] - im.size[1]) // 2))
                vs = u["versoes"].replace("D1jp,D1en", "D1").replace("D2en,D2jp", "D2").replace("D1en,D1jp", "D1").replace("D2jp,D2en", "D2")
                nome = u["recursos"].split(" ; ")[0].split(":", 1)[1].split("/")[-1] if u["categorias"].split(",")[0] != "image_charactor" else u["recursos"].split(" ; ")[0].split(":", 1)[1].replace("image_charactor/", "")
                dr.text((x, y + caixa[1] + 5), f"{u['uid'][1:]} {vs} {nome}"[: max(10, caixa[0] // 6)], font=F, fill=(0, 0, 0))
                idx.append(dict(uid=u["uid"], folha=f"{n:02d}_{g.replace(':', '_')}_{p + 1}.png", grupo=g, cobertura=cob))
            fol.save(O / f"{n:02d}_{g.replace(':', '_')}_{p + 1}.png")
    with open(D / "folhas_contato_indice.tsv", "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=list(idx[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(idx)
    print(n, "folhas,", len(idx), "conteúdos nas folhas, de", len(U), "conteúdos distintos (fora:", len(U) - len(idx), "balões com cobertura PT)")


if __name__ == "__main__":
    main()
