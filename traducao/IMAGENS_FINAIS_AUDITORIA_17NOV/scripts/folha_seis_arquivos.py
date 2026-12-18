#!/usr/bin/env python3
"""FOLHA CONJUNTA (22/11) — os 6 arquivos de localização nova + os 2 destinos internos reaproveitados: JP · EN · PT em 1× (nativo) e ampliado.
Só leitura. build/venv/bin/python folha_seis_arquivos.py
"""
import sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")
IC = OUT / "candidatas/_ICONES_SISTEMA"; DI = OUT / "candidatas/_DISCO"
p = lambda h: PX / f"{h}.png"
ITENS = [
    ("1. D1 sg_title_disc — 'Disc 1' → 'Disco 1' · V1 (Liberation Sans Bold, corpo 10,6 ≈ −20 %; DECISÃO: 'Disco' não cabe no corpo original)",
     p("effe957c78e6593e7f87c510bfc090a9"), p("effe957c78e6593e7f87c510bfc090a9"), DI / "D1_sg_title_disc_V1_fonte_corpo10.6.png", (0, 0, 50, 42), 8),
    ("2. D2 sg_title_disc — 'Disc 2' → 'Disco 2' · V1 (idem)", p("5bd479f6d830dd65efbd3ae0388fcce4"), p("5bd479f6d830dd65efbd3ae0388fcce4"),
     DI / "D2_sg_title_disc_V1_fonte_corpo10.6.png", (0, 0, 50, 42), 8),
    ("3. D1 first.dat save/ICON0 — セーブデータ → DADOS DE SALVAMENTO (letras aprovadas do ICON0; V e M montados com traços aprovados)",
     p("b8c4e6396f12217237e0f3f902fb1fb8"), p("66545a7b6888722fa56c0057fbaf2cdf"), IC / "D1_save_ICON0_DADOS_DE_SALVAMENTO_candidata_22nov.png", (0, 58, 144, 80), 6),
    ("4. D2 /PSP_GAME/INSDIR/ICON0 — インストールデータ (o EN pôs SAVE DATA) → DADOS DE INSTALAÇÃO (legenda aprovada inteira, cor do D2)",
     p("4435481647245a4cc554642b91453ee9"), p("317caaae1bd8b9e6649b08b07be69887"), IC / "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO_candidata_22nov.png", (0, 58, 144, 80), 6),
    ("5. D2 first.dat save/ICON0 — セーブデータ → DADOS DE SALVAMENTO (cor do D2)", p("6f70cb0b8099f42e86cbacfe03381bae"), p("6f70cb0b8099f42e86cbacfe03381bae"),
     IC / "D2_save_ICON0_DADOS_DE_SALVAMENTO_candidata_22nov.png", (0, 58, 144, 80), 6),
    ("6. D2 first.dat save/ICON1 — インストールデータ (JP = INSDIR/ICON0 do D2 byte a byte) → MESMA candidata do item 4", p("4435481647245a4cc554642b91453ee9"),
     p("4435481647245a4cc554642b91453ee9"), IC / "D2_INSDIR_ICON0_DADOS_DE_INSTALACAO_candidata_22nov.png", (0, 58, 144, 80), 6),
    ("destino interno D1 first.dat save/ICON1 — JP = INSDIR/ICON0 do D1 byte a byte → recebe o ICON0 APROVADO, sem mudança", p("5ffe7693d7b4e632af450d8595813320"),
     p("46e538b2668264532d5bfac4197d72e7"), OUT / "candidatas/d1/ICON0.PNG", (0, 58, 144, 80), 6),
]


def cinza(im):
    b = Image.new("RGBA", im.size, (120, 120, 120, 255)); return Image.alpha_composite(b, im.convert("RGBA")).convert("RGB")


def main():
    P = [FL.rot("Os 6 arquivos de localização nova (+ destino interno reaproveitado) — JP · EN · PT candidata (nada aprovado) — 1× nativo e ampliado", 2800, FL.FB, 22)]
    for t, jp, en, pt, box, e in ITENS:
        J, E, T = (cinza(Image.open(x)) for x in (jp, en, pt))
        P.append(FL.rot(t, 2800, FL.FB, 16))
        P.append(FL.lado([FL.pilha([FL.rot(n + " 1×", 160), im], 0) for n, im in (("JP", J), ("EN", E), ("PT", T))] +
                         [FL.pilha([FL.rot(f"{n} {e}×", 300), im.crop(box).resize(((box[2] - box[0]) * e, (box[3] - box[1]) * e), Image.NEAREST)], 0) for n, im in (("JP", J), ("EN", E), ("PT", T))], 14))
    o = OUT / "folhas/SEIS_ARQUIVOS_localizacao_nova_22nov.png"; FL.pilha(P, 8).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
