#!/usr/bin/env python3
"""Folha de AVALIAÇÃO de um arquivo da auditoria retrospectiva (21/11): JP | EN | PT VIGENTE | variante(s) — imagem inteira 1×, faixa
inferior 1× e 4×, palavras em 12×, cada par em foco 24× (vigente × variantes × referências originais na mesma escala) e mapa dos
pixels alterados por variante. Só leitura.
  build/venv/bin/python folha_avaliacao_cg30x.py CG304A esp_v2 [esp_...]
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402
import cg30x_variantes_espacamento as V  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
# referências originais por par em foco: (rótulo, origem, arquivo, par)
REFS = {"sã": [("JP 'ss' (an intermission)", "JP", "CG307A", "ss"), ("EN 'se' (Ayase)", "EN", "CG309A", "se"), ("EN 'su' (Kyousuke)", "EN", "CG303A", "su")],
        "ne": [("JP 'he' (Another)", "JP", "CG302A", "he"), ("EN 'ne' (Kuroneko)", "EN", "CG305A", "ne")],
        "Ma": [("JP 'ha' (Changing)", "JP", "CG303A", "ha"), ("EN 'Ma' (Manami)", "EN", "CG308A", "Ma")],
        "na": [("JP 'ha' (Changing)", "JP", "CG303A", "ha"), ("EN 'na' (Manami)", "EN", "CG308A", "na")]}


def rgb(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); return b.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def main(n, nomes, foco_extra=()):
    info = json.load(open(V.DEST / "variantes.json")); ref = json.load(open(AU.DEST / "referencias.json"))
    vig = rgb(C.OUT / "candidatas/_pt_CG30x" / AU.APROV[n]); jp = rgb(C.JP2 / f"image_event__{n}.gim.png"); en = rgb(C.EN2 / f"image_event__{n}.gim.png")
    pos = {"VIGENTE": AU.pos_vigentes(n, "inferior")}; VS = [(f"PT VIGENTE ({AU.APROV[n]})", vig)]
    for nm in nomes:
        v = info[f"{n}_{nm}"]; pos[nm] = v["letras_novas"]; VS.append((f"VARIANTE {nm} {v['pares_alterados']}", rgb(V.DEST / f"{n}_{nm}.png")))
    texto = json.load(open(C.TST / f"{n}_pt_manual.json"))["inferior"]["texto"]
    focos = sorted({p for nm in nomes for p in info[f"{n}_{nm}"]["pares_alterados"]} | set(foco_extra))
    P = [rot(f"{n} — AVALIAÇÃO: PT VIGENTE × {', '.join(nomes)} — pares em foco: {', '.join(focos)}", 2600, FL.FB, 30)]
    for nm in nomes:
        v = info[f"{n}_{nm}"]
        P.append(rot(f"{nm}: base {v['aprovada']} (posições {v['base_posicoes']}) · {v['px_alterados']} px alterados (x {v['regiao_alterada'][0]}–{v['regiao_alterada'][2]}) · "
                     f"fora disso idêntica à vigente: {v['fora_da_regiao_igual_a_aprovada']} · paleta da vigente · quantização máx {v['quantizacao_max']} · ciclo GIM {v['ciclo_gim_px']} px", 2600))
    # medidas dos pares em foco
    Z = np.load(C.TST / f"{n}_pt_manual_glifos.npz")
    def lt(c, xn):
        g = Z[f"c{ord(c)}"]; n0 = int(np.where((g > 0.5).any(0))[0].min()); m = np.zeros((272, 480)); m[229:229 + g.shape[0], xn - n0:xn - n0 + g.shape[1]] = g; return m
    linhas = []
    for nome, ps in pos.items():
        partes = []
        for par in focos:
            for i in range(1, len(ps)):
                if ps[i - 1][0] + ps[i][0] == par:
                    r = AU.par(lt(*ps[i - 1]), lt(*ps[i]), 0.5); partes.append(f"{par}: núcleo {r['folga_nucleo']} px, pontes {r['pontes']}, vão efetivo {r['vao_optico']}")
        linhas.append(f"{nome}: " + " · ".join(partes))
    for l in linhas:
        P.append(rot(l, 2600))
    P.append(rot("1× (imagem inteira): JP | EN | VIGENTE | variante(s)", 2600, FL.FB, 22))
    P.append(lado([pilha([rot(t[:60], 480), im], 0) for t, im in [("JP ORIGINAL", jp), ("EN ORIGINAL", en)] + VS], 10))
    fim = max(max(x for _, x in p) for p in pos.values()) + 14; cxf = (314, 229, max(458, fim), 252)
    P.append(rot("faixa inferior 1× (recorte) e 4×", 2600, FL.FB, 22))
    P.append(lado([pilha([rot(t[:18], 150), z(im, cxf, 1)], 0) for t, im in [("EN", en)] + VS], 16))
    P.append(pilha([pilha([rot(f"{t} 4×", (cxf[2] - cxf[0]) * 4), z(im, cxf, 4)], 0) for t, im in [("EN ORIGINAL", en), ("JP ORIGINAL", jp)] + VS], 6))
    # palavras com par em foco, 12×
    pals = texto.split(); i0 = 0
    for pal in pals:
        idx = list(range(i0, i0 + len(pal))); i0 += len(pal)
        if not any(par in pal for par in focos) and pal not in foco_extra:
            continue
        x0 = min(p[idx[0]][1] for p in pos.values()) - 4; x1 = max(p[idx[-1]][1] for p in pos.values()) + 14; cx = (x0, 229, x1, 252)
        P.append(rot(f"“{pal}” 12×", 2600, FL.FB, 22))
        P.append(lado([pilha([rot(t[:40], (cx[2] - cx[0]) * 12), z(im, cx, 12)], 0) for t, im in VS], 14))
    for par in focos:
        ims = []
        for (t, im), (nome, ps) in zip(VS, pos.items()):
            i = next((k for k in range(1, len(ps)) if ps[k - 1][0] + ps[k][0] == par), None)
            if i is None:
                continue
            c = (ps[i - 1][1] - 3, 229, ps[i - 1][1] + 19, 252); ims.append(pilha([rot(f"{t[:34]} — '{par}' 24×", (c[2] - c[0]) * 24), z(im, c, 24)], 0))
        P.append(rot(f"par “{par}” 24×: vigente | variante(s)", 2600, FL.FB, 22)); P.append(lado(ims, 14))
        rr = []
        for t, o, a_, p_ in REFS.get(par, []):
            r = next((x for x in ref if x["par"] == p_ and x["origem"] == o and x["arquivo"] == a_), None)
            if r:
                bx = r["bbox"]; fy = (229, 252) if bx[1] > 226 else (211, 234); c = (bx[0] - 3, fy[0], bx[0] + 19, fy[1])
                rr.append(pilha([rot(f"{t} vão {r['vao_optico']} — 24×", (c[2] - c[0]) * 24), z(rgb((C.EN2 if o == "EN" else C.JP2) / f"image_event__{a_}.gim.png"), c, 24)], 0))
        if rr:
            P.append(rot(f"referências originais para “{par}” na mesma escala", 2600, FL.FB, 22)); P.append(lado(rr, 14))
    a = np.array(vig).astype(int)
    for t, im in VS[1:]:
        b = np.array(im).astype(int); d = (a != b).any(-1); m = (b * 0.35 + 160).astype(np.uint8); m[d] = (230, 0, 0)
        P.append(pilha([rot(f"MAPA {t[:40]} (vermelho = alterado em relação à vigente) 6×", (cxf[2] - cxf[0]) * 6), z(Image.fromarray(m), cxf, 6)], 0))
    out = FL.F / f"{n}_AUDITORIA_espacamento_avaliacao.png"; pilha(P, 12).save(out); print(out, Image.open(out).size); print("\n".join(linhas))


if __name__ == "__main__":
    main(sys.argv[1], [a for a in sys.argv[2:] if not a.startswith("+")], [a[1:] for a in sys.argv[2:] if a.startswith("+")])
