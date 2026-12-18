#!/usr/bin/env python3
"""Retomada 17/11 — medidas da amostra do menu principal × legenda inglesa × PT atual (só leitura).
  medir_titulo_v2.py CANDIDATA_D1.png CANDIDATA_D2.png"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import medir_legendas as ml  # noqa: E402
import titulo_v2 as t  # noqa: E402
PAR = {0: ("Continue", "Continuar"), 2: ("Install", "Instalar"), 3: ("Omake", "Extras")}


def perfil(tex, li, ci):
    c = tex[t.LINHAS[li][0]:t.LINHAS[li][1], t.COLS[ci][0]:t.COLS[ci][1]].astype(float)
    al = c[..., 3]; lum = c[..., :3].mean(-1)
    ink = (al > 128) & ((lum < 110) if ci == 0 else ((lum > 140) & (lum < 225)))
    dt = cv2.distanceTransform((~ink).astype(np.uint8), cv2.DIST_L2, 3)
    r = []
    for lo, hi in ((0.5, 1.2), (1.2, 1.8), (1.8, 2.5), (2.5, 3.2), (3.2, 4.2)):
        m = (dt > lo) & (dt <= hi); r.append(al[m].mean())
    halo = (al > 0) & ~ink & (dt > 2.4)
    cinza = float((c[..., :3][halo].mean(-1) < 240).mean()) if halo.any() else 0.0
    return r, cinza


def linha(rot, d):
    return (f"{rot:28s} alt-x {d['alt_x']:4.1f}  maiúsc {d['maius']:4.1f}  larg {d['larg']:5.1f}  haste {d['haste']:4.2f}  horiz {d['horiz']:4.2f}"
            f"  haste/alt-x {d['haste'] / d['alt_x']:.2f}  horiz/alt-x {d['horiz'] / d['alt_x']:.2f}  cob {d['cob']:.2f}")


for k, arq in enumerate(sys.argv[1:3], 1):
    jp, pt = t.tex(k, "jp"), t.tex(k, "pt")
    nv = np.array(Image.open(arq).convert("RGBA"))
    print(f"===== Disco {k}")
    for li, (en, ptn) in PAR.items():
        m = ml.legenda(jp, en); a = ml.angulo(m)
        de = ml.medir(m, a); vo = ml.vaos_opticos(m, a)[1:]
        print(linha(f"EN {en}", de), f"  vãos ópticos {np.round(vo, 2).tolist()} (mediana {np.median(vo):.2f})")
        for rot, tx in (("PT atual", pt), ("NOVA", nv)):
            m = ml.palavra_pt(tx, li); a = ml.angulo(m) if rot == "PT atual" else 0.0
            dp = ml.medir(m, a); vo = ml.vaos_opticos(m, a)[1:]
            print(linha(f"{rot} {ptn} ({a:+.1f}°)", dp), f"  vãos ópticos {np.round(vo, 2).tolist()} (mediana {np.median(vo):.2f})")
        for ci in ((0, 3) if li == 0 else (0,)):
            for rot, tx in (("JP", jp), ("PT atual", pt), ("NOVA", nv)):
                r, cz = perfil(tx, li, ci)
                print(f"   contorno est.{ci} {rot:9s} alfa por distância {[round(float(x)) for x in r]}  halo externo acinzentado {cz:.0%}")
