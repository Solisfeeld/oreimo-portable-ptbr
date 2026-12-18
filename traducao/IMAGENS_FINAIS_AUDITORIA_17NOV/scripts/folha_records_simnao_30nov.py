#!/usr/bin/env python3
"""Folha (30/11): Records ORN100 (SIM) e ORN101 (NÃO) do D2 — JP | EN | PT do ícone grande (128×128), do pequeno (64×48) e do cut-in (CUT_ORN, 128×128),
em 3× e 6×. PT: SIM V4 e NÃO F (APROVADOS) e os cut-ins novos com o 'Pegou!' definitivo (aguardam avaliação). Recusa sobrescrever."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path("/home/mike/Documentos/Oreimo"); IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"; B = R / "build/imagens/disco2"
V3 = IF / "candidatas/d2/simnao_v3_30nov"; CUT = R / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/simnao_cutins_c_30nov/u_miolo/e_olho/simetrico/final/D2"
FINAL = "--final" in sys.argv   # composição definitiva: ORN101 pequeno = NÃO I
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 28)
PT = {100: {"ornament": V3 / "ORN100_ornament_SIM_v4_M_perna.png", "main": V3 / "ORN100_main_SIM_v4_M_perna.png", "cutin": CUT / "CUT_ORN100.png"},
      101: {"ornament": V3 / "ORN101_ornament_NAO_F.png", "main": V3 / ("ORN101_main_NAO_I_til.png" if FINAL else "ORN101_main_NAO_F.png"), "cutin": CUT / "CUT_ORN101.png"}}


def amp(p, k):
    im = Image.open(p).convert("RGBA"); g = im.resize((im.width * k, im.height * k), Image.NEAREST)
    y, x = np.mgrid[0:g.height, 0:g.width]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(g); return bg.convert("RGB")


def main():
    blocos = []
    for k, txt in ((100, "SIM"), (101, "NAO")):
        for esc in (3, 6):
            linha = []
            for tipo, jn, rot in (("ornament", f"image_ornament__ORN{k}.gim.png", "icone 128x128"), ("main", f"image_main__ORN{k}.gim.png", "pequeno 64x48"),
                                  ("cutin", f"image_cutin__CUT_ORN{k}.gim.png", "cut-in 128x128")):
                for lg, p in (("JP", B / f"jp/{jn}"), ("EN", B / f"en/{jn}"), ("PT", PT[k][tipo])):
                    linha.append((f"{rot} - {lg}", amp(p, esc)))
            blocos.append((f"ORN{k} ({txt}) - {esc}x", linha))
    notas = [("PT (composicao definitiva): ORN100 grande e pequeno = SIM V4; ORN101 grande = NAO F; ORN101 pequeno = NAO I (APROVADOS em 30/11)." if FINAL else "PT: icone grande e pequeno = SIM V4 e NAO F (APROVADOS em 30/11).")+" Cut-ins = icone grande aprovado + 'Pegou!' definitivo do lote final (22NOV_l), mesmas camadas,",
             "posicao e retoques ('u', olho do 'e', topo simetrico; tons do GET!); na copia do icone dentro do cut-in, cores praticamente iguais (<= 3 niveis) unificadas para",
             "o degrade do 'Pegou!' sem faixas. Cut-ins AGUARDAM avaliacao (nao aprovados, nao integrados)."]
    W = max(sum(i.width + 20 for _, i in l) for _, l in blocos) + 20; H = 60 + 26 * len(notas) + sum(max(i.height for _, i in l) + 70 for _, l in blocos)
    can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can); y = 10
    d.text((10, y), "Records D2 ORN100 (SIM) e ORN101 (NAO) — JP | EN | PT: icone, pequeno e cut-in", font=FB, fill="black"); y += 42
    for t in notas: d.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
    for rot, l in blocos:
        d.text((10, y), rot, font=FB, fill=(150, 0, 0)); y += 34; x = 10
        for c, im in l:
            d.text((x, y), c, font=F, fill="black"); can.paste(im, (x, y + 24)); x += im.width + 20
        y += max(i.height for _, i in l) + 36
    assert max(can.size) <= 8000, can.size
    out = IF / ("folhas/RECORDS_SIMNAO_JP_EN_PT_final_30nov.png" if FINAL else "folhas/RECORDS_SIMNAO_JP_EN_PT_30nov.png"); assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


if __name__ == "__main__":
    main()
