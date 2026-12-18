#!/usr/bin/env python3
"""Folha de revisão do CG302A PT-BR composto à mão (20/11). Vizinho mais próximo; marcações só no mapa (rotulado).
  folhas/CG302A_PT_1_comparacao.png — JP | EN | PT ANTERIOR | PT NOVA (1:1) + FUNDO LIMPO; faixa superior 12× e inferior 12× (as 4
      versões + fundo limpo); mapa dos pixels modificados (PT nova × fundo limpo, e × JP);
  folhas/CG302A_PT_2_glifos_12x.png — cada letra da PT nova (como está na imagem) ao lado da letra de origem no JP/EN, 12×.
  build/venv/bin/python folhas_cg302a_pt.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402

OUT, F = C.OUT, FL.F; N = "CG302A"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado


def img(p):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 0, 255, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def main():
    info = json.load(open(C.TST / f"{N}_pt_manual.json"))
    V = [("JP ORIGINAL", C.JP2 / f"image_event__{N}.gim.png"), ("EN ORIGINAL (= JP)", C.EN2 / f"image_event__{N}.gim.png"),
         ("PT ANTERIOR (Fase 14)", OUT / f"candidatas/d2/{N}.gim.png"), ("PT NOVA (composta à mão)", P.SAI / f"{N}_pt_manual.png")]
    LIMPO = ("FUNDO LIMPO (aprovado)", C.SAI / f"{N}_fundo_limpo.png")
    nat = lado([pilha([rot(t, 512), img(p)], 0) for t, p in V + [LIMPO]], 12)
    SUP, INF = (80, 210, 266, 234), (314, 228, 474, 252)
    sup = [pilha([rot(f"{t} — faixa superior 12× (x {SUP[0]}–{SUP[2] - 1}, y {SUP[1]}–{SUP[3] - 1})", 2232), z(img(p), SUP, 12)], 0) for t, p in V[:1] + V[2:] + [LIMPO]]
    inf = [pilha([rot(f"{t} — faixa inferior 12× (x {INF[0]}–{INF[2] - 1}, y {INF[1]}–{INF[3] - 1})", 1920), z(img(p), INF, 12)], 0) for t, p in V[:1] + V[2:] + [LIMPO]]
    novo = C.rgba(V[3][1]); limpo = C.rgba(LIMPO[1]); jp = C.rgba(V[0][1])
    def mapa(a, b):
        d = (a != b).any(-1); m = np.array(img(V[3][1])).astype(float) * 0.3 + 178; m[d] = (230, 0, 0); return Image.fromarray(m.astype(np.uint8))
    mp = lado([pilha([rot(f"MAPA (diagnóstico): PT nova × fundo limpo — {int((novo != limpo).any(-1).sum())} px (só texto PT)", 1024), mapa(novo, limpo).resize((1024, 544), Image.NEAREST)], 0),
               pilha([rot(f"MAPA: PT nova × JP original — {int((novo != jp).any(-1).sum())} px (texto JP removido + texto PT)", 1024), mapa(novo, jp).resize((1024, 544), Image.NEAREST)], 0)], 20)
    s, i = info["superior"], info["inferior"]
    tec = (f"superior \"{s['texto']}\": x {s['x'][0]}–{s['x'][1]} (EN 105–255), linha de base y 227 · inferior \"{i['texto']}\": x {i['x'][0]}–{i['x'][1]} "
           f"(EN 321–469), base y 244 · fora do texto = fundo limpo: {'sim' if info['fora_do_texto_igual_ao_fundo'] else 'NÃO'} · cores {info['cores']} · "
           f"quantização do texto ≤ {info['quantizacao_texto_max']} níveis · ciclo GIM {info['ciclo_gim_px']} px · alfa = JP: {'sim' if info['alfa_igual_JP'] else 'NÃO'}")
    pilha([rot(f"{N} — PT-BR COMPOSTO À MÃO — JP | EN | PT ANTERIOR | PT NOVA | FUNDO LIMPO", 2300, FL.FB, 30), rot(tec, 2300), nat, pilha(sup, 6), pilha(inf, 6), mp], 12) \
        .save(F / f"{N}_PT_1_comparacao.png")
    # glifos: cada letra como está na PT nova × a letra de origem (composição JP do mesmo arquivo; M/V… EN)
    nova = img(V[3][1]); jpi = img(V[0][1]); mam = img(C.EN2 / "image_event__CG308A.gim.png")
    import cg302a_pt as Q
    M = np.load(C.TST / "mascaras.npz"); mi = json.load(open(C.TST / "mascaras.json")); ORIG = {}
    arq_de = {"CP": N, "AS": N, "AI": "CG307A"}
    for c, (k, occ) in Q.ORIGEM.items():
        sg = [x for x in P.segmentar(M[k], mi[k]["texto"]) if x[0] == c][occ]
        ORIG[c] = (arq_de[k], mi[k]["origem"][1] + sg[3][0], mi[k]["origem"][0] + P.BASE_MASC[k])
    cel = []
    for (txt, y), linha in ((("superior", 227), info["superior"]["letras"]), (("inferior", 244), info["inferior"]["letras"])):
        vistos = set()
        for c, x in linha:
            if c in vistos:
                continue
            vistos.add(c)
            pt = z(nova, (x - 2, y - 12, x + 12, y + 4), 12)
            if c in ORIG or c in ("ó", "ç"):
                if c in ("ó", "ç"):
                    c0 = {"ó": "o", "ç": "c"}[c]; arq, ox, yy = ORIG[c0]; fonte = C.JP2 / f"image_event__{arq}.gim.png"
                    orig = z(img(fonte), (ox - 2, yy - 12, ox + 12, yy + 4), 12); rt = f"corpo = '{c0}' de {arq} x {ox}"
                    cel.append(pilha([rot(f"'{c}' PT nova (x {x})  |  {rt}", 360, h=22), lado([pt, orig], 6)], 0)); continue
                arq, ox, yy = ORIG[c]; fonte = C.JP2 / f"image_event__{arq}.gim.png"
                orig = z(img(fonte), (ox - 2, yy - 12, ox + 12, yy + 4), 12); rt = f"origem: {arq} x {ox}"
            else:
                orig = Image.new("RGB", pt.size, (235, 235, 235)); rt = "montado (ver texto)"
            cel.append(pilha([rot(f"'{c}' PT nova (x {x})  |  {rt}", 360, h=22), lado([pt, orig], 6)], 0))
    linhas = [lado(cel[k:k + 6], 18) for k in range(0, len(cel), 6)]
    glifos = json.load(open(C.TST / f"{N}_pt_manual.json"))["glifos"]
    pilha([rot(f"{N} — cada letra da PT nova (esq.) × origem (dir.), 12×; recorte x−2…x+11, base−12…base+3", 2300, FL.FB, 30),
           rot("montados: " + " · ".join(f"{c} = {glifos[c]}" for c in "MHdlçó"), 2300)] + linhas, 12).save(F / f"{N}_PT_2_glifos_12x.png")
    print("ok")


if __name__ == "__main__":
    main()
