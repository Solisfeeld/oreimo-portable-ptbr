#!/usr/bin/env python3
"""T-8 (17/12/2026): resumo da geometria medida nas capturas DEPOIS (MEDIDAS_REAIS_D{d}.tsv) contra o padrão aprovado.
Confere por página: título em y≈44 (2ª linha +28), 1ª linha da descrição 37–38 px abaixo da última do título (1 linha em branco),
passo das descrições múltiplo de 24, nenhuma faixa ao lado do ícone (y0 < 168) passando de x 295, última faixa ≤ y 243,
e a faixa y 244–253 do rodapé idêntica ao ANTES. Uso: <disco> <MEDIDAS.tsv> <dir_ANTES> <dir_DEPOIS>"""
import csv, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
d, tsv, da, dd = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
prob, n, maxy, maxx_lado = [], 0, 0, 0
for r in csv.DictReader(open(tsv, encoding="utf-8"), delimiter="\t"):
    n += 1
    fx = json.loads(r["depois_faixas_y0_y1_xmax"])
    # junta pedaços da mesma linha (acentos/descendentes separados por 1 px)
    lin = []
    for f in fx:
        if lin and f[0] - lin[-1][1] <= 2:
            lin[-1] = [lin[-1][0], f[1], max(lin[-1][2], f[2])]
        else:
            lin.append(f)
    tit = [l for l in lin if l[0] < 76]
    desc = [l for l in lin if l[0] >= 76]
    p = r["pagina"]
    if not tit or not desc:
        prob.append((p, "sem título ou sem descrição")); continue
    if abs(tit[0][0] - 44) > 2: prob.append((p, f"título y0 {tit[0][0]}"))
    if len(tit) == 2 and abs(tit[1][0] - tit[0][0] - 28) > 2: prob.append((p, f"passo do título {tit[1][0] - tit[0][0]}"))
    esperado = 81 + 28 * (len(tit) - 1)
    if abs(desc[0][0] - esperado) > 2: prob.append((p, f"1ª linha da descrição em {desc[0][0]} (esperado ≈{esperado})"))
    for a, b in zip(desc, desc[1:]):
        if (b[0] - a[0]) % 24 not in (0, 1, 23): prob.append((p, f"passo {b[0] - a[0]}"))
    for l in lin:
        if l[0] < 168 and l[2] > 295: prob.append((p, f"linha y{l[0]} até x{l[2]} ao lado do ícone"))
        maxx_lado = max(maxx_lado, l[2] if l[0] < 168 else 0)
    maxy = max(maxy, lin[-1][1])
    a = np.asarray(Image.open(da / f"ANTES_{p}_a.png").convert("RGB"), dtype=np.int16)[244:254]
    b = np.asarray(Image.open(dd / f"DEPOIS_{p}_a.png").convert("RGB"), dtype=np.int16)[244:254]
    dif = int((np.abs(a - b).max(axis=2) > 48).sum())
    if dif: prob.append((p, f"rodapé y244–253 difere do ANTES em {dif} px"))
print(json.dumps({"disco": d, "paginas": n, "ultima_tinta_y_max": maxy, "x_max_ao_lado_do_icone": maxx_lado, "problemas": prob}, ensure_ascii=False))
