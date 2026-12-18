#!/usr/bin/env python3
"""Folha de revisão de UM arquivo CG30x composto à mão (20/11). Vizinho mais próximo; sem guias sobre as imagens (mapa rotulado à parte).
  folhas/<CG>_PT_1_revisao.png: JP | EN | PT ANTERIOR | FUNDO LIMPO | PT NOVA (1:1); faixas superior e inferior INTEIRAS 12× nas 5 versões;
  zona da borda da silhueta 12× (fundo v1 × v2, quando houver v2); caracteres montados 12× ao lado das letras de origem; mapa dos pixels
  modificados (PT nova × fundo limpo, PT nova × JP).
  build/venv/bin/python folhas_cg30x_manual.py CG303A
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
SUP, INF = (0, 204, 264, 236), (256, 220, 480, 256)


def img(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def glifo_img(w, B):
    s = np.zeros_like(w); s[1:, 1:] = P.K * w[:-1, :-1]
    return Image.fromarray((B * ((1 - s) * (1 - w))[..., None] + 255 * w[..., None]).clip(0, 255).astype(np.uint8)[3:20])


def main(N, montados, borda=None):
    info = json.load(open(C.TST / f"{N}_pt_manual.json"))
    v2 = C.SAI / f"{N}_fundo_limpo_v2.png"; limpo = v2 if v2.exists() else C.SAI / f"{N}_fundo_limpo.png"
    ant = C.OUT / f"candidatas/d2/{N}.gim.png"
    V = [("JP ORIGINAL", C.JP2 / f"image_event__{N}.gim.png"), ("EN ORIGINAL", C.EN2 / f"image_event__{N}.gim.png"),
         ("PT ANTERIOR" if ant.exists() else "PT ANTERIOR (= JP, sem tradução)", ant if ant.exists() else C.JP2 / f"image_event__{N}.gim.png"),
         ("FUNDO LIMPO" + (" v2 (borda refeita)" if v2.exists() else ""), limpo), ("PT NOVA (manual)", P.SAI / f"{N}_pt_manual.png")]
    nat = lado([pilha([rot(t, 512), img(p)], 0) for t, p in V], 12)
    sup = [pilha([rot(f"{t} — faixa superior inteira 12×", 3168), z(img(p), SUP, 12)], 0) for t, p in V]
    inf = [pilha([rot(f"{t} — faixa inferior inteira 12×", 2688), z(img(p), INF, 12)], 0) for t, p in V]
    partes = [rot(f"{N} — REVISÃO MANUAL: JP | EN | PT ANTERIOR | FUNDO LIMPO | PT NOVA (branco = transparente)", 3168, FL.FB, 30)]
    s, i = info["superior"], info["inferior"]
    partes.append(rot(f"superior \"{s['texto']}\": x {s['x'][0]}–{s['x'][1]} · inferior \"{i['texto']}\": x {i['x'][0]}–{i['x'][1]} · vãos visuais inferior {i['vaos_visuais']} · "
                      f"fora do texto = fundo: {'sim' if info['fora_do_texto_igual_ao_fundo'] else 'NÃO'} · quantização ≤ {info['quantizacao_texto_max']} · ciclo GIM {info['ciclo_gim_px']} px · "
                      f"alfa = JP: {'sim' if info['alfa_igual_JP'] else 'NÃO'}", 3168))
    partes += [nat] + sup + inf
    if borda and v2.exists():
        cx = borda; v1 = C.SAI / f"{N}_fundo_limpo.png"
        zs = [pilha([rot(f"{t} — zona refeita 12× (x {cx[0]}–{cx[2] - 1}, y {cx[1]}–{cx[3] - 1})", max(720, (cx[2] - cx[0]) * 12)), z(img(p), cx, 12)], 0)
              for t, p in (("JP", V[0][1]), ("FUNDO v1 (modelo genérico)", v1), ("FUNDO v2 (refeito)", v2), ("PT NOVA", V[4][1]))]
        partes.append(lado(zs, 16) if cx[2] - cx[0] <= 60 else pilha(zs, 8))
    g = np.load(C.TST / f"{N}_pt_manual_glifos.npz"); B = np.array(img(limpo)).astype(float)[240, 380] if N != "CG302A" else np.array([235, 162, 91.])
    B = np.array(img(limpo)).astype(float)[238, 440]
    cel = []
    for c, fontes in montados:
        w = g[f"c{ord(c)}"]; ims = [pilha([rot(f"'{c}' montado", max(140, w.shape[1] * 12), h=22), glifo_img(w, B).resize((w.shape[1] * 12, 17 * 12), Image.NEAREST)], 0)]
        for rt, arq, cx in fontes:
            ims.append(pilha([rot(rt, max(140, (cx[2] - cx[0]) * 12), h=22), z(img(arq), cx, 12)], 0))
        cel.append(pilha([lado(ims, 8), rot(info["glifos"].get(c, "")[:70], 600, h=22)], 0))
    partes.append(rot("Caracteres montados 12× (sobre a cor da faixa inferior) ao lado das letras de origem", 3168, FL.FB, 30))
    partes += [lado(cel[k:k + 3], 30) for k in range(0, len(cel), 3)]
    novo = C.rgba(V[4][1]); lp = C.rgba(limpo); jp = C.rgba(V[0][1])
    def mapa(a, b):
        d = (a != b).any(-1); m = np.array(img(V[4][1])).astype(float) * 0.3 + 178; m[d] = (230, 0, 0); return Image.fromarray(m.astype(np.uint8)).resize((1024, 544), Image.NEAREST)
    partes.append(lado([pilha([rot(f"MAPA (diagnóstico): PT nova × fundo limpo — {int((novo != lp).any(-1).sum())} px", 1024), mapa(novo, lp)], 0),
                        pilha([rot(f"MAPA: PT nova × JP — {int((novo != jp).any(-1).sum())} px", 1024), mapa(novo, jp)], 0)], 20))
    pilha(partes, 12).save(FL.F / f"{N}_PT_1_revisao.png")
    # conferência das letras: faixas com margem a partir das extensões REAIS do texto (letra + sombra + antisserrilhado) e 1ª/última letra 16×
    dpt = (novo != lp).any(-1); en_ = C.rgba(V[1][1])
    d = dpt | (jp != lp).any(-1) | (np.abs(en_ - lp).max(-1) > 24)          # enquadramento: texto PT + texto original (JP e EN)
    cel = []; blocos = [rot(f"{N} — CONFERÊNCIA DAS LETRAS: JP | EN | PT ANTERIOR | PT NOVA, 12× com margem", 2600, FL.FB, 30)]
    for nome, (ya, yb, xa, xb) in (("superior", (205, 237, 0, 300)), ("inferior", (228, 252, 300, 480))):
        m = d.copy(); m[:ya] = m[yb:] = False; m[:, :xa] = m[:, xb:] = False; ys, xs = np.where(m)
        cx = (max(0, xs.min() - 14), ys.min() - 8, min(512, xs.max() + 15), ys.max() + 8)
        mp = dpt.copy(); mp[:ya] = mp[yb:] = False; mp[:, :xa] = mp[:, xb:] = False; yp, xp = np.where(mp)
        blocos.append(rot(f"{nome}: texto PT (letra+sombra+antisserrilhado) x {xp.min()}–{xp.max()}, y {yp.min()}–{yp.max()} — dentro de 0–479: {'sim' if xp.max() <= 479 else 'NÃO'}; "
                          f"enquadramento = PT + texto original, com margem", 2600))
        blocos += [pilha([rot(f"{t} — {nome} 12× (x {cx[0]}–{cx[2] - 1})", (cx[2] - cx[0]) * 12), z(img(p), cx, 12)], 0) for t, p in V[:3] + V[4:]]
        for lado_, xx in (("1ª", xp.min()), ("última", xp.max())):
            c2 = (max(0, xx - 10), ys.min() - 3, min(512, xx + 11), ys.max() + 4)
            cel.append(pilha([rot(f"{nome}: {lado_} letra + sombra — PT nova 16×", max(320, (c2[2] - c2[0]) * 16)), z(img(V[4][1]), c2, 16)], 0))
    blocos.append(lado(cel, 24))
    pilha(blocos, 12).save(FL.F / f"{N}_PT_2_conferencia_letras.png")
    b16 = [rot(f"{N} — 16×: JP | EN | PT ANTERIOR | FUNDO LIMPO | PT NOVA, enquadramento pelas extensões reais do texto PT + margem", 3000, FL.FB, 30)]
    for nome, (ya, yb, xa, xb) in (("superior", (205, 237, 0, 300)), ("inferior", (228, 252, 300, 480))):
        m = d.copy(); m[:ya] = m[yb:] = False; m[:, :xa] = m[:, xb:] = False; ys, xs = np.where(m)
        cx = (max(0, xs.min() - 8), ys.min() - 6, min(512, xs.max() + 9), ys.max() + 6)
        b16 += [pilha([rot(f"{t} — {nome} 16× (x {cx[0]}–{cx[2] - 1}, y {cx[1]}–{cx[3] - 1})", (cx[2] - cx[0]) * 16), z(img(p), cx, 16)], 0) for t, p in V]
    pilha(b16, 10).save(FL.F / f"{N}_PT_3_16x.png"); print("ok", N)


if __name__ == "__main__":
    N = sys.argv[1]
    E = lambda n: C.EN2 / f"image_event__{n}.gim.png"
    J = lambda n: C.JP2 / f"image_event__{n}.gim.png"
    MONT = {"CG303A": [("K", [("K EN 'Kirino'", E("CG304A"), (320, 232, 332, 248)), ("P JP (haste)", J("CG302A"), (173, 215, 185, 231))]),
                       ("k", [("k EN 'Kanako'", E("CG310A"), (353, 232, 363, 248)), ("h JP (haste)", J("CG302A"), (353, 232, 363, 248))]),
                       ("V", [("V EN 'Kirino'", E("CG304A"), (363, 232, 376, 248))]),
                       ("ã", [("a JP 'an intermission'", J("CG307A"), (320, 232, 331, 248))]),
                       ("d", [("o JP", J("CG302A"), (338, 232, 349, 248)), ("h JP", J("CG302A"), (353, 232, 363, 248))])]}
    MONT["CG304A"] = [m for m in MONT["CG303A"] if m[0] in "KVãd"]
    MONT["CG305A"] = [m for m in MONT["CG303A"] if m[0] in "KkVãd"]
    MONT["CG306A"] = [m for m in MONT["CG303A"] if m[0] in "Vãd"] + [("S", [("S JP 'Another Story'", J("CG302A"), (379, 232, 392, 248))])]
    MONT["CG307A"] = [m for m in MONT["CG303A"] if m[0] in "d"] + [("ú", [("u JP 'route'", J("CG302A"), (447, 232, 458, 248))]),
                                                                  ("l", [("h JP (haste)", J("CG302A"), (353, 232, 363, 248))])]
    MONT["CG308A"] = [m for m in MONT["CG303A"] if m[0] in "Vãd"] + [("M", [("M EN 'Manami'", E("CG308A"), (320, 232, 335, 248)), ("P JP (haste)", J("CG302A"), (173, 215, 185, 231))])]
    MONT["CG309A"] = [m for m in MONT["CG303A"] if m[0] in "Vãd"] + [("A", [("A JP 'Another'", J("CG302A"), (319, 232, 334, 248))])]
    MONT["CG310A"] = [m for m in MONT["CG303A"] if m[0] in "KkVãd"]
    BORDA = {"CG303A": (232, 210, 262, 234), "CG304A": (76, 206, 270, 240), "CG306A": (184, 206, 234, 238), "CG308A": (214, 198, 404, 258), "CG309A": (216, 200, 272, 242),
             "CG310A": (376, 234, 414, 256)}
    main(N, MONT.get(N, []), borda=BORDA.get(N))
