#!/usr/bin/env python3
"""Folha de conferência do lettering do os_icon (etapa D, 06/12/2026): colunas = versões (JP, v6 vigente, candidatas),
blocos = 4 fundos (xadrez, branco, preto, cinza); cada célula mostra a faixa do rótulo ampliada (vizinho mais próximo) com grade
de pixels e guias (magenta = topo das maiúsculas, ciano = linha de base), mais o ícone inteiro em 1:1 e 2×.
Só lê os PNGs. Uso:
  folha_lettering_os_icon.py SAIDA.png CELULA(0|2) ESCALA rot=arq.png [rot=arq.png ...]
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rotulos import fonte  # noqa: E402

FUNDOS = (("xadrez", None), ("branco", (255, 255, 255)), ("preto", (0, 0, 0)), ("cinza", (128, 128, 128)))
GUIAS = {0: (31, 36), 2: (30, 36)}   # topo / base das maiúsculas na célula (JP)


def xadrez(w, h, c):
    im = Image.new("RGB", (w, h), (200, 200, 200))
    d = ImageDraw.Draw(im)
    for y in range(0, h, c):
        for x in range(0, w, c):
            if (x // c + y // c) % 2:
                d.rectangle([x, y, x + c - 1, y + c - 1], fill=(150, 150, 150))
    return im


def sobre(im, cor, c=4):
    f = xadrez(im.width, im.height, c) if cor is None else Image.new("RGB", im.size, cor)
    f.paste(im, (0, 0), im)
    return f


def main():
    saida, cel, esc = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    vers = [a.split("=", 1) for a in sys.argv[4:]]
    y0 = cel * 40
    rec = (0, y0 + 26, 42, y0 + 40)          # faixa do rótulo
    topo, base = GUIAS[cel]
    W, H = (rec[2] - rec[0]) * esc, (rec[3] - rec[1]) * esc
    pad, cab = 8, 18
    icw = 64 * 3 + 8
    cw = max(W, icw)
    folha = Image.new("RGB", (pad + len(vers) * (cw + pad), cab + len(FUNDOS) * (H + 40 * 2 + 3 * pad + cab) + pad),
                      (36, 36, 36))
    d = ImageDraw.Draw(folha)
    for j, (fn, cor) in enumerate(FUNDOS):
        yb = cab + j * (H + 80 + 3 * pad + cab)
        for k, (rot, arq) in enumerate(vers):
            im = Image.open(arq).convert("RGBA")
            x = pad + k * (cw + pad)
            d.text((x, yb), f"{rot} — fundo {fn}", fill=(255, 255, 255), font=fonte(12))
            faixa = im.crop(rec).resize((W, H), Image.NEAREST)
            bg = sobre(faixa, cor, esc)
            g = ImageDraw.Draw(bg)
            for gx in range(0, W, esc):
                g.line([(gx, 0), (gx, H)], fill=(90, 90, 90) if cor != (0, 0, 0) else (60, 60, 60))
            for gy in range(0, H, esc):
                g.line([(0, gy), (W, gy)], fill=(90, 90, 90) if cor != (0, 0, 0) else (60, 60, 60))
            for ly, c in ((topo, (255, 0, 255)), (base + 1, (0, 220, 255))):
                yy = (ly - rec[1]) * esc
                g.line([(0, yy), (W, yy)], fill=c, width=2)
            folha.paste(bg, (x, yb + cab))
            icone = im.crop((0, y0, 64, y0 + 40))
            folha.paste(sobre(icone, cor, 4), (x, yb + cab + H + pad))
            folha.paste(sobre(icone.resize((128, 80), Image.NEAREST), cor, 8), (x + 64 + 8, yb + cab + H + pad))
    d.text((pad, 2), f"os_icon célula {cel} — faixa do rótulo ×{esc} (grade = 1 px; magenta = topo das maiúsculas do JP, "
           "ciano = base) + ícone 1:1 e 2×", fill=(255, 255, 0), font=fonte(12))
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida)
    print(saida, folha.size)


if __name__ == "__main__":
    main()
