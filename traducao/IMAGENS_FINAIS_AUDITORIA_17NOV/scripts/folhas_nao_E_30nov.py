#!/usr/bin/env python3
"""Folhas do NÃO E (30/11): NO original × NÃO D × NÃO E em 1×, 6×, 12×, 24× + zoom do til (D × E) + mapa (vermelho = resíduos removidos; azul = pixels do til).
Uma folha por tamanho (≤ 8000 px). Recusa sobrescrever."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import folhas_simnao_v3_30nov as FV  # noqa: E402

V3 = FV.V3; B = FV.B
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)


def mapa(tipo, k, caixa):
    g = FV.ampliar(Image.open(V3 / f"ORN101_{tipo}_NAO_E.png"), k, caixa); d = ImageDraw.Draw(g); x0, y0 = caixa[0], caixa[1]
    for nm, cor in (("til", (0, 90, 255)), ("residuos", (255, 0, 0))):
        m = np.load(V3 / f"mapa_E_{nm}_{tipo}.npy")
        for y, x in zip(*np.where(m)):
            if caixa[0] <= x < caixa[2] and caixa[1] <= y < caixa[3]:
                d.rectangle(((x - x0) * k + 1, (y - y0) * k + 1, (x - x0 + 1) * k - 2, (y - y0 + 1) * k - 2), outline=cor, width=max(2, k // 6))
    return g


def main():
    ab = Image.open
    for tipo, dim, ztil, zmap in (("ornament", "128x128", (56, 34, 84, 50), (50, 34, 96, 72)), ("main", "64x48", (18, 12, 32, 20), (10, 11, 40, 30))):
        cols = [("NO (EN original)", ab(B / f"en/image_{tipo}__ORN101.gim.png")), ("NAO D", ab(V3 / f"ORN101_{tipo}_NAO_D.png")), ("NAO E (final)", ab(V3 / f"ORN101_{tipo}_NAO_E.png"))]
        linhas = [(f"{dim} - {r}", [(c, FV.ampliar(im, k, cx)) for c, im in cols]) for r, k, cx in
                  (("1x", 1, None), ("6x", 6, None), ("12x", 12, None), ("24x" + (" (lettering)" if tipo == "ornament" else ""), 24, FV.CORTE[tipo]))]
        kz = 32 if tipo == "ornament" else 48
        linhas.append((f"ZOOM DO TIL {kz}x", [("til - NAO D", FV.ampliar(cols[1][1], kz, ztil)), ("til - NAO E", FV.ampliar(cols[2][1], kz, ztil))]))
        km = 16 if tipo == "ornament" else 28
        linhas.append((f"MAPA {km}x — vermelho = residuos removidos (borda da faixa restaurada); azul = pixels alterados no til", [("NAO E com marcas", mapa(tipo, km, zmap))]))
        notas = ["E = D com: til mais leve (traco 3,2 -> 2,9 px no 128; 2,6 na escala do 128 no 64x48), mesma curva e posicao; vao til-A 1,24 px (128);",
                 "pixels brancos sobre a borda semitransparente da faixa (base do O no 128; til no 64x48) restaurados a arte original. N, O e A: 0 outros pixels alterados."]
        W = max(sum(max(i.width, 320) + 24 for _, i in l) for _, l in linhas) + 20
        H = 60 + 26 * len(notas) + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
        can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
        d.text((10, y), f"ORN101 NAO ({dim}) — NO original x NAO D x NAO E", font=FB, fill="black"); y += 42
        for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
        for rot, l in linhas:
            d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 320) + 24
            y += max(i.height for _, i in l) + 40
        assert max(can.size) <= 8000, can.size
        out = FV.OUT / f"NAO_E_{dim}_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
