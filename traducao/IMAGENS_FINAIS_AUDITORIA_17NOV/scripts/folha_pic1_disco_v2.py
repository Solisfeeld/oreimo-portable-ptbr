#!/usr/bin/env python3
"""FOLHA (22/11) — PIC1 'Disco' V2 (manual, nativo) × v1 aprovada × JP × EN, D1 e D2: imagem inteira 1× e 2×, círculo 4× e 12×. Só leitura."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
from folha_v_corrigido import z, grade  # noqa: E402
OUT = Path(__file__).resolve().parent.parent; PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
JP = {"D1": ("079e57953937bd55b90571fe9fd52107", "9c79d505758f54d78e94e39819bf871e"), "D2": ("8c6c132db2fddb162245fc8ecb998590", "87971fa96efdbca3fa9ac5c0c01b3ec3")}
R = json.load(open(OUT / "candidatas/_DISCO_CIRCULOS/circulos.json")); V = json.load(open(OUT / "candidatas/_PIC1_DISCO_V2/pic1_disco_v2_final.json"))
P = [rot("PIC1 — 'Disco' V2 (correção MANUAL na resolução nativa) × v1 aprovada · JP · EN · candidata, nada promovido · créditos, arte, número e círculo intactos", 3200, FL.FB, 24)]
for d in ("D1", "D2"):
    ims = [("JP", Image.open(PX / f"{JP[d][0]}.png").convert("RGB")), ("EN", Image.open(PX / f"{JP[d][1]}.png").convert("RGB")),
           ("v1 APROVADA (antes)", Image.open(OUT / f"candidatas/_PIC1_FINAIS_22nov/{d}_PIC1_FINAL_APROVADO_22nov.png").convert("RGB")),
           ("V2 CANDIDATA", Image.open(OUT / f"candidatas/_PIC1_DISCO_V2/{d}_PIC1_Disco_V2_22nov.png").convert("RGB"))]
    c = R[f"{d}_PIC1"]["circulo"]; r = c["raio"] + 1; bx = (int(c["cx"] - r) - 1, int(c["cy"] - r) - 1, int(c["cx"] + r) + 2, min(272, int(c["cy"] + r) + 2))
    v = V[d]
    P.append(rot(f"{d} — V2: {v['arquivo']} · md5 {v['md5']} · tinta x {v['tinta']['x']} y {v['tinta']['y']} (caixa do 'Disc' x {v['caixa_Disc']['x']} y {v['caixa_Disc']['y']}) · base linha {v['linha_de_base']} = original · {v['px_alterados_vs_aprovado']} px alterados, todos na palavra", 3200, FL.FB, 17))
    P.append(lado([pilha([rot(f"{n} 1×", 480), im], 2) for n, im in ims], 16))
    P.append(lado([pilha([rot(f"{n} — círculo 4×", 160), z(im, bx, 4)], 2) for n, im in ims] + [pilha([rot(f"{n} — círculo 12×", 400), grade(z(im, bx, 12), 12)], 2) for n, im in ims[2:]], 16))
    P.append(lado([pilha([rot(f"{n} 2×", 960), z(im, (0, 0, 480, 272), 2)], 2) for n, im in ims[2:]], 16))
o = OUT / "folhas/PIC1_Disco_V2_22nov.png"; pilha(P, 12).save(o); print(o, Image.open(o).size)
