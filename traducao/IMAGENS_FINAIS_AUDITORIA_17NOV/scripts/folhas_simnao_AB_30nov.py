#!/usr/bin/env python3
"""Folhas separadas (30/11): 1) YES × SIM V4;  2) NO × Figma × NÃO A (Figma) × NÃO B (bloco no centro do NO).
128×128 e 64×48 em 1×, 6×, 12×, 24× (no 128, 24× = recorte do lettering). Cada folha ≤ 8000 px; se passar, divide por tamanho. Recusa sobrescrever."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import folhas_simnao_v3_30nov as FV  # noqa: E402

V3 = FV.V3; B = FV.B
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)


def montar(titulo, notas, cols_por_tipo, tipos):
    linhas = []
    for tipo, dim in tipos:
        for rot, k, cx in (("1x", 1, None), ("6x", 6, None), ("12x", 12, None), ("24x" + (" (lettering, x 22-100, y 36-82)" if tipo == "ornament" else ""), 24, FV.CORTE[tipo])):
            linhas.append((f"{dim} - {rot}", [(c, FV.ampliar(im, k, cx)) for c, im in cols_por_tipo[tipo]]))
    W = max(sum(max(i.width, 320) + 24 for _, i in l) for _, l in linhas) + 20
    H = 60 + 26 * len(notas) + sum(max(i.height for _, i in l) + 66 for _, l in linhas)
    can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
    d.text((10, y), titulo, font=FB, fill="black"); y += 42
    for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
    for rot, l in linhas:
        d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
        for c, im in l:
            d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 320) + 24
        y += max(i.height for _, i in l) + 40
    return can


def salvar(nome, titulo, notas, cols):
    T = (("ornament", "128x128"), ("main", "64x48"))
    can = montar(titulo, notas, cols, T)
    if max(can.size) <= 8000:
        out = FV.OUT / f"{nome}.png"; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size); return
    for t in T:
        c = montar(titulo + f" ({t[1]})", notas, cols, (t,)); assert max(c.size) <= 8000, c.size
        out = FV.OUT / f"{nome}_{t[1]}.png"; assert not out.exists(), out; c.save(out); out.chmod(0o444); print(out, c.size)


def main():
    ab = Image.open
    salvar("FOLHA1_YES_SIMv4_30nov", "1. ORN100 - YES original x SIM V4", ["SIM V4 preservado exatamente (I -2 px centralizado; perna direita do M aberta)."],
           {t: [("YES (EN original)", ab(B / f"en/image_{t}__ORN100.gim.png")), ("SIM V4", ab(V3 / f"ORN100_{t}_SIM_v4_M_perna.png"))] for t in ("ornament", "main")})
    salvar("FOLHA2_NO_Figma_NAO_A_B_30nov", "2. ORN101 - NO original x Figma x NAO A x NAO B",
           ["A = fiel ao Figma (centro 65,5 x 56,5). B = o MESMO lettering deslocado em bloco (-3, +2) para o centro do NO (63,0 x 59,0) -> 62,5 x 58,5;",
            "glifos, til, proporcoes, espacamento e traco identicos. Til ate a parte transparente da faixa: A 0 px -> B 1 px; sobre a borda semitransparente:",
            "A 17,1 -> B 1,1. Em troca, pe direito do A e base do O chegam a 1,0-1,4 px da borda de baixo (16 px abaixo da margem do EN 2/3; A: 0)."],
           {t: [("NO (EN original)", ab(B / f"en/image_{t}__ORN101.gim.png")), ("Figma (captura)", FV.figma("NAO", t)),
                ("NAO A (Figma)", ab(V3 / f"ORN101_{t}_NAO_figma.png")), ("NAO B (centro do NO)", ab(V3 / f"ORN101_{t}_NAO_B_centro_NO.png"))] for t in ("ornament", "main")})


if __name__ == "__main__":
    main()
