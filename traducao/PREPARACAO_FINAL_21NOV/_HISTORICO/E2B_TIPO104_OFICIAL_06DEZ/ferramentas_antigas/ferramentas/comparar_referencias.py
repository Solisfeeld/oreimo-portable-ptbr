#!/usr/bin/env python3
"""Folhas JP | referência do Mike | ISO dos ícones que ele desenhou como referência (Kuroneko/Irmã, "Irmão mais velho,
não é?", KYOTO vertical). O PT é lido da ISO de entrega; os painéis de referência estão em traducao/disco1/sistema/ref_mike/
(recortados das folhas em que ele aprovou a direção, na mesma escala).

    build/venv/bin/python ferramentas/comparar_referencias.py <dir_saida>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import folha_svg as fs  # noqa: E402
import imagens_texto as it  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "traducao" / "disco1" / "sistema" / "ref_mike"
FUNDO = (40, 40, 40, 255)


def amplia(im, z, fundo, recorte=None):
    b = Image.new("RGBA", im.size, fundo + (255,))
    b.alpha_composite(im.convert("RGBA"))
    if recorte:
        b = b.crop(recorte)
    return b.resize((b.width * z, b.height * z), Image.NEAREST)


def guias(im, ys, y0, z):
    d = ImageDraw.Draw(im)
    for y in ys:
        d.line([(0, (y - y0) * z), (im.width, (y - y0) * z)], fill=(0, 190, 255, 255))
    return im


def folha(paineis, lateral, titulo):
    """paineis: [(rótulo, imagem)] lado a lado; lateral: [(rótulo, imagem)] empilhados à direita"""
    W = sum(p.width + 10 for _, p in paineis) + max(p.width for _, p in lateral) + 10
    H = 20 + max(max(p.height for _, p in paineis), sum(p.height + 18 for _, p in lateral))
    sh = Image.new("RGBA", (W, H + 20), FUNDO)
    d = ImageDraw.Draw(sh)
    d.text((4, 2), titulo, fill=(255, 216, 74, 255), font=fs._fonte_png(13))
    x = 0
    for rot, p in paineis:
        d.text((x + 4, 20), rot, fill=(255, 255, 0, 255), font=fs._fonte_png(11))
        sh.alpha_composite(p, (x, 36))
        x += p.width + 10
    y = 36
    for rot, p in lateral:
        d.text((x + 4, y - 16 if y > 36 else 20), rot, fill=(255, 255, 0, 255), font=fs._fonte_png(11))
        sh.alpha_composite(p, (x, y))
        y += p.height + 18
    return sh


def main():
    saida = Path(sys.argv[1])
    iso = ROOT / "entrega" / "Oreimo_Disco1_PTBR.iso"
    pt = fs.da_iso(iso)
    cab = f"PT lido da ISO de entrega ({iso.name})"
    ref = lambda n: Image.open(REF / n).convert("RGBA")
    jp = lambda n: it.jp(n)
    # Kuroneko / Irmã — 4×, cinza 110 (escala da folha do Frame_2)
    folha([("JP", amplia(jp("image_ornament@ORN37.gim"), 4, (110,) * 3)),
           ("Figma Frame_2 (Mike) reduzido a 128", ref("ref_kuroneko_figma_frame2_x4_cinza110.png")),
           ("ISO", amplia(pt["image_ornament/ORN37.gim"], 4, (110,) * 3))],
          [("ISO pequeno (ORN36) 2×", amplia(pt["image_main/ORN36.gim"], 2, (110,) * 3)),
           ("ISO cut-in (CUT_ORN37) 2×", amplia(pt["image_cutin/CUT_ORN37.gim"], 2, (110,) * 3))],
          "Kuroneko / Irmã — " + cab).save(saida / "kuroneko_figma_x_pt.png")
    # "Irmão mais velho, não é?" — 3×, cinza 60
    folha([("JP", amplia(jp("image_ornament@ORN22.gim"), 3, (60,) * 3)),
           ("referência do Mike (29)", ref("ref_orn22_irmao_29_x3_cinza60.png")),
           ("ISO", amplia(pt["image_ornament/ORN22.gim"], 3, (60,) * 3))],
          [("ISO pequeno (ORN21) 2×", amplia(pt["image_main/ORN21.gim"], 2, (60,) * 3)),
           ("ISO cut-in (CUT_ORN22) 2×", amplia(pt["image_cutin/CUT_ORN22.gim"], 2, (60,) * 3))],
          "\"Irmão mais velho, não é?\" — " + cab).save(saida / "orn22_jp_ref_pt.png")
    # KYOTO vertical — recorte (76,64)–(118,128) a 7×, cinza 110, guias no topo/base do 「京都」 (y 80 e 118)
    rec = (76, 64, 118, 128)
    folha([("JP (guias: topo/base do kanji)", guias(amplia(jp("image_ornament@ORN19.gim"), 7, (110,) * 3, rec), (80, 118), 64, 7)),
           ("referência do Mike (26)", ref("ref_kyoto_vertical_26_x7_recorte76_64.png")),
           ("ISO (mesmas guias)", guias(amplia(pt["image_ornament/ORN19.gim"], 7, (110,) * 3, rec), (80, 118), 64, 7))],
          [("ISO ícone inteiro 1×", amplia(pt["image_ornament/ORN19.gim"], 1, (110,) * 3)),
           ("ISO pequeno (ORN18) 2×", amplia(pt["image_main/ORN18.gim"], 2, (110,) * 3)),
           ("ISO cut-in (CUT_ORN19) 1×", amplia(pt["image_cutin/CUT_ORN19.gim"], 1, (110,) * 3))],
          "KYOTO vertical — " + cab).save(saida / "kyoto_vertical.png")
    # pares simples JP | ISO (sem referência do Mike)
    folha([("JP 3×", amplia(jp("image_ornament@ORN08.gim"), 3, (60,) * 3)), ("ISO 3×", amplia(pt["image_ornament/ORN08.gim"], 3, (60,) * 3))],
          [("ISO pequeno (ORN07) 2×", amplia(pt["image_main/ORN07.gim"], 2, (60,) * 3)),
           ("ISO cut-in (CUT_ORN08) 2×", amplia(pt["image_cutin/CUT_ORN08.gim"], 2, (60,) * 3))],
          "VITÓRIA UP! — " + cab).save(saida / "vitoria_ORN08_jp_pt.png")
    for nome, rot in (("sg_hint_good", "BOA!! (Good!!)"), ("sg_hint_bad", "RUIM! (BAD!)")):
        folha([("JP 1:1", amplia(jp(f"{nome}.gim"), 1, (60,) * 3)), ("ISO 1:1", amplia(pt[f"image_main/{nome}.gim"], 1, (60,) * 3)),
               ("JP 6×", amplia(jp(f"{nome}.gim"), 6, (60,) * 3)), ("ISO 6×", amplia(pt[f"image_main/{nome}.gim"], 6, (60,) * 3))],
              [("", Image.new("RGBA", (1, 1), FUNDO))],
              rot + " — tradução PROVISÓRIA (ver STATUS) — " + cab).save(saida / f"{'boa' if 'good' in nome else 'ruim'}_{nome}_jp_pt.png")
    print("ok ->", saida)


if __name__ == "__main__":
    main()
