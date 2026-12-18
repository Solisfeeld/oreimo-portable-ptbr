#!/usr/bin/env python3
"""Etapa gráfica (13/11): auditoria de geometria e preenchimento JP × PT de todas as imagens traduzidas dos dois discos.

  build/venv/bin/python auditar_silhuetas.py

Para cada recurso (INVENTARIO_DISCOn.tsv, pt_altera = sim, mesmas dimensões):
  * zona do texto = pixels onde JP ou PT têm tinta de texto, estimada como a união dos pixels com diferença forte
    (soma |Δ| > 120) dilatada 4 px — é onde a troca do texto mexe por natureza;
  * silhueta: pixels com |Δalfa| > 32 FORA da zona do texto (perda/ganho de forma: pontas, saliências, bordas);
  * preenchimento: pixels opacos nos dois com soma |ΔRGB| entre 12 e 120 FORA da zona do texto (degradê/cor alterados).
Grava _trabalho/auditoria_silhuetas.tsv e mapas em _trabalho/silhuetas/<disco>_<recurso>.png (vermelho = silhueta,
amarelo = preenchimento, cinza = zona do texto).
"""
import csv
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")


def main():
    out = []
    (E / "_trabalho/silhuetas").mkdir(parents=True, exist_ok=True)
    for d in ("1", "2"):
        for r in csv.DictReader(open(E / f"INVENTARIO_DISCO{d}.tsv", encoding="utf-8"), delimiter="\t"):
            if r["pt_altera"] != "sim" or not r["png_jp"] or not r["png_pt"] or r["recurso"] == "FONTE.PGF":
                continue
            j = np.array(Image.open(E / r["png_jp"]).convert("RGBA")).astype(int)
            p = np.array(Image.open(E / r["png_pt"]).convert("RGBA")).astype(int)
            if j.shape != p.shape:
                out.append({"disco": d, "recurso": r["recurso"], "tipo": r["tipo"], "silhueta_px": "TAMANHO DIFERENTE"}); continue
            pre = lambda a: np.concatenate([a[..., :3] * a[..., 3:] // 255, a[..., 3:]], -1)
            dd = np.abs(pre(j) - pre(p)).sum(2)
            texto = cv2.dilate((dd > 120).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
            sil = (np.abs(j[..., 3] - p[..., 3]) > 32) & ~texto
            opaco = (j[..., 3] > 200) & (p[..., 3] > 200)
            ench = opaco & (dd > 12) & (dd <= 120) & ~texto
            area = int((j[..., 3] > 0).sum())
            m = np.full(j.shape[:2] + (3,), 30, np.uint8)
            m[j[..., 3] > 0] = (70, 70, 70); m[texto] = (150, 150, 150); m[ench] = (255, 200, 0); m[sil] = (255, 0, 0)
            nome = f"d{d}_{r['recurso']}.png"
            Image.fromarray(m).save(E / "_trabalho/silhuetas" / nome)
            ys, xs = np.where(sil)
            out.append({"disco": d, "recurso": r["recurso"], "tipo": r["tipo"], "dimensoes": r["dimensoes"],
                        "silhueta_px": int(sil.sum()), "silhueta_bbox": f"{xs.min()},{ys.min()},{xs.max()},{ys.max()}" if len(xs) else "",
                        "preenchimento_px": int(ench.sum()), "preenchimento_pct_da_arte": round(100 * ench.sum() / max(area, 1), 1),
                        "zona_texto_px": int(texto.sum()), "mapa": f"_trabalho/silhuetas/{nome}"})
    with open(E / "_trabalho/auditoria_silhuetas.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
    print(len(out), "recursos auditados")


if __name__ == "__main__":
    main()
