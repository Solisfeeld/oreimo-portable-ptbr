#!/usr/bin/env python3
"""Folha consolidada (30/11): YES × SIM V4 (perna do M corrigida)  |  NO × Figma (captura) × NÃO atual (Figma).
128×128 e 64×48 em 1×, 6×, 12×, 24× (no 128, 24× = recorte do lettering). Sem candidata corrigida do NÃO: a conferência não achou diferença
visualmente comprovada (o til do Figma também assenta na borda da faixa; N, Ã, O, espaçamento e centro = os da captura). Recusa sobrescrever."""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import folhas_simnao_v3_30nov as FV  # noqa: E402

V3 = FV.V3; B = FV.B; OUT = FV.OUT / "SIMNAO_CONSOLIDADA_SIMv4_NAOfigma_30nov.png"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)


def grupo(cols_por_tipo):
    linhas = []
    for tipo, dim in (("ornament", "128x128"), ("main", "64x48")):
        for rot, k, cx in (("1x", 1, None), ("6x", 6, None), ("12x", 12, None), ("24x" + (" (lettering)" if tipo == "ornament" else ""), 24, FV.CORTE[tipo])):
            linhas.append((f"{dim} - {rot}", [(c, FV.ampliar(im, k, cx)) for c, im in cols_por_tipo[tipo]]))
    return linhas


def main():
    ab = Image.open
    G1 = grupo({t: [("YES (EN original)", ab(B / f"en/image_{t}__ORN100.gim.png")), ("SIM V4 (perna do M corrigida)", ab(V3 / f"ORN100_{t}_SIM_v4_M_perna.png"))]
                for t in ("ornament", "main")})
    G2 = grupo({t: [("NO (EN original)", ab(B / f"en/image_{t}__ORN101.gim.png")), ("Figma (captura)", FV.figma("NAO", t)),
                    ("NAO atual (desenho do Figma)", ab(V3 / f"ORN101_{t}_NAO_figma.png"))] for t in ("ornament", "main")})
    blocos = [("1. ORN100 — YES original x SIM V4", G1), ("2. ORN101 — NO original x Figma x NAO atual (sem candidata corrigida: nenhuma diferenca comprovada)", G2)]
    W = max(sum(max(i.width, 300) + 24 for _, i in l) for _, g in blocos for _, l in g) + 20
    H = 40 + sum(60 + sum(max(i.height for _, i in l) + 66 for _, l in g) for _, g in blocos)
    can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
    for tit, g in blocos:
        d.text((10, y), tit, font=FB, fill="black"); y += 50
        for rot, l in g:
            d.text((10, y), rot, font=F, fill=(150, 0, 0)); y += 26; x = 10
            for c, im in l:
                d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += max(im.width, 300) + 24
            y += max(i.height for _, i in l) + 40
        y += 20
    assert not OUT.exists(), OUT; can.save(OUT); OUT.chmod(0o444); print(OUT, can.size)


if __name__ == "__main__":
    main()
