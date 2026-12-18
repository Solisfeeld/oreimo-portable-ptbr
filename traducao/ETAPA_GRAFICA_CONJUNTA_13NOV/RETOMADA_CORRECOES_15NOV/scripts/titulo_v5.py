#!/usr/bin/env python3
"""Retomada 17/11 — menu principal v5 = v4 (espaçamento óptico par a par, ¼ px, nas 6 opções) + INCLINAÇÃO de cada rótulo
igual à da LEGENDA INGLESA do próprio botão (pedido do Mike, 17/11).
Ângulo do inglês = média de base e perfil (scripts/angulo_legendas.py; as legendas são GIRADAS, não inclinadas em itálico).
O parâmetro de rotação de cada rótulo PT é ajustado até o ângulo MEDIDO na textura final (mesmo método, mesmo estado) ser
igual ao do inglês (±0,15°); se o ângulo anterior já bate, fica. Fonte, corpo, peso, contorno, manchas, posição: = v4.
  titulo_v5.py DISCO SAIDA.png"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import titulo_v4 as t  # noqa: E402
import angulo_legendas as al  # noqa: E402

ANG_V4 = list(t.ANG)
# parâmetros calibrados (preenchidos por --calibrar; valores fixos para a candidata)
ANG_V5 = [-4.0, 2.1, 12.9, -10.45, 3.75, 1.9]   # calibrado 17/11 (D1 = D2); Novo jogo: o anterior (2,1) já bate com Initial start


def angulo_en(d, li):
    jp = t.tex(d, "jp")
    en, rect, modo = al.LEG[li]
    return al.medir(al.mascara(jp, li, 1, rect, modo))["final"]


def angulo_pt(tex, li):
    return al.medir(al.mascara(tex, li, 1))["final"]


def calibrar(d):
    alvo = [angulo_en(d, li) for li in range(6)]
    ang = list(ANG_V4)
    t.ANG = ang
    out, _ = t.gerar(d)
    hist = []
    for it in range(4):
        med = [angulo_pt(out, li) for li in range(6)]
        hist.append(([round(a, 2) for a in ang], [round(m, 2) for m in med]))
        err = [a - m for a, m in zip(alvo, med)]
        if max(abs(e) for e in err) <= 0.15:
            break
        ang = [a + (e if abs(e) > 0.15 else 0) for a, e in zip(ang, err)]
        t.ANG = ang
        out, _ = t.gerar(d)
    return alvo, ang, hist


if __name__ == "__main__":
    if sys.argv[1] == "--calibrar":
        for d in (1, 2):
            alvo, ang, hist = calibrar(d)
            print(f"D{d} alvo EN {[round(a, 2) for a in alvo]}")
            for a, m in hist: print(f"    parâmetro {a} → medido PT {m}")
            print(f"    final {[round(a, 2) for a in ang]}")
    else:
        d = int(sys.argv[1])
        t.ANG = list(ANG_V5)
        out, rels = t.gerar(d)
        Image.fromarray(out, "RGBA").save(sys.argv[2])
        print(f"D{d}: ANG = {ANG_V5}; medido PT {[round(angulo_pt(out, li), 2) for li in range(6)]}; "
              f"EN {[round(angulo_en(d, li), 2) for li in range(6)]}")
        for r in rels:
            print(f"   {t.TEXTOS[r['li']].replace(chr(10), ' / ')}: caixa {r['larg']}×{r['alt']}; " +
                  "; ".join(f"est{ci} pos {r[ci]['pos']} marg {r[ci]['margem']} cort {r[ci]['cortado']}" for ci in t.ESTADOS[r['li']]))
