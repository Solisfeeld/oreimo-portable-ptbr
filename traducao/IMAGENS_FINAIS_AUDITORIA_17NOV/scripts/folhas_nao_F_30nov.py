#!/usr/bin/env python3
"""Folhas do NÃO F (30/11): NÃO D × NÃO F em 1×, 12×, 24× + zoom no O e no til com os pixels alterados marcados
(vermelho = pixel solto removido; azul = fundo recomposto sob o til). Uma folha por tamanho (≤ 8000 px). Recusa sobrescrever."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import folhas_simnao_v3_30nov as FV  # noqa: E402

V3 = FV.V3
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)


def marcar(im, k, caixa, mapas):
    g = FV.ampliar(im, k, caixa); d = ImageDraw.Draw(g); x0, y0 = caixa[0], caixa[1]
    for m, cor in zip(mapas, ((255, 0, 0), (0, 90, 255))):
        for y, x in zip(*np.where(m)):
            if caixa[0] <= x < caixa[2] and caixa[1] <= y < caixa[3]:
                d.rectangle(((x - x0) * k + 1, (y - y0) * k + 1, (x - x0 + 1) * k - 2, (y - y0 + 1) * k - 2), outline=cor, width=max(2, k // 6))
    return g


def main():
    for tipo, dim, zoom, kz in (("ornament", "128x128", (54, 32, 102, 52), 32), ("main", "64x48", (16, 9, 42, 21), 48)):
        Dm = Image.open(V3 / f"ORN101_{tipo}_NAO_D.png"); Fm = Image.open(V3 / f"ORN101_{tipo}_NAO_F.png"); mp = np.load(V3 / f"mapa_F_{tipo}.npy")
        linhas = [(f"{dim} - {r}", [("NAO D", FV.ampliar(Dm, k, None)), ("NAO F (final)", marcar(Fm, k, (0, 0) + Fm.size, mp) if k >= 12 else FV.ampliar(Fm, k, None))])
                  for r, k in (("1x", 1), ("12x", 12), ("24x", 24))]
        linhas.append((f"ZOOM {kz}x — acima do O e do til (vermelho = pixel solto removido; azul = fundo recomposto sob o til)",
                       [("NAO D", FV.ampliar(Dm, kz, zoom)), ("NAO F", marcar(Fm, kz, zoom, mp))]))
        notas = ["F = D com retoque ultralocal: restos do 'O' do EN na borda de cima da faixa (parte semitransparente) removidos acima do O e do til.",
                 f"Pixels alterados: {int(mp.any(0).sum())}; resto da imagem identico a D; nenhum pixel solto restante na regiao."]
        W = max(sum(max(i.width, 320) + 24 for _, i in l) for _, l in linhas) + 20
        H = 60 + 26 * len(notas) + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
        can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
        d.text((10, y), f"ORN101 NAO ({dim}) — NAO D x NAO F", font=FB, fill="black"); y += 42
        for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
        for rot, l in linhas:
            d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 320) + 24
            y += max(i.height for _, i in l) + 40
        assert max(can.size) <= 8000, can.size
        out = FV.OUT / f"NAO_F_{dim}_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
