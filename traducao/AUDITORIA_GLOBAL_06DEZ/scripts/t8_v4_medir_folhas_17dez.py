#!/usr/bin/env python3
"""T-8 (17/12/2026) — v4 (refinamento de 14 páginas): medidas reais, regressão e folhas ANTES (v3) × DEPOIS (v4).
Mesmos critérios de t8_medir_v3_17dez.py (tinta = |captura − SEM TEXTO| > 48; figura x 296–423, y 40–167; rodapé y ≥ 244).
* 14 páginas alteradas (REFINAMENTO_V4_17DEZ.tsv): tinta na figura, faixas no rodapé, x máx ao lado da figura (≤ 294), última tinta
  (≤ 243), rodapé y 244–253 × ANTES, x máx do título (≤ 292);
* páginas NÃO alteradas das mesmas entradas: captura v4 × captura v3 (s25/s26) na área da página — esperado 0 (salvo o piscar do fundo).
Capturas v4: s29 (D1) e s30 (D2). Saídas em T8_REFINAMENTO_V4_17DEZ/: MEDIDAS_V4.tsv, REGRESSAO_PAGINAS_IGUAIS_V4.tsv,
conferencia/PAR_D<d>_No<NN>_p<k>.png (2× sem interpolação, PNG sem perda).
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import t8_medir_dicas_17dez as M  # noqa: E402
import t8_medir_v3_17dez as V3  # noqa: E402

ROOT, V = V3.ROOT, V3.V
SAI = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_REFINAMENTO_V4_17DEZ"
V4 = {1: V / "s29_D1_v4_refinamento_sw1x/capturas", 2: V / "s30_D2_v4_refinamento_sw1x/capturas"}
FONTE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)


def main():
    mat = json.load(open(V3.SAI / "MATERIAL_REVISAO.json", encoding="utf-8"))
    alt = {(int(r["disco"]), r["token"]) for r in csv.DictReader(open(SAI / "REFINAMENTO_V4_17DEZ.tsv", encoding="utf-8"), delimiter="\t")}
    assert len(alt) == 14
    med, reg = [], []
    (SAI / "conferencia").mkdir(exist_ok=True)
    for e in mat:
        d, no = e["disco"], e["no"]
        if not any((d, str(p["token"])) in alt for p in e["paginas"]):
            continue
        for k, p in enumerate(e["paginas"], 1):
            nome = f"D{d}_No{no:02d}_p{k}"
            c4, c3 = V4[d] / f"V4_{nome}_a.png", V3.cap3(d, no, nome)
            if (d, str(p["token"])) in alt:
                r = M.medir(M.mascara(c4, V3.SEM[d] / f"SEMTEXTO_{nome}_a.png"))
                fx = r["faixas"]
                tit = [f for f in fx if f[0] < 100 and f[0] < (fx[0][0] + 40)][:2 if d == 1 and no in (6, 8, 18, 46, 64) else 1]
                lado = [f for f in fx if f not in tit and f[0] < 168]
                a, b = V3.img(c4)[244:254], V3.img(V3.SEM[d] / f"ANTES_{nome}_a.png")[244:254]
                m = [nome, p["token"], r["icone"], r["rodape"], max((f[2] for f in lado), default=0), max(f[1] for f in fx),
                     int((np.abs(a - b).max(axis=2) > M.LIMIAR).sum()), max(f[2] for f in tit), len(fx), fx]
                med.append(m)
                f = Image.new("RGB", (1940, 600), "white")
                dr = ImageDraw.Draw(f)
                dr.text((10, 8), f"{nome} (token {p['token']}) — ANTES = v3 (44 alterações aprovadas em 17/12)", fill="black", font=FONTE)
                dr.text((980, 8), f"DEPOIS = v4 (refinamento) — figura {m[2]} px, rodapé {m[3]}, x máx {m[4]}, última tinta y {m[5]}",
                        fill="black", font=FONTE)
                dr.text((10, 32), "captura real do PPSSPP, software 1×, ampliada 2× sem interpolação", fill="gray", font=FONTE)
                f.paste(Image.open(c3).convert("RGB").resize((960, 544), Image.NEAREST), (10, 54))
                f.paste(Image.open(c4).convert("RGB").resize((960, 544), Image.NEAREST), (980, 54))
                f.save(SAI / "conferencia" / f"PAR_{nome}.png")
            else:
                dif = int((np.abs(V3.img(c4)[30:244, 40:440] - V3.img(c3)[30:244, 40:440]).max(axis=2) > M.LIMIAR).sum())
                reg.append([nome, p["token"], str(c3.relative_to(ROOT)), dif])
    with open(SAI / "MEDIDAS_V4.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pagina", "token", "tinta_na_figura_px", "faixas_no_rodape", "x_max_ao_lado_da_figura", "ultima_tinta_y",
                    "y244_253_dif_vs_ANTES_px", "x_max_titulo", "n_faixas", "faixas_y0_y1_xmax"])
        w.writerows(med)
    with open(SAI / "REGRESSAO_PAGINAS_IGUAIS_V4.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pagina", "token", "referencia_v3", "dif_px_area_da_pagina"])
        w.writerows(reg)
    ruins = [m for m in med if m[2] or m[3] or m[4] > 294 or m[5] > 243 or m[6] or m[7] > 292]
    print(json.dumps({"medidas": len(med), "pares": len(med), "fora_do_padrao": [m[:8] for m in ruins],
                      "x_max_lado": max(m[4] for m in med), "ultima_tinta_max": max(m[5] for m in med),
                      "titulo_x_max": max(m[7] for m in med), "faixas_por_pagina": {m[0]: m[8] for m in med},
                      "regressao_paginas": len(reg), "regressao_dif": [r for r in reg if r[3]]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
