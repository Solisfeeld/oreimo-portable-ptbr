#!/usr/bin/env python3
"""Auditoria JP × EN × PT-BR (17/11) — PASSO 2: pareia JP × EN por CAMINHO completo no RES.DAT e mede a diferença visual.
Uma linha por NOME de textura com conteúdo JP/EN distinto (a mesma textura aparece global + cópias por cena).
Métrica (pré-multiplicada, 0–255): px com Δ > 48 ("forte"), sua fração e a caixa; px com Δ > 12. Recompressão do EN dá Δ pequeno
espalhado; troca de texto dá Δ forte concentrado. Classe técnica:
  IGUAL · RUIDO (≤ 0,3 % forte ou ≤ 12 px fortes) · MUDANCA (diferença real) · TAMANHO (dimensões diferentes) · SO_JP / SO_EN
  build/venv/bin/python comparar_jp_en.py   → dados/pares_d{1,2}.tsv
"""
import csv, json
from collections import defaultdict
from pathlib import Path
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent


def carrega(p):
    return np.array(Image.open(OUT / p).convert("RGBA")).astype(np.float32)


def main():
    for disco in ("1", "2"):
        t = json.load(open(OUT / f"dados/texturas_d{disco}.json"))
        jp = {e["caminho"]: e for e in t["jp"]}; en = {e["caminho"]: e for e in t["en"]}
        grupos = defaultdict(list)                     # (nome, px_jp, px_en) → caminhos
        for c in sorted(set(jp) | set(en)):
            a, b = jp.get(c), en.get(c)
            nome = (a or b)["nome"]
            grupos[(nome, a and a["px"], b and b["px"])].append(c)
        linhas = []
        for (nome, pj, pe), cams in grupos.items():
            a = jp.get(cams[0]); b = en.get(cams[0])
            r = dict(disco=disco, nome=nome, n_caminhos=len(cams), caminho_exemplo=cams[0], px_jp=pj, px_en=pe,
                     png_jp=a and a.get("png"), png_en=b and b.get("png"), w=(a or b).get("w"), h=(a or b).get("h"),
                     em_gpda_comprimido=any((jp.get(c) or en.get(c))["dentro_de_gpda_comprimido"] for c in cams))
            if a is None:
                r["classe"] = "SO_EN"
            elif b is None:
                r["classe"] = "SO_JP"
            elif pj == pe:
                r["classe"] = "IGUAL"
            elif (a["w"], a["h"]) != (b["w"], b["h"]):
                r["classe"] = "TAMANHO"
            else:
                A, B = carrega(a["png"]), carrega(b["png"])
                pre = lambda x: np.concatenate([x[..., :3] * x[..., 3:] / 255, x[..., 3:]], -1)
                d = np.abs(pre(A) - pre(B)).max(-1)
                forte = d > 48
                n = int(forte.sum()); frac = n / d.size
                ys, xs = np.where(forte)
                r.update(px_fortes=n, frac_forte=round(frac, 5), px_delta12=int((d > 12).sum()),
                         caixa="" if not n else f"{xs.min()},{ys.min()},{xs.max()},{ys.max()}")
                r["classe"] = "RUIDO" if (n <= 12 or frac <= 0.003) else "MUDANCA"
            linhas.append(r)
        campos = ["disco", "nome", "classe", "n_caminhos", "caminho_exemplo", "w", "h", "px_fortes", "frac_forte", "px_delta12", "caixa",
                  "em_gpda_comprimido", "px_jp", "px_en", "png_jp", "png_en"]
        with open(OUT / f"dados/pares_d{disco}.tsv", "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t", extrasaction="ignore"); w.writeheader()
            for r in sorted(linhas, key=lambda r: (r["classe"], r["nome"])):
                w.writerow(r)
        from collections import Counter
        print(f"D{disco}: {len(linhas)} pares nome×conteúdo;", Counter(r["classe"] for r in linhas),
              "| nomes distintos:", len({r['nome'] for r in linhas}))


if __name__ == "__main__":
    main()
