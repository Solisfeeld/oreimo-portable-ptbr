#!/usr/bin/env python3
"""T-8 (17/12/2026) — folhas de conferência da revisão linguística (v3): só as páginas ALTERADAS (e a página do título alterado).
Cada par: ANTES = captura real da v2 (aprovada visualmente) × DEPOIS = captura real da v3, software 1×, ampliadas 2× sem interpolação.
Saída: T8_REVISAO_LINGUISTICA_17DEZ/conferencia/PAR_D<d>_No<NN>_p<k>.png (PNG, sem perda).
"""
import csv
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import t8_medir_v3_17dez as V  # noqa: E402

FONTE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
OUT = V.SAI / "conferencia"


def main():
    OUT.mkdir(exist_ok=True)
    med = {r["pagina"]: r for r in csv.DictReader(open(V.SAI / "MEDIDAS_V3.tsv", encoding="utf-8"), delimiter="\t")}
    n = 0
    for nome, r in med.items():
        d, no, pg = int(nome[1]), int(nome[5:7]), int(nome.split("_p")[1])
        a = Image.open(V.v2(d, no, pg)).convert("RGB").resize((960, 544), Image.NEAREST)
        b = Image.open(V.cap3(d, no, nome)).convert("RGB").resize((960, 544), Image.NEAREST)
        f = Image.new("RGB", (1940, 600), "white")
        dr = ImageDraw.Draw(f)
        dr.text((10, 8), f"{nome} (token {r['token']}, {r['alteracao']}) — ANTES = v2 (aprovada visualmente em 17/12)", fill="black",
                font=FONTE)
        dr.text((980, 8), f"DEPOIS = v3 (revisão linguística) — figura {r['tinta_na_figura_px']} px, rodapé {r['faixas_no_rodape']}, "
                f"x máx {r['x_max_ao_lado_da_figura']}, título x máx {r['x_max_titulo']}", fill="black", font=FONTE)
        dr.text((10, 32), "captura real do PPSSPP, software 1×, ampliada 2× sem interpolação", fill="gray", font=FONTE)
        f.paste(a, (10, 54))
        f.paste(b, (980, 54))
        f.save(OUT / f"PAR_{nome}.png")
        n += 1
    print(json.dumps({"pares": n, "pasta": str(OUT.relative_to(V.ROOT))}))


if __name__ == "__main__":
    main()
