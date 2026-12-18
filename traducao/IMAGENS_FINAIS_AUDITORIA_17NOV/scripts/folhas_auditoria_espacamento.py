#!/usr/bin/env python3
"""Folhas da AUDITORIA RETROSPECTIVA (21/11): para cada arquivo, JP | EN | PT APROVADA em 1× (imagem inteira), 4× (as duas faixas),
12× (as duas faixas), pares com alerta em 24× AO LADO da referência original (mesmo par ou par equivalente) na mesma escala, e pixels
anômalos das zonas reconstruídas em 16×. Só leitura. Lê candidatas/_testes_CG30x/auditoria_espacamento/<CG>_pares.json (rodar antes
auditoria_espacamento_cg30x.py).
  build/venv/bin/python folhas_auditoria_espacamento.py [CG302A ...]
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
FAIXA_Y = {"superior": (212, 234), "inferior": (229, 251)}


def rgb(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); return b.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def caixa_texto(im_pt, n, faixa):
    """extensão real do texto PT + texto original, com margem"""
    B = AU.fundo(n).astype(int); pt = np.array(im_pt.convert("RGBA")).astype(int); jp = C.jp(n).astype(int)
    y0, y1 = FAIXA_Y[faixa]; xa, xb = (70, 300) if faixa == "superior" else (300, 480)
    m = ((pt != B).any(-1) | (jp != B).any(-1)); m[:y0 - 2] = m[y1 + 3:] = False; m[:, :xa] = m[:, xb:] = False
    ys, xs = np.where(m)
    return (max(0, int(xs.min()) - 6), int(ys.min()) - 3, min(480, int(xs.max()) + 7), int(ys.max()) + 4)


def main(n):
    pares = json.load(open(AU.DEST / f"{n}_pares.json")); res = json.load(open(AU.DEST / "resumo.json"))[n]
    pt = rgb(C.OUT / "candidatas/_pt_CG30x" / AU.APROV[n]); jp = rgb(C.JP2 / f"image_event__{n}.gim.png"); en = rgb(C.EN2 / f"image_event__{n}.gim.png")
    V = [("JP ORIGINAL", jp), ("EN ORIGINAL", en), ("PT APROVADA ATUAL" if n != "CG309A" else "PT CANDIDATA V3", pt)]
    al = [p for p in pares if p["alertas"]]
    P = [rot(f"{n} — AUDITORIA RETROSPECTIVA DO ESPAÇAMENTO E ACABAMENTO: JP | EN | PT ({AU.APROV[n]})", 2600, FL.FB, 30),
         rot(f"{len(pares)} pares medidos · {len(al)} com alerta · vão efetivo = fundo real entre os núcleos (pixel parcial conta 1 − w); Δ = PT − original "
             f"(calibração: A-y revogado −0,81 = defeito; V4 −0,25; V3 +0,68; ruído do método ±0,23)", 2600)]
    for p in al:
        P.append(rot(f"   {p['faixa']} · {p['palavra']} · {p['par']}: {p['alertas']}  [ref: {p['ref_tipo']} — {p['ref_ex']}]", 2600))
    P.append(rot("1× (tamanho real do jogo, imagem inteira)", 2600, FL.FB, 22))
    P.append(lado([pilha([rot(t, 480), im], 0) for t, im in V], 16))
    caixas = {f: caixa_texto(pt, n, f) for f in ("superior", "inferior")}
    for esc in (4, 12):
        for f in ("superior", "inferior"):
            cx = caixas[f]
            P.append(rot(f"faixa {f} {esc}× (x {cx[0]}–{cx[2] - 1}, y {cx[1]}–{cx[3] - 1})", 2600, FL.FB, 22))
            blocos = [pilha([rot(t, (cx[2] - cx[0]) * esc), z(im, cx, esc)], 0) for t, im in V]
            P.append(lado(blocos, 16) if esc == 4 else pilha(blocos, 6))
    if al:
        P.append(rot("PARES COM ALERTA — PT (imagem aprovada, fundo real) × REFERÊNCIA ORIGINAL, 24×, mesma escala; 1× e 4× da palavra ao lado", 2600, FL.FB, 22))
    for p in al:
        x0, y0, x1, y1 = p["bbox"]; cx = (x0 - 3, FAIXA_Y[p["faixa"]][0] - 1, x1 + 4, FAIXA_Y[p["faixa"]][1] + 2)
        itens = [pilha([rot(f"PT '{p['par']}' ({p['palavra']}) vão efetivo {p['vao_optico']}", max(260, (cx[2] - cx[0]) * 24)), z(pt, cx, 24)], 0)]
        for r in p.get("refs", [])[:2]:
            a0, b0, a1, b1 = r["bbox"]; src = rgb((C.EN2 if r["origem"] == "EN" else C.JP2) / f"image_event__{r['arquivo']}.gim.png")
            fy = FAIXA_Y["superior" if b0 < 226 else "inferior"]; rc = (a0 - 3, fy[0] - 1, a1 + 4, fy[1] + 2)
            itens.append(pilha([rot(f"{r['origem']} '{r['par']}' ({r['texto']}, {r['arquivo']}) vão {r['vao']}", max(260, (rc[2] - rc[0]) * 24)), z(src, rc, 24)], 0))
        # palavra inteira 1× e 4× (PT)
        ws = [q for q in pares if q["palavra"] == p["palavra"] and q["faixa"] == p["faixa"]]
        wx0 = min(q["bbox"][0] for q in ws) - 3; wx1 = max(q["bbox"][2] for q in ws) + 4; wc = (wx0, cx[1], wx1, cx[3])
        itens.append(pilha([rot("palavra 1× | 4×", 300), lado([z(pt, wc, 1), z(pt, wc, 4)], 10)], 0))
        P.append(rot(f"{p['faixa']} · {p['palavra']} · '{p['par']}' — {p['alertas']}", 2600))
        P.append(lado(itens, 20))
    an = res["anomalias_zona_reconstruida"]
    if an:
        P.append(rot(f"PIXELS ANÔMALOS na zona reconstruída fora do texto PT (diferentes dos 8 vizinhos): {an} — JP | PT 16×, quadrado vermelho = pixel", 2600, FL.FB, 22))
        itens = []
        for x, y, d in an:
            cx = (x - 7, y - 7, x + 8, y + 8); quad = []
            for t, im in (("JP", jp), ("PT", pt)):
                zz = z(im, cx, 16); dr = ImageDraw.Draw(zz); dr.rectangle([7 * 16, 7 * 16, 8 * 16 - 1, 8 * 16 - 1], outline=(255, 0, 0), width=2)
                quad.append(pilha([rot(f"{t} ({x},{y}) dif {d}", 240), zz], 0))
            itens.append(lado(quad, 6))
        P.append(lado(itens, 24))
    FL.pilha(P, 12).save(FL.F / f"AUDITORIA_ESPACAMENTO_{n}.png"); print(n, Image.open(FL.F / f"AUDITORIA_ESPACAMENTO_{n}.png").size)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["CG302A", "CG303A", "CG304A", "CG305A", "CG306A", "CG307A", "CG308A"]:
        main(n)
