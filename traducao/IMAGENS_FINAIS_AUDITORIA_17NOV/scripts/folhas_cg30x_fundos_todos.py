#!/usr/bin/env python3
"""Folhas dos FUNDOS LIMPOS da família CG302A–CG311A (20/11). Vizinho mais próximo, sem suavização; imagens limpas sem guias.
  folhas/CG30x_FUNDOS_0_geral.png — os 10 arquivos: JP | EN | PT ANTERIOR | FUNDO LIMPO, região das faixas (y 196–257) 1:1 e 2×;
  folhas/CG30x_FUNDOS_<CG>.png — por arquivo: textura inteira 1:1 (4 versões) + faixa superior 8× (x 95–264) e inferior 8× (x 300–439)
      nas 4 versões + (só nesta parte, rotulada) mapa das classes dos pixels refeitos: cinza = EXATO, amarelo = MODELO, vermelho = INCERTO.
  build/venv/bin/python folhas_cg30x_fundos_todos.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402

OUT, F = C.OUT, FL.F
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
NOMES = {"CG302A": "História alternativa", "CG303A": "Kyousuke", "CG304A": "Kirino", "CG305A": "Kuroneko", "CG306A": "Saori",
         "CG307A": "um interlúdio", "CG308A": "Manami", "CG309A": "Ayase", "CG310A": "Kanako", "CG311A": "Sena"}


def img(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 0, 255, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def versoes(n):
    ant = OUT / f"candidatas/d2/{n}.gim.png"
    return [("JP ORIGINAL", C.JP2 / f"image_event__{n}.gim.png"), ("EN ORIGINAL", C.EN2 / f"image_event__{n}.gim.png"),
            ("PT ANTERIOR" if ant.exists() else "PT ANTERIOR (= JP: sem tradução)", ant if ant.exists() else C.JP2 / f"image_event__{n}.gim.png"),
            ("FUNDO LIMPO", C.SAI / f"{n}_fundo_limpo.png")]


def main():
    rel = json.load(open(C.TST / "fundos_todos.json"))
    # geral
    linhas = []
    for n in C.ARQS:
        V = versoes(n); r = rel[n]
        st = " | ".join(f"{b}: exato {r[b]['exatos']}, modelo {r[b]['modelo']}, incerto {r[b]['incertos']}" for b in ("superior", "inferior"))
        linhas.append(pilha([rot(f"{n} — {NOMES[n]} — pixels refeitos: {st}", 3900), lado([pilha([rot(t, 960, h=20), z(img(p), (0, 196, 480, 258), 2)], 0) for t, p in V], 12)], 0))
    pilha([rot("CG302A–CG311A — FUNDOS LIMPOS: JP | EN | PT ANTERIOR | FUNDO LIMPO — região das faixas (x 0–479, y 196–257), 2×, vizinho mais próximo",
               3900, FL.FB, 30)] + linhas, 10).save(F / "CG30x_FUNDOS_0_geral.png")
    # por arquivo
    for n in C.ARQS:
        V = versoes(n); r = rel[n]
        nat = lado([pilha([rot(t, 512), img(p)], 0) for t, p in V], 12)
        sup = [pilha([rot(f"{t} — faixa superior 8× (x 95–264, y 208–237)", 1360), z(img(p), (95, 208, 265, 238), 8)], 0) for t, p in V]
        inf = [pilha([rot(f"{t} — faixa inferior 8× (x 300–439, y 224–255)", 1120), z(img(p), (300, 224, 440, 256), 8)], 0) for t, p in V]
        cls = np.load(C.TST / f"{n}_classes.npy"); base = np.array(img(V[3][1])).astype(float) * 0.35 + 165
        cor = {1: (150, 150, 150), 2: (240, 200, 0), 3: (230, 0, 0)}
        for k, c in cor.items():
            base[cls == k] = c
        mapa = Image.fromarray(base.astype(np.uint8))
        diag = lado([pilha([rot("CLASSES (diagnóstico): cinza EXATO · amarelo MODELO · vermelho INCERTO — sup. 8×", 1360), z(mapa, (95, 208, 265, 238), 8)], 0),
                     pilha([rot("CLASSES — inf. 8×", 1120), z(mapa, (300, 224, 440, 256), 8)], 0)], 20)
        st = "  ·  ".join(f"{b}: pegada {r[b]['pegada_px']} px — exato {r[b]['exatos']}, modelo {r[b]['modelo']} (resíduo máx {r[b]['residuo_max_modelo']:.1f}), "
                          f"incerto {r[b]['incertos']}" for b in ("superior", "inferior"))
        tec = (f"fora das pegadas: {r['px_fora_das_pegadas_alterados']} px alterados · alfa igual ao JP: {'sim' if r['alfa_igual_JP'] else 'NÃO'} · cores {r['cores']} "
               f"(novas: {r['cores_novas']}) · ciclo GIM: {r.get('ciclo_gim_px', 0)} px · validação EN (faixa inferior): {r['validacao_EN_inferior']}")
        pilha([rot(f"{n} — {NOMES[n]} — FUNDO LIMPO", 2900, FL.FB, 30), rot(st, 2900), rot(tec, 2900), nat, lado([pilha(sup, 6), pilha(inf, 6)], 30), diag], 10) \
            .save(F / f"CG30x_FUNDOS_{n}.png")
    print("ok")


if __name__ == "__main__":
    main()
