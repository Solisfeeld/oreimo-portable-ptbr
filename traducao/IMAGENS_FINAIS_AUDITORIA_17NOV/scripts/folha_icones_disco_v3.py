#!/usr/bin/env python3
"""FOLHA (22/11) — círculos pequenos 'Disco' V3 (pixel art manual) × v1 aprovada × JP 'Disc' (EN = JP nos círculos), 6 ícones: 1× inteiro,
círculo 4×, 12×, 24× (vizinho mais próximo). Só leitura."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import circulos_disco as CD  # noqa: E402
from folha_v_corrigido import z, grade  # noqa: E402
OUT = Path(__file__).resolve().parent.parent; rot, pilha, lado = FL.rot, FL.pilha, FL.lado
R = json.load(open(OUT / "candidatas/_DISCO_CIRCULOS/circulos.json")); V = json.load(open(OUT / "candidatas/_ICONES_DISCO_V3/icones_disco_v3.json"))
P = [rot("CÍRCULOS PEQUENOS 'Disco' — V3 (pixel art MANUAL na grade nativa) × v1 aprovada × original 'Disc' (JP; o EN usa o mesmo círculo) · 6 ícones · candidatas, nada promovido", 3400, FL.FB, 22),
     rot("limite físico: 4 linhas livres acima do número e 10–12 px de largura interna; 5 letras separadas exigiriam ≥ 14 px → s, c e o encostam com separação tonal; D alto e 'i' com pingo claro dão a forma da palavra", 3400, FL.FT, 17)]
for d, rec, bp, jp_p, jan, dest in CD.OCORR:
    if rec == "PIC1":
        continue
    k = f"{d}_{rec}"; c = R[k]["circulo"]; r = c["raio"] + 1
    bx = (max(0, int(c["cx"] - r) - 1), max(0, int(c["cy"] - r) - 1), min(144, int(np.ceil(c["cx"] + r)) + 1), min(80, int(np.ceil(c["cy"] + r)) + 1))
    ims = [("JP 'Disc'", Image.open(jp_p).convert("RGB")), ("v1 aprovada", Image.open(OUT / f"candidatas/_ICONES_FINAIS_22nov/{k}_FINAL_APROVADO_22nov.png").convert("RGB")),
           ("V3 manual", Image.open(OUT / V[k]["arquivo"]).convert("RGB"))]
    P.append(rot(f"{k} ({dest}) — V3 md5 {V[k]['md5']} · palavra x {V[k]['posicao']['x']} y {V[k]['posicao']['y']} · folga 1 px do contorno: {V[k]['folga_1px_do_contorno']} · {V[k]['px_alterados_vs_aprovado']} px alterados (só a palavra)", 3400, FL.FB, 15))
    P.append(lado([pilha([rot(f"{n} 1×", 150), im], 2) for n, im in ims] + [pilha([rot(f"{n} 4×", 80), z(im, bx, 4)], 2) for n, im in ims] +
                  [pilha([rot(f"{n} 12×", 220), grade(z(im, bx, 12), 12)], 2) for n, im in ims] + [pilha([rot(f"{n} 24×", 420), grade(z(im, bx, 24), 24)], 2) for n, im in ims[1:]], 12))
o = OUT / "folhas/ICONES_Disco_V3_manual_22nov.png"; pilha(P, 10).save(o); print(o, Image.open(o).size)
