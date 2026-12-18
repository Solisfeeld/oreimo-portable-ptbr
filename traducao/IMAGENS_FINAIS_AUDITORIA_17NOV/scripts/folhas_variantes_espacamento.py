#!/usr/bin/env python3
"""Folhas das VARIANTES CORRETIVAS DE ESPAÇAMENTO (21/11): JP | EN | PT APROVADA | VARIANTE — 1× (imagem inteira), faixa alterada 4× e
12×, cada par corrigido 24× (aprovada × variante × referência original) e mapa dos pixels alterados. Só leitura dos aprovados.
  build/venv/bin/python folhas_variantes_espacamento.py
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
REF = {"ia": [("JP", "CG303A", "superior", "ha")], "na": [("EN", "CG308A", "inferior", "na"), ("JP", "CG303A", "superior", "ha")],
       "Ma": [("EN", "CG308A", "inferior", "Ma"), ("JP", "CG303A", "superior", "ha")], "ne": [("JP", "CG302A", "inferior", "he")],
       "nç": [("JP", "CG302A", "inferior", "he")], "de": [("JP", "CG302A", "inferior", "he")],
       "sã": [("JP", "CG307A", "inferior", "ss"), ("EN", "CG309A", "inferior", "se")], "Sa": [("JP", "CG307A", "inferior", "ss")]}


def rgb(p):
    im = Image.open(p).convert("RGBA"); b = Image.new("RGBA", im.size, (255, 255, 255, 255)); b.alpha_composite(im); return b.convert("RGB")


def z(im, cx, s):
    return im.crop(cx).resize(((cx[2] - cx[0]) * s, (cx[3] - cx[1]) * s), Image.NEAREST)


def main():
    info = json.load(open(V.DEST / "variantes.json")); refs = json.load(open(AU.DEST / "referencias.json"))
    for chave, v in info.items():
        n = chave[:6]; faixa = v["faixa"]; js = json.load(open(C.TST / f"{n}_pt_manual.json"))
        apr = rgb(C.OUT / "candidatas/_pt_CG30x" / v["aprovada"]); var = rgb(V.DEST / f"{chave}.png")
        jp = rgb(C.JP2 / f"image_event__{n}.gim.png"); en = rgb(C.EN2 / f"image_event__{n}.gim.png")
        Vs = [("JP ORIGINAL", jp), ("EN ORIGINAL", en), ("PT APROVADA (inalterada)", apr), (f"VARIANTE {chave}", var)]
        y0, y1 = (212, 235) if faixa == "superior" else (229, 252)
        xs = [x for _, x in js[faixa]["letras"]] + [x for _, x in v["letras_novas"]]
        cx = (max(0, min(xs) - 8), y0 - 2, min(480, max(xs) + 18), y1 + 2)
        P = [rot(f"{chave} — VARIANTE CORRETIVA ({faixa}): pares {v['pares_alterados']} (+1 px entre núcleos); resto idêntico à aprovada", 2600, FL.FB, 30),
             rot(f"px alterados {v['px_alterados']} na região {v['regiao_alterada']} · fora dela idêntica à aprovada: {v['fora_da_regiao_igual_a_aprovada']} · paleta = a da aprovada "
                 f"({v['cores']} cores) · quantização média {v['quantizacao_media']} / máx {v['quantizacao_max']} · ciclo GIM {v['ciclo_gim_px']} px", 2600),
             rot("1× (tamanho real)", 2600, FL.FB, 22), lado([pilha([rot(t, 480), im], 0) for t, im in Vs], 14)]
        for esc in (4, 12):
            P.append(rot(f"faixa {faixa} {esc}× (x {cx[0]}–{cx[2] - 1})", 2600, FL.FB, 22))
            bl = [pilha([rot(t, (cx[2] - cx[0]) * esc), z(im, cx, esc)], 0) for t, im in Vs]
            P.append(pilha([lado(bl[:2], 16), lado(bl[2:], 16)], 6) if esc == 4 else pilha(bl, 6))
        P.append(rot("PARES CORRIGIDOS 24×: aprovada × variante × referência original (mesmo par no EN e/ou par de mesma geometria no JP)", 2600, FL.FB, 22))
        L = {nome: pos for nome, pos in (("apr", js[faixa]["letras"]), ("var", v["letras_novas"]))}
        for par in v["pares_alterados"]:
            itens = []
            for nome, im in (("aprovada", apr), ("variante", var)):
                pos = L["apr" if nome == "aprovada" else "var"]
                i = next(k for k in range(1, len(pos)) if pos[k - 1][0] + pos[k][0] == par)
                pc = (pos[i - 1][1] - 3, y0 - 1, pos[i][1] + 12, y1 + 1)
                itens.append(pilha([rot(f"{nome} '{par}'", max(240, (pc[2] - pc[0]) * 24)), z(im, pc, 24)], 0))
            for orig, arq, fx, rp in REF.get(par, []):
                r = next((r for r in refs if r["par"] == rp and r["origem"] == orig and r["arquivo"] == arq and r["faixa"] == fx), None)
                if r:
                    a0, b0, a1, b1 = r["bbox"]; fy = (212, 235) if fx == "superior" else (229, 252); rc = (a0 - 3, fy[0] - 1, a1 + 4, fy[1] + 1)
                    src = rgb((C.EN2 if orig == "EN" else C.JP2) / f"image_event__{arq}.gim.png")
                    itens.append(pilha([rot(f"{orig} '{rp}' ({r['texto']}) vão {r['vao_optico']}", max(240, (rc[2] - rc[0]) * 24)), z(src, rc, 24)], 0))
            P.append(lado(itens, 20))
        a = np.array(apr).astype(int); b = np.array(var).astype(int); d = (a != b).any(-1); mp = b * 0.35 + 160; mp[d] = (230, 0, 0)
        P.append(rot("MAPA 12×: vermelho = pixel alterado (aprovada × variante)", 2600, FL.FB, 22)); P.append(z(Image.fromarray(mp.astype(np.uint8)), cx, 12))
        pilha(P, 12).save(FL.F / f"AUDITORIA_VARIANTE_{chave}.png"); print(chave, Image.open(FL.F / f"AUDITORIA_VARIANTE_{chave}.png").size)


if __name__ == "__main__":
    main()
