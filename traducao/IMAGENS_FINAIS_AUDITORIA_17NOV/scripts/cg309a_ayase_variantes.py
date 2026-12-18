#!/usr/bin/env python3
"""CG309A — VARIANTES DE ESPAÇAMENTO de "Ayase" para escolha visual (20/11, após a revogação da aprovação: "y" grudado no "A").
Mesma composição de cg30x_manual_pt2.py (mesmos glifos, fundo v2 aprovado, sombra medida 0,497 / 0,498, mesma posição x 321);
muda SÓ o vão dos pares de "Ayase". Não grava a candidata oficial: saídas em candidatas/_testes_CG30x/ayase_variantes/.
  build/venv/bin/python cg309a_ayase_variantes.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import cg30x_pt as P  # noqa: E402
import cg302a_pt as Q  # noqa: E402
import cg303a_pt as R  # noqa: E402
import cg30x_manual_pt2 as M2  # noqa: E402
import et_bg_camadas as CAM  # noqa: E402

N = "CG309A"
BASE = {"Vi": 1, "is": 1, "sã": 1, "ão": 1, "da": 1}
VARIANTES = {  # A-y, y-a, a-s, s-e (vão entre núcleos)
    "V0_anterior": dict(Ay=-2, ya=1, as_=1, se=1),
    "V1": dict(Ay=0, ya=1, as_=1, se=1),
    "V2": dict(Ay=0, ya=2, as_=1, se=1),
    "V3": dict(Ay=0, ya=2, as_=1, se=2),
    "V4": dict(Ay=-1, ya=2, as_=1, se=2),
}
DEST = C.TST / "ayase_variantes"


def glifos():
    G = R.glifos(); Z = np.load(C.TST / f"{N}_pt_manual_glifos.npz")
    for k in Z.files:                                   # mesmos glifos da composição anterior (A e y isolados do JP)
        ch = chr(int(k[1:]))
        if ch not in G:
            G[ch] = dict(w=Z[k], fonte="composição JP (igual à candidata anterior)")
    return G


def compor(G, vaos, bg, jp):
    _, _, x_ini, k_sup, _ = M2.TEXTOS[N]; k_inf = json.load(open(C.TST / f"{N}_sombra.json"))["inferior_JP_View_inteiro"]["mediana"]
    Ws, _ = Q.compor(G, "Mudança de perspectiva")
    old = Q.vao; Q.vao = lambda a, b: vaos.get(a + b, old(a, b))
    try:
        Wi, pi = Q.compor(G, "Visão da Ayase")
    finally:
        Q.vao = old
    ts = np.where((Ws > 0.5).any(0))[0]; ti = np.where((Wi > 0.5).any(0))[0]
    try:
        P.K = k_sup; o1, m1, _ = P.aplicar(bg, Ws, 227, x_fim=255, x_fim_tinta=int(ts.max()))
        P.K = k_inf; o2, m2, ox2 = P.aplicar(o1, Wi, 244, x_ini=x_ini, x_ini_tinta=int(ti.min()))
    finally:
        P.K = 0.465
    r, _ = CAM.paleta_final(o2, jp, ~(m1 | m2))
    return r, dict(x=[int(ox2 + ti.min()), int(ox2 + ti.max())], letras=[(c, int(x + ox2)) for _, _, c, x in pi])


def main():
    DEST.mkdir(exist_ok=True); G = glifos()
    bg = np.array(Image.open(C.SAI / f"{N}_fundo_limpo_v2.png").convert("RGBA")).astype(int); jp = C.jp(N); info = {}
    for nome, v in VARIANTES.items():
        vaos = dict(BASE, Ay=v["Ay"], ya=v["ya"], **{"as": v["as_"]}, se=v["se"])
        r, inf = compor(G, vaos, bg, jp); Image.fromarray(r, "RGBA").save(DEST / f"{N}_{nome}.png"); info[nome] = dict(vaos=vaos, **inf)
        print(nome, vaos, inf["x"], inf["letras"][-5:])
    json.dump(info, open(DEST / "variantes.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
