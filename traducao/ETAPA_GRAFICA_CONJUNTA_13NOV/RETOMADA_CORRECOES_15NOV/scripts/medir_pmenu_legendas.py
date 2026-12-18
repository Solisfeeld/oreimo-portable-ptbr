#!/usr/bin/env python3
"""Retomada 16/11 — legenda inglesa do JP × palavra PT no bd_pmenu, por linha (0 Continue/Continuar, 1 Chara select/Personagens,
2 Title/Título, 3 Next/Próximo, 4 Retry/Repetir). Só leitura.
Mede na coluna SELECIONADA (letra colorida, opaca): caixa, altura da maiúscula C, altura-x (o, n, t sem a haste), haste
(corrida horizontal na faixa média das hastes verticais n/i), cobertura (tinta ÷ caixa), largura média por letra e vão
médio entre letras (colunas vazias)."""
import sys
import numpy as np, cv2
from PIL import Image
E = "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"

def cobertura_cor(a, col=1, li=0):
    c = a[li * 56:(li + 1) * 56, col * 128:(col + 1) * 128].astype(float)
    rgb = c[..., :3]; sat = rgb.max(-1) - rgb.min(-1)
    # cobertura contínua: saturação relativa (letra colorida sobre branco/preto)
    ref = np.percentile(sat[sat > 60], 90) if (sat > 60).any() else 1
    return np.clip(sat / ref, 0, 1) * (c[..., 3] / 255)

def medir(cob, rot, so_ingles, out=None):
    b = cob >= 0.5
    if so_ingles:   # só a legenda (abaixo do katakana)
        prof = b.sum(1); r = np.nonzero(prof)[0]
        meio = r.min() + 8 + int(np.argmin(prof[r.min() + 8: r.max() - 6]))
        b[:meio] = False; cob = np.where(np.arange(56)[:, None] >= meio, cob, 0)
    ys, xs = np.nonzero(b)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    cols = b[:, x0:x1].any(0)
    # letras = blocos de colunas
    segs = []; x = 0
    while x < len(cols):
        if cols[x]:
            s = x
            while x < len(cols) and cols[x]: x += 1
            segs.append((s, x))
        x += 1
    vaos = [segs[i + 1][0] - segs[i][1] for i in range(len(segs) - 1)]
    # maiúscula: primeiro bloco (C); altura-x: mediana das alturas dos blocos sem ascendente (≤ 80 % da maior)
    alt = [np.nonzero(b[:, x0 + s:x0 + e].any(1))[0] for s, e in segs]
    alts = [a.max() + 1 - a.min() for a in alts] if False else [a.max() + 1 - a.min() for a in alt]
    cap = alts[0]
    xh = [h for h in alts if h <= 0.85 * max(alts)]
    # hastes: corridas horizontais na linha do meio da altura-x
    base = y1
    ymid = int(round(base - np.median(xh) / 2)) if xh else (y0 + y1) // 2
    runs = []
    for yy in (ymid - 1, ymid, ymid + 1):
        row = b[yy, x0:x1]; x = 0
        while x < len(row):
            if row[x]:
                s = x
                while x < len(row) and row[x]: x += 1
                runs.append(x - s)
            x += 1
    runs = [r for r in runs if r <= 6]
    area = (x1 - x0) * (y1 - y0)
    print(f"{rot:<26} caixa {x1 - x0:3d}×{y1 - y0:2d} | maiúscula C {cap:2d} px | altura-x {np.median(xh) if xh else 0:4.1f} px | "
          f"haste {np.median(runs) if runs else 0:.1f} px | letras {len(segs)}: largura média {np.mean([e - s for s, e in segs]):.1f} px | "
          f"vão médio {np.mean(vaos) if vaos else 0:.2f} px | cobertura {cob[b].sum() / area if area else 0:.2f} | "
          f"proporção L/A {(x1 - x0) / (y1 - y0):.2f} | y {y0}–{y1}")
    if out is not None:
        out.update(larg=int(x1 - x0), cap=int(cap), xh=float(np.median(xh)) if xh else 0, haste=float(np.median(runs)) if runs else 0,
                   letras=len(segs), vao=float(np.mean(vaos)) if vaos else 0, cob=float(cob[b].sum() / area) if area else 0)

PAL = [("Continue", "Continuar"), ("Chara select", "Personagens"), ("Title", "Título"), ("Next", "Próximo"), ("Retry", "Repetir")]
if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument("--linhas", default="0"); ap.add_argument("--nova", default="")
    o = ap.parse_args()
    for li in [int(x) for x in o.linhas.split(",")]:
        en, pt = PAL[li]
        print(f"--- linha {li}: {en} × {pt}")
        for d in (1, 2):
            jp = np.array(Image.open(f"{E}/_trabalho/png/d{d}/jp/image_block__game_sharing__bd_pmenu.gim.png").convert("RGBA"))
            v1 = np.array(Image.open(f"{E}/RECURSOS_CORRIGIDOS/imagens/d{d}_bd_pmenu_v1.png").convert("RGBA"))
            medir(cobertura_cor(jp, li=li), f"D{d} JP legenda '{en}'", True)
            medir(cobertura_cor(v1, li=li), f"D{d} PT v1 '{pt}'", False)
            if o.nova:
                medir(cobertura_cor(np.array(Image.open(o.nova.replace("{d}", str(d))).convert("RGBA")), li=li), f"D{d} NOVA '{pt}'", False)
