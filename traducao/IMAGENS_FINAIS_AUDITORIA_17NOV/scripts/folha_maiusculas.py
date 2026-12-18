#!/usr/bin/env python3
"""FOLHA — AUDITORIA DE CAPITALIZAÇÃO (21/11): JP × EN × PT aprovada × estudos com maiúscula (só estudo; nada promovido).
CG302A: aprovada vigente × "História Alternativa" × "Mudança de Perspectiva" × ambas; CG301A: teste minúscula × maiúscula (glifos de
partes autênticas). Cartão inteiro 1×, faixas 3× e palavras 12×.
  build/venv/bin/python folha_maiusculas.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import auditoria_espacamento_cg30x as AU  # noqa: E402
import cg301a_glifos as G1  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2600
EST = C.TST / "maiusculas"


def sobre_branco(p):
    im = Image.open(p).convert("RGBA"); fundo = Image.new("RGBA", im.size, (255, 255, 255, 255)); return Image.alpha_composite(fundo, im).convert("RGB")


def z(im, caixa, e):
    c = im.crop(caixa); return c.resize((c.size[0] * e, c.size[1] * e), Image.NEAREST)


def main():
    info = json.load(open(EST / "estudo.json"))
    jp = sobre_branco(C.JP2 / "image_event__CG302A.gim.png"); en = sobre_branco(C.EN2 / "image_event__CG302A.gim.png")
    apr = sobre_branco(C.OUT / "candidatas/_pt_CG30x" / AU.APROV["CG302A"])
    est = {k: sobre_branco(EST / f"CG302A_estudo_{k}.png") for k in ("inf_Alternativa", "sup_Perspectiva", "ambas")}
    P = [rot("AUDITORIA DE CAPITALIZAÇÃO — estudos isolados (nada aprovado, nada promovido; aprovadas intactas)", LARG, FL.FB, 30),
         rot("Maiúsculas = glifos AUTÊNTICOS da mesma composição JP do disco: “A” de “Another”, “P” de “Perspective”. Espaço = regra aprovada (vão visual 5 px); "
             "par novo = par original análogo (“An” 1 px, “Pe” 1 px); demais pares/ajustes aprovados intactos (bloco só desliza).", LARG)]
    P.append(rot("CG302A — cartão inteiro 1× (480×272)", LARG, FL.FB, 22))
    cards = [("JP original", jp), ("EN", en), ("PT APROVADA vigente", apr), ("estudo: História Alternativa", est["inf_Alternativa"]),
             ("estudo: Mudança de Perspectiva", est["sup_Perspectiva"]), ("estudo: ambas", est["ambas"])]
    P.append(lado([pilha([rot(t, 480), im.crop((0, 0, 480, 272))], 0) for t, im in cards[:3]], 16))
    P.append(lado([pilha([rot(t, 480), im.crop((0, 0, 480, 272))], 0) for t, im in cards[3:]], 16))
    P.append(rot("CG302A — faixas 3× (x 60–480, y 205–256)", LARG, FL.FB, 22))
    for t, im in cards:
        P.append(pilha([rot(t, 1260), z(im, (60, 205, 480, 256), 3)], 0))
    P.append(rot("12× — palavra alterada × original", LARG, FL.FB, 22))
    for t, im, cx in (("EN/JP “Another Story” (inferior)", jp, (318, 228, 430, 254)),
                      ("PT aprovada “alternativa”", apr, (374, 228, 456, 254)), ("estudo “Alternativa”", est["ambas"], (374, 228, 456, 254))):
        P.append(pilha([rot(t, LARG), z(im, cx, 12)], 0))
    for t, im, cx in (("JP “Perspective” (superior)", jp, (170, 211, 262, 237)),
                      ("PT aprovada “de perspectiva”", apr, (150, 211, 262, 237)), ("estudo “de Perspectiva”", est["ambas"], (150, 211, 262, 237))):
        P.append(pilha([rot(t, LARG), z(im, cx, 12)], 0))
    P.append(rot("CG302A — medidas", LARG, FL.FB, 22))
    for k in ("inf_Alternativa", "sup_Perspectiva"):
        d = info[k]; f = list(d["trocas"].values())[0]
        P.append(rot(f"{k}: {f['letra_antiga']} → {f['letra_nova']} · par novo {f['par_novo']} = {f['vao_par']} px (ref. {f['par_ref']}) · bloco deslocado {f['deslocamento_bloco']} px · "
                     f"tinta x {f['tinta_x_antiga']} → {f['tinta_x_nova']} (comprimento {f['comprimento_antigo']} → {f['comprimento_novo']}) · px alterados {d['px_alterados']} · "
                     f"região {d['regiao_alterada']} · fora da região = aprovada: {d['fora_da_regiao_igual_a_aprovada']} · cores {d['cores']} (aprovada {d['cores_aprovada']}, "
                     f"novas {d['cores_fora_da_paleta_aprovada']}) · quantização máx {d['quantizacao_max']} / média {d['quantizacao_media']} · ciclo GIM {d['ciclo_gim_px']} px", LARG))
    # CG301A
    P.append(rot("CG301A — teste com glifos de partes autênticas (estudo em andamento): minúscula × maiúscula × original", LARG, FL.FB, 22))
    o1 = Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")
    f1 = [("EN/JP original “Another Story  if route”", o1), ("PT teste “História alternativa”", Image.open(G1.DEST / "faixa_teste_minuscula.png").convert("RGB")),
          ("PT teste “História Alternativa”", Image.open(G1.DEST / "faixa_teste_maiuscula.png").convert("RGB"))]
    P.append(lado([pilha([rot(t, 480), im.crop((0, 100, 480, 160))], 0) for t, im in f1], 16))
    for t, im in f1:
        P.append(pilha([rot(t + " 3×", 1260), z(im, (40, 104, 460, 156), 3)], 0))
    out = FL.F / "AUDITORIA_capitalizacao_CG30x.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)


if __name__ == "__main__":
    main()
