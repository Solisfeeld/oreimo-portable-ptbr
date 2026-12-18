#!/usr/bin/env python3
"""Retomada 17/11 — menu principal v6 = v5 (mesmo kerning, fonte, corpo, contorno, manchas, centragem) com a INCLINAÇÃO
seguindo as LINHAS VERMELHAS desenhadas pelo Mike (17/11, `_intermediarias/titulo_v6/linhas_mike_17nov.png`).
Linhas extraídas por ajuste nos pixels vermelhos (RANSAC no painel do Extras, onde passa a cauda da linha do Instalar);
convenção do gerador (+ = sobe para a direita): Continuar −3,55 · Novo jogo +1,80 · Instalar +11,62 · Extras −10,44 ·
Opções +4,14 · Conexão +2,05.
Medida do PT = SÓ a linha de base real (pés das letras, por coluna, reta robusta que rejeita descendentes j/g/p/ç; acentos
ficam acima e não entram), média dos estados selecionado e normal. O parâmetro de rotação é ajustado até essa base
coincidir com a linha do Mike (≤0,1°). Centro de rotação = centro da palavra; posição final = centro do rótulo JP (= v5).
  titulo_v6.py --calibrar | titulo_v6.py DISCO SAIDA.png"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import titulo_v4 as t  # noqa: E402
import angulo_legendas as al  # noqa: E402

MIKE = [-3.55, 1.80, 11.62, -10.44, 4.14, 2.05]
ANG_V5 = [-4.0, 2.1, 12.9, -10.45, 3.75, 1.9]
ANG_V6 = [-3.52, 1.69, 11.74, -10.45, 4.57, 2.07]   # calibrado 17/11 nas linhas do Mike; Extras = v5 (já batia: base −10,47 × −10,44)


def pes(v, K=4):
    big = cv2.resize(v.astype(np.float32), (v.shape[1] * K, v.shape[0] * K), interpolation=cv2.INTER_LINEAR) > 0.5
    xs, ys = [], []
    for x in range(big.shape[1]):
        c = np.nonzero(big[:, x])[0]
        if len(c): xs.append(x / K); ys.append(c.max() / K)
    return np.array(xs), np.array(ys)


def base(v):
    xs, ys = pes(v); return al.reta_robusta(xs, ys, "abaixo")


def base_pt(tex, li):
    return float(np.mean([base(al.mascara(tex, li, c)) for c in (1, 0)]))


def calibrar(d):
    ang = list(ANG_V5)
    for it in range(5):
        t.ANG = ang
        out, _ = t.gerar(d)
        med = [base_pt(out, li) for li in range(6)]
        print(f"  D{d} it{it}: parâmetro {[round(a, 2) for a in ang]} → base PT {[round(m, 2) for m in med]}")
        err = [m_ - b for m_, b in zip(MIKE, med)]
        if max(abs(e) for e in err) <= 0.1:
            return ang
        ang = [a + e for a, e in zip(ang, err)]
    return ang


if __name__ == "__main__":
    if sys.argv[1] == "--calibrar":
        for d in (1, 2):
            print(f"D{d} final {[round(a, 2) for a in calibrar(d)]}")
    else:
        d = int(sys.argv[1])
        t.ANG = list(ANG_V6)
        out, rels = t.gerar(d)
        Image.fromarray(out, "RGBA").save(sys.argv[2])
        print(f"D{d}: parâmetro {ANG_V6}; base PT medida {[round(base_pt(out, li), 2) for li in range(6)]}; linhas do Mike {MIKE}")
        for r in rels:
            print(f"   {t.TEXTOS[r['li']].replace(chr(10), ' / ')}: caixa {r['larg']}×{r['alt']}; " +
                  "; ".join(f"est{ci} pos {r[ci]['pos']} marg {r[ci]['margem']} cort {r[ci]['cortado']}" for ci in t.ESTADOS[r['li']]))
