#!/usr/bin/env python3
"""Folha de avaliação dos selos 'Disco' V5b (29/11; só comparação, nada gerado/alterado): EN original × V4 aprovada (vigente no
manifesto 22NOV_f) × V5b candidata, a 1×, 4× e 8× (vizinho mais próximo), com a caixa da tinta do 'Disc' EN (x 15–43) marcada."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
import disco_en_o as DV  # noqa: E402
from folha_icones_disco_v1u import txt, pilha, lado, rot, FB, FT  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; C = OUT / "candidatas/_DISCO"; FOLHA = OUT / "folhas/SELOS_Disco_V5b_avaliacao_29nov.png"


def fundo(im):
    b = Image.new("RGBA", im.size, (40, 40, 40, 255)); b.alpha_composite(im.convert("RGBA")); return b.convert("RGB")


def z(im, e, caixa=True):
    o = fundo(im).resize((im.width * e, im.height * e), Image.NEAREST)
    if caixa and e > 1:
        d = ImageDraw.Draw(o); d.rectangle([15 * e, 0, 44 * e - 1, 17 * e - 1], outline=(0, 220, 255), width=2)
    return o


bl = [txt(["Selos 'Disco 1/2' (sg_title_disc) — EN original × V4 APROVADA (vigente) × V5b CANDIDATA — folha de avaliação, 29/11"], FB),
      txt(["V5b: mesma construção da V4 (o 'Disc' do EN + 'o'), escala 0,805, tinta de 'Disco' dentro da caixa da tinta do 'Disc' EN (x 15–43, ciano),",
           "mesma linha de base e mesmo eixo; vão entre o pingo e a haste do 'i' aberto à mão. Motivo da reabertura: a V4 passava 1 px à esquerda",
           "e 1–2 px à direita da caixa. Nada aprovado; a V4 continua no manifesto 22NOV_f. Fundo cinza só para enxergar a transparência."])]
for d in "12":
    en = Image.fromarray(DV.textura(d)[0].astype("uint8"), "RGBA"); v4 = Image.open(C / f"D{d}_sg_title_disc_PT_APROVADA_22nov.png"); v5 = Image.open(C / f"D{d}_sg_title_disc_V5b_caixa_22nov.png")
    ims = [en, v4, v5]; nomes = ["EN original", "V4 aprovada (vigente)", "V5b candidata"]
    bl.append(txt([f"Disco {d}"], FB))
    for e in (1, 4, 8):
        bl.append(lado([txt([f"{e}×"], FT, larg=60)] + [rot(z(im, e), nomes[i]) for i, im in enumerate(ims)], 16))
f = pilha(bl, 10); f.save(FOLHA); print(FOLHA, f.size)
