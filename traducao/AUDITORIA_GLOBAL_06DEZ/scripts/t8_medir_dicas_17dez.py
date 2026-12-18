#!/usr/bin/env python3
"""T-8 (17/12/2026) — medição por pixel das capturas REAIS das Dicas (ANTES = ISO vigente, DEPOIS = ISO de teste T8).

Máscara de tinta = |captura − captura SEM TEXTO da mesma página| (mesma cena de fundo, escalas do título/descrição zeradas só na RAM),
canal máximo > LIMIAR. Por página:
* tinta no quadro da figura: x 296–423, y 40–167 (128×128 do ícone, INCLUSIVE a parte transparente) -> tem de ser 0;
* rodapé: a referência sem texto às vezes pega os rótulos "Anterior/Próximo/Voltar" no meio da animação de entrada, então o rodapé é
  conferido de duas formas: (a) nenhuma faixa de texto da PÁGINA (começa acima de y 244) passa de y 243; (b) |DEPOIS − ANTES| em y ≥ 244
  = 0 (o rodapé fica idêntico ao vigente);
* faixas de linha (linhas com tinta entre x 40 e 470), x máximo de cada faixa, passo entre faixas e o vão título → descrição.
Uso: t8_medir_dicas_17dez.py <disco> <dir_capturas_ANTES> <dir_capturas_DEPOIS> <dir_capturas_SEMTEXTO> <saída.tsv>
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

LIMIAR = 48
ICONE = (296, 424, 40, 168)       # x0, x1, y0, y1 (exclusivo)
RODAPE_Y = 244


def mascara(cap, sem):
    a = np.asarray(Image.open(cap).convert("RGB"), dtype=np.int16)
    b = np.asarray(Image.open(sem).convert("RGB"), dtype=np.int16)
    return np.abs(a - b).max(axis=2) > LIMIAR


def faixas(m):
    linhas = m[:, 40:470].any(axis=1)
    out, y = [], 0
    while y < len(linhas):
        if linhas[y]:
            y0 = y
            while y < len(linhas) and linhas[y]:
                y += 1
            if y - y0 >= 3:                               # ignora restos de 1–2 px (piscar do fundo)
                xs = np.where(m[y0:y, 40:470].any(axis=0))[0]
                out.append([int(y0), int(y - 1), int(xs.max() + 40)])
        y += 1
    return out


def medir(m):
    x0, x1, y0, y1 = ICONE
    fx = faixas(m[:RODAPE_Y + 30])
    pagina = [f for f in fx if f[0] < RODAPE_Y]
    return {"icone": int(m[y0:y1, x0:x1].sum()), "rodape": sum(1 for f in pagina if f[1] >= RODAPE_Y), "faixas": pagina}


def rodape_igual(a, b):
    x = np.asarray(Image.open(a).convert("RGB"), dtype=np.int16)[RODAPE_Y:]
    y = np.asarray(Image.open(b).convert("RGB"), dtype=np.int16)[RODAPE_Y:]
    return int((np.abs(x - y).max(axis=2) > LIMIAR).sum())


def main():
    d, da, dd, ds, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), Path(sys.argv[5])
    linhas = []
    for sem in sorted(ds.glob(f"SEMTEXTO_D{d}_No*_a.png")):
        nome = sem.name.replace("SEMTEXTO_", "")
        r = {"pagina": nome.replace("_a.png", "")}
        for rot, pasta in (("ANTES", da), ("DEPOIS", dd)):
            cap = pasta / f"{rot}_{nome}"
            r[rot] = medir(mascara(cap, sem)) if cap.exists() else None
        r["rodape_depois_x_antes_px"] = rodape_igual(da / f"ANTES_{nome}", dd / f"DEPOIS_{nome}")
        linhas.append(r)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["pagina", "antes_tinta_icone", "antes_faixas_no_rodape", "depois_tinta_icone", "depois_faixas_no_rodape",
                    "rodape_depois_x_antes_px", "depois_faixas_y0_y1_xmax"])
        for r in linhas:
            a, b = r["ANTES"] or {}, r["DEPOIS"] or {}
            w.writerow([r["pagina"], a.get("icone"), a.get("rodape"), b.get("icone"), b.get("rodape"), r["rodape_depois_x_antes_px"],
                        json.dumps(b.get("faixas"))])
    a_inv = [r["pagina"] for r in linhas if r["ANTES"] and (r["ANTES"]["icone"] or r["ANTES"]["rodape"])]
    d_inv = [r["pagina"] for r in linhas if r["DEPOIS"] and (r["DEPOIS"]["icone"] or r["DEPOIS"]["rodape"] or r["rodape_depois_x_antes_px"])]
    print(json.dumps({"disco": d, "paginas": len(linhas), "ANTES_com_tinta_na_figura_ou_rodape": len(a_inv),
                      "DEPOIS_com_tinta_na_figura_ou_rodape": len(d_inv), "DEPOIS_falhas": d_inv[:20]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
