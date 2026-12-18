#!/usr/bin/env python3
"""Folhas do NÃO D (30/11): NO original × NÃO C × NÃO D × SIM V4 aprovado, em 1×, 6×, 12×, 24×; uma folha por tamanho (≤ 8000 px). Recusa sobrescrever."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import folhas_simnao_v3_30nov as FV  # noqa: E402

V3 = FV.V3; B = FV.B
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)
NOTAS = ["D = mesmo desenho da C, com acabamento refeito: faixa limpa de todo vestigio do EN; lettering desenhado de uma vez (antisserrilhado uniforme,",
         "sem remendos); til com traco 3,2 px (vao til-A 0,4 -> 1,0 px; 2 px ate a parte transparente; nada sobre a borda). 64x48 desenhado na propria escala",
         "(esqueleto x 0,375), nao remendado sobre o pequeno do EN. Letras pintadas so na faixa (alfa = EN). SIM V4 = referencia (nao alterado)."]


def main():
    ab = Image.open
    for tipo, dim in (("ornament", "128x128"), ("main", "64x48")):
        cols = [("NO (EN original)", ab(B / f"en/image_{tipo}__ORN101.gim.png")), ("NAO C", ab(V3 / f"ORN101_{tipo}_NAO_C.png")),
                ("NAO D (nova)", ab(V3 / f"ORN101_{tipo}_NAO_D.png")), ("SIM V4 (aprovado)", ab(V3 / f"ORN100_{tipo}_SIM_v4_M_perna.png"))]
        linhas = [(f"{dim} - {r}", [(c, FV.ampliar(im, k, cx)) for c, im in cols]) for r, k, cx in
                  (("1x", 1, None), ("6x", 6, None), ("12x", 12, None), ("24x" + (" (lettering)" if tipo == "ornament" else ""), 24, FV.CORTE[tipo]))]
        W = max(sum(max(i.width, 320) + 24 for _, i in l) for _, l in linhas) + 20
        H = 60 + 26 * len(NOTAS) + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
        can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
        d.text((10, y), f"ORN101 NAO ({dim}) — NO original x NAO C x NAO D x SIM V4", font=FB, fill="black"); y += 42
        for t in NOTAS: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
        for rot, l in linhas:
            d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 320) + 24
            y += max(i.height for _, i in l) + 40
        assert max(can.size) <= 8000, can.size
        out = FV.OUT / f"NAO_D_{dim}_30nov.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
