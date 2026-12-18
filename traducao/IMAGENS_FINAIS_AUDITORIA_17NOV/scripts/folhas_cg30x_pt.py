#!/usr/bin/env python3
"""Folhas do TESTE VISUAL PT-BR das faixas CG302A–CG311A (20/11). Vizinho mais próximo, sem guias sobre as imagens.
  folhas/CG30x_PT_0_geral.png — os 10: JP | EN | FUNDO LIMPO | PT-BR (região das faixas, 2×), com aviso nos fundos MODELADOS;
  folhas/CG30x_PT_<CG>.png — por arquivo: textura 1:1 (4 versões) + faixa superior 8× e inferior 8× (4 versões) + EN × PT-BR 8×;
  folhas/CG30x_PT_glifos_12x.png — os glifos usados (origem) e os montados (d, l, H, ç, ã, ó, ú), 12×, sobre a faixa laranja.
  build/venv/bin/python folhas_cg30x_pt.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402

OUT, F = C.OUT, FL.F
rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def img(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 0, 255, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def main():
    rel = json.load(open(C.TST / "pt.json"))["arquivos"]
    linhas = []
    for n in C.ARQS:
        V = [("JP ORIGINAL", C.JP2 / f"image_event__{n}.gim.png"), ("EN ORIGINAL", C.EN2 / f"image_event__{n}.gim.png"),
             ("FUNDO LIMPO" + (" (sup. MODELADO, provisório)" if n in P.MODELADOS else ""), C.SAI / f"{n}_fundo_limpo.png"),
             ("PT-BR (teste)", P.SAI / f"{n}_pt.png")]
        r = rel[n]
        aviso = "  ⚠ FUNDO SUPERIOR MODELADO — PROVISÓRIO" if n in P.MODELADOS else "  (fundos exatos)"
        linhas.append(pilha([rot(f"{n} — \"{r['superior']}\" / \"{r['inferior']}\"{aviso}", 3900), lado([pilha([rot(t, 960, h=20), z(img(p), (0, 196, 480, 258), 2)], 0) for t, p in V], 12)], 0))
        nat = lado([pilha([rot(t, 512), img(p)], 0) for t, p in V], 12)
        sup = [pilha([rot(f"{t} — faixa superior 8× (x 80–264, y 208–237)", 1480), z(img(p), (80, 208, 265, 238), 8)], 0) for t, p in V]
        inf = [pilha([rot(f"{t} — faixa inferior 8× (x 300–469, y 224–255)", 1360), z(img(p), (300, 224, 470, 256), 8)], 0) for t, p in V]
        en_pt = lado([pilha([rot("EN — inferior 8×", 1360), z(img(V[1][1]), (300, 224, 470, 256), 8)], 0),
                      pilha([rot("PT-BR — inferior 8×", 1360), z(img(V[3][1]), (300, 224, 470, 256), 8)], 0)], 20)
        tec = (f"PT-BR: superior x {r['sup_x'][0]}–{r['sup_x'][1]} (EN 105–255), inferior x {r['inf_x'][0]}–{r['inf_x'][1]}; cores {r['cores']}; "
               f"fora do texto = fundo limpo: {'sim' if r['fora_do_texto_dif_do_fundo'] == 0 else 'NÃO'}; quantização do texto: média {r['quantizacao_texto_dif_media']} "
               f"/ máx {r['quantizacao_texto_dif_max']} níveis; ciclo GIM {r['ciclo_gim_px']} px; alfa = JP: {'sim' if r['alfa_igual_JP'] else 'NÃO'}; fundo superior: {r['fundo_superior']}")
        pilha([rot(f"{n} — TESTE VISUAL PT-BR{aviso}", 2900, FL.FB, 30), rot(tec, 2900), nat, lado([pilha(sup, 6), pilha(inf, 6)], 30), en_pt], 10) \
            .save(F / f"CG30x_PT_{n}.png")
    pilha([rot("CG302A–CG311A — TESTE VISUAL PT-BR: JP | EN | FUNDO LIMPO | PT-BR — região das faixas 2×; ⚠ = fundo superior modelado (provisório)", 3900, FL.FB, 30)]
          + linhas, 10).save(F / "CG30x_PT_0_geral.png")
    # glifos 12× sobre a cor da faixa do CG302A
    g = np.load(C.TST / "glifos_pt.npz"); fonte = json.load(open(C.TST / "pt.json"))["glifos"]
    B = np.array([235, 162, 91.]); cel = []
    for c in "MudançeprstivHólVãoKykSAm":
        w = g[f"c{ord(c)}"]; s = np.zeros_like(w); s[1:, 1:] = P.K * w[:-1, :-1]
        im = (B * ((1 - s) * (1 - w))[..., None] + 255 * w[..., None]).clip(0, 255).astype(np.uint8)
        cel.append(pilha([rot(f"'{c}'", max(110, w.shape[1] * 12), h=20), Image.fromarray(im[3:20]).resize((w.shape[1] * 12, 17 * 12), Image.NEAREST),
                          rot(fonte[c][:28], max(110, w.shape[1] * 12), h=20)], 0))
    linhas_g = [lado(cel[i:i + 9], 16) for i in range(0, len(cel), 9)]
    pilha([rot("Glifos do PT-BR, 12× (máscara branca + sombra do jogo, sobre a faixa laranja): origem embaixo de cada um; montados: d, l, H, ç, ã, ó, ú", 2600, FL.FB, 30)]
          + linhas_g, 14).save(F / "CG30x_PT_glifos_12x.png")
    print("ok")


if __name__ == "__main__":
    main()
