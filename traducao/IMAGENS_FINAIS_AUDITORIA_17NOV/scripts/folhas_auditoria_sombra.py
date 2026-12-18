#!/usr/bin/env python3
"""Folhas e tabela final da AUDITORIA DE SOMBRA/ALTURA CG302A–CG307A (20/11, só leitura).
Por arquivo: JP | EN | PT ATUAL (aprovada) | PT VARIANTE (sombra = original), as duas linhas 16× num trecho com letras-chave, e o mapa
letra (branco) × sombra (vermelho) do JP, da PT atual e da variante. Tabela: AUDITORIA_CG30x_SOMBRA_RESUMO.tsv
  build/venv/bin/python folhas_auditoria_sombra.py
"""
import csv, json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402
import auditoria_cg30x_sombra as A  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
VAR = C.OUT / "candidatas/_variantes_CG30x_sombra"; V = json.load(open(VAR / "variantes.json"))
TRECHO = {"superior": (84, 213, 182, 233), "inferior": (316, 230, 414, 250)}       # "Mudança d…" / começo do nome


def K(im, B, reg):
    y0, y1, x0, x1, _ = reg; c = im[y0:y1, x0:x1, :3]; b = B[y0:y1, x0:x1, :3]; ks = []
    for i in range(c.shape[0] - 1):
        for j in range(c.shape[1] - 1):
            if (c[i, j] >= 250).all() and (c[i + 1, j + 1] < b[i + 1, j + 1] - 3).all():
                ks.append(float(1 - (c[i + 1, j + 1] / b[i + 1, j + 1]).mean()))
    return round(float(np.median(ks)), 3) if ks else None


def main():
    linhas = []; aud = json.load(open(C.TST / "auditoria_sombra.json"))
    for n in A.ARQS:
        B = A.fundo(n); jp = C.jp(n).astype(float); en = C.en(n).astype(float)
        pt = C.rgba(C.OUT / "candidatas/_pt_CG30x" / A.APROV[n]).astype(float); va = C.rgba(C.OUT / V[n]["arquivo"]).astype(float)
        blocos = [rot(f"{n} — sombra: JP | EN | PT ATUAL ({'aprovada' if 'APROV' in A.APROV[n] else 'candidata'}) | PT VARIANTE (sombra {V[n]['k']} = original) — 16×", 2400, FL.FB, 30)]
        for nome, reg in A.LINHAS.items():
            kj, ke, kp, kv = K(jp, B, reg), K(en, B, reg), K(pt, B, reg), K(va, B, reg)
            cx = TRECHO[nome]
            cel = [pilha([rot(f"{t} — {nome} 16× (opacidade da sombra {k})", (cx[2] - cx[0]) * 16), Image.fromarray(im[cx[1]:cx[3], cx[0]:cx[2], :3].astype(np.uint8)).resize(((cx[2] - cx[0]) * 16, (cx[3] - cx[1]) * 16), Image.NEAREST)], 0)
                   for t, im, k in (("JP", jp, kj), ("EN", en, ke), ("PT ATUAL", pt, kp), ("PT VARIANTE", va, kv))]
            blocos += [lado(cel[:2], 16), lado(cel[2:], 16)]
            mp = []
            for t, im in (("JP", jp), ("PT ATUAL", pt), ("PT VARIANTE", va)):
                w, s = A.camadas(im, B, reg); mp.append(pilha([rot(f"{t}: letra (branco) × sombra (vermelho), {nome} 5×", (reg[3] - reg[2]) * 5), A.mapa(w, s, esc=5)], 0))
            blocos.append(lado(mp, 12))
            a = aud[n][nome]
            alt_ok = a["PT"]["topo"] in (-9, -10) and a["PT"]["base_medida"] == 0
            linhas.append([n, nome, f"{a['PT']['topo']}…{a['PT']['base_medida']} (JP {a['JP']['topo']}…{a['JP']['base_medida']})", "sim" if alt_ok else "ver",
                           a["PT"]["deslocamento"], a["JP"]["deslocamento"], a["PT"]["alcance_max"], a["JP"]["alcance_max"], kj, kp, kv,
                           "sim" if kj and abs(kp - kj) <= 0.02 else "NÃO", "sim" if kj and abs(kv - kj) <= 0.02 else "NÃO"])
        pilha(blocos, 10).save(FL.F / f"CG30x_AUDITORIA_SOMBRA_{n}.png")
    cab = ["arquivo", "linha", "corpo topo…base (PT; JP)", "altura/base ok", "desloc. sombra PT", "JP", "alcance máx PT", "JP", "opacidade sombra JP",
           "PT atual", "PT variante", "sombra atual = original?", "variante = original?"]
    with open(C.OUT / "AUDITORIA_CG30x_SOMBRA_RESUMO.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(cab); w.writerows(linhas)
    for L in linhas:
        print(" | ".join(str(v) for v in L))


if __name__ == "__main__":
    main()
