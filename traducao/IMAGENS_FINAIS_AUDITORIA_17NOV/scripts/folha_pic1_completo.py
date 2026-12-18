#!/usr/bin/env python3
"""FOLHA (22/11) — PIC1 completo dos 2 discos: JP · EN · PT candidato (créditos) · PT candidato + círculo 'Disco' (variante 1).
1×, 2×, 4× (vizinho mais próximo) + ampliações: créditos (8×), círculo (8×), linha de copyright (4×) + mapa dos pixels ≠ JP. Só leitura.
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
from folha_v_corrigido import z  # noqa: E402

OUT = Path(__file__).resolve().parent.parent; FO = OUT / "folhas"; CI = OUT / "candidatas/_DISCO_CIRCULOS"
PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
JP = {"D1": "079e57953937bd55b90571fe9fd52107", "D2": "8c6c132db2fddb162245fc8ecb998590"}
EN = {"D1": "9c79d505758f54d78e94e39819bf871e", "D2": "87971fa96efdbca3fa9ac5c0c01b3ec3"}


def mapa(a, jp):
    d = (np.array(a).astype(int) != np.array(jp).astype(int)).any(-1)
    m = (np.array(jp).astype(float) * 0.3 + 160).astype(np.uint8); m[d] = (230, 0, 120); return Image.fromarray(m), int(d.sum())


def main():
    R = json.load(open(CI / "circulos.json")); saidas = []
    for d in ("D1", "D2"):
        ims = [("JP original", Image.open(PX / f"{JP[d]}.png").convert("RGB")), ("EN original", Image.open(PX / f"{EN[d]}.png").convert("RGB")),
               ("PT candidato (créditos)", Image.open(OUT / f"candidatas/{d.lower()}/PIC1.PNG").convert("RGB")),
               ("PT candidato + círculo 'Disco' (variante 1)", Image.open(CI / R[f"{d}_PIC1"]["variantes"]["1"]["arquivo"]).convert("RGB"))]
        P = [rot(f"{d} — PIC1 (fundo do menu do PSP; /PSP_GAME/PIC1.PNG = INSDIR/PIC1.PNG = first.dat save/PIC1.PNG) · candidato, NADA aprovado (só o lettering do círculo tem aprovação parcial)", 3900, FL.FB, 24)]
        P.append(rot("1×", 200, FL.FB, 22)); P.append(lado([pilha([rot(n, 480), im], 2) for n, im in ims], 20))
        P.append(rot("2×", 200, FL.FB, 22)); P.append(pilha([lado([pilha([rot(n, 960), z(im, (0, 0, 480, 272), 2)], 2) for n, im in ims[i:i + 2]], 20) for i in (0, 2)], 16))
        P.append(rot("ampliações — CRÉDITOS (x 0–170, y 0–46) 8× · CÍRCULO 8× · COPYRIGHT (x 200–480, y 252–272) 4×", 3900, FL.FB, 22))
        c = R[f"{d}_PIC1"]["circulo"]; r = c["raio"] + 1; bc = (int(c["cx"] - r) - 1, int(c["cy"] - r) - 1, int(np.ceil(c["cx"] + r)) + 1, min(272, int(np.ceil(c["cy"] + r)) + 1))
        P.append(lado([pilha([rot(n, 1360), z(im, (0, 0, 170, 46), 8)], 2) for n, im in ims[1:3]], 20))
        P.append(lado([pilha([rot(n, 300), z(im, bc, 8)], 2) for n, im in ims] + [pilha([rot(n + " — copyright 4×", 1120), z(im, (200, 252, 480, 272), 4)], 2) for n, im in (ims[0], ims[3])], 20))
        m, n_ = mapa(ims[3][1], ims[0][1])
        P.append(rot(f"pixels ≠ JP no PT final (magenta): {n_} — só os créditos e a palavra do círculo; arte, logotipo, número e copyright idênticos ao JP", 3900, FL.FT, 18))
        P.append(z(m, (0, 0, 480, 272), 2))
        o = FO / f"PIC1_{d}_completo_22nov.png"; pilha(P, 12).save(o); saidas.append(o)
        # 4× em arquivo à parte (tamanho)
        o4 = FO / f"PIC1_{d}_4x_22nov.png"; pilha([lado([pilha([rot(n, 1920, FL.FB, 30), z(im, (0, 0, 480, 272), 4)], 2) for n, im in ims[i:i + 2]], 30) for i in (0, 2)], 20).save(o4); saidas.append(o4)
    for o in saidas:
        print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
