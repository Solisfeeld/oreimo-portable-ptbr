#!/usr/bin/env python3
"""CG301A — REFINO dos glifos "a" e "s" e ESTUDO de H, l, v, ó (21/11). Só estudo: nenhuma arte final.
Mesmo método aprovado (cg301a_glifos.py): esqueleto + pena elíptica calibrada no "o" original (6,0 × 4,5 px).
Refinos pedidos pelo Mike:
  "a": terminal superior mais curto (começa em x 5,2 em vez de 3,6, corte em y 127,4); bojo ~1 px mais aberto e mais redondo (barra de
       cima com pena 2,7; base 4,0; lado esquerdo mais curvo) → menos peso;
  "s": espinha com pena mais alta (5,4) por cima do traço comum → mesmo peso da curva de cima/baixo; cortes dos terminais em linha
       INTEIRA de pixel (o friso claro vinha do corte cair no meio de uma linha, deixando uma linha inteira com cobertura parcial — o "S"
       original corta exatamente na borda do pixel).
Novos (estudo):
  "l" = haste do "h" original (cópia exata), com a coluna de antisserrilhado da direita igual à da própria haste abaixo do ombro;
  "H" = duas hastes do "l" (cópia exata) + barra traçada com a pena na espessura da barra do "A"/"t" (4,5 px), centro em y 127,8;
  "v" = braço esquerdo AJUSTADO ao braço do "y" original (mesmo ângulo e espessura, erro medido) + o mesmo braço do lado direito, vértice
       com corte na linha de base;
  "ó" = "o" original (cópia exata) + agudo traçado com a pena no peso do pingo do "i" (5 px), acima da altura das minúsculas com a mesma
       folga (~1 px) que separa o pingo do "i" da haste.
Saída: candidatas/_testes_CG30x/cg301a_glifos/glifos_v2.npz + medidas_v2.json (glifos.npz anterior preservado como glifos_v1.npz)
  build/venv/bin/python cg301a_glifos_v2.py
"""
import json, shutil, sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import cg301a_glifos as G  # noqa: E402

t = G.tracar; WX, WY = G.WX, G.WY
CX = (0, 0, 17, 26)          # caixa local; y_local = y − 115


def s_v2(pts_S, cortes_S):
    ys = np.array([p[1] for p in pts_S]); xs = np.array([p[0] for p in pts_S])
    ytop, ybot = ys.min(), ys.max(); xc = (xs.min() + xs.max()) / 2
    alvo_top, alvo_bot = 125.4 - 115, 136.8 - 115; escy = (alvo_bot - alvo_top) / (ybot - ytop); escx = 0.78
    f = lambda x, y: ((x - xc) * escx + 8.0, (y - ytop) * escy + alvo_top)
    pts = [f(x, y) for x, y in pts_S]
    cortes = []
    for xa, xb, ya, yb in cortes_S:
        (xa2, ya2), (xb2, yb2) = f(xa, ya), f(xb, yb)
        y_lo, y_hi = min(ya2, yb2), max(ya2, yb2)
        # corte em linha inteira de pixel: a borda do terminal fica exatamente na borda do pixel (como no S original)
        if xa < 218:          # terminal inferior esquerdo: corta ACIMA da borda → borda = y_hi arredondado
            y_hi = float(np.round(y_hi))
        else:                 # terminal superior direito: corta ABAIXO da borda → borda = y_lo arredondado
            y_lo = float(np.round(y_lo))
        cortes.append((min(xa2, xb2), max(xa2, xb2), y_lo, y_hi))
    espinha = pts[6:11]
    return t([(pts, WX, WY), (espinha, WX, 5.4)], CX, cortes), dict(cortes=cortes, espinha_pena=[WX, 5.4])


def a_v2():
    haste = [(13.0, 10.6), (13.0, 25.0)]
    arco = [(5.2, 12.2), (5.6, 11.0), (7.8, 10.5), (10.6, 10.6), (12.6, 11.6), (13.0, 13.4)]
    bojo_topo = [(13.0, 15.7), (9.6, 15.5), (6.4, 15.8)]
    bojo = [(6.4, 15.8), (4.4, 16.8), (3.5, 19.1), (4.1, 21.3), (6.4, 22.3), (9.8, 22.1), (12.8, 20.7)]
    cortes = [(0.0, 7.4, 12.4, 15.0), (9.5, 17.0, 24.0, 26.0)]
    return t([(haste, WX, WY), (arco, WX, WY), (bojo_topo, WX, 2.7), (bojo, WX, 4.0)], CX, cortes)


def l_orig(W):
    l = W[115:141, 158:166].copy()            # x 158–165: haste do h (159–163) + antisserrilhado (164) + vazio
    l[:, 7] = 0
    l[8:14, 6] = W[115 + 15, 164]             # linhas 123–128: no h a col. 164 se mistura ao ombro → mesma cobertura da haste abaixo
    return l


def H_v2(l):
    H = np.zeros((26, 19)); H[:, 0:7] = l[:, 0:7]; H[:, 12:19] = l[:, 0:7]
    barra = t([([(4.5, 12.8), (13.5, 12.8)], WX, 4.5)], (0, 0, 19, 26))
    return 1 - (1 - H) * (1 - barra)


def ajustar_braco_y(W):
    """braço esquerdo do y original (x 269–279, linhas 124–132, antes da cauda) → reta do eixo (x no topo e x na linha de base)"""
    alvo = W[115:141, 268:281].copy(); alvo[:9] = 0; alvo[18:] = 0            # só linhas 124–132
    best = None
    for xt in np.arange(3.0, 5.01, 0.25):
        for xb in np.arange(8.5, 11.01, 0.25):
            c = t([([(xt, 6.0), (xb, 25.0)], WX, WY)], (0, 0, 13, 26)); c[:9] = 0; c[18:] = 0
            e = float(np.abs(c - alvo).mean())
            if best is None or e < best[0]:
                best = (e, xt, xb)
    return best


def v_v2(braco):
    _, xt, xb = braco                         # eixo do braço (coordenadas da caixa do y: x 268 = 0)
    dx = xb - xt                               # deslocamento horizontal do topo (y local 6) à linha de base (25)
    xb_v = 8.6; xt_v = xb_v - dx * (24.0 - 8.75) / (25.0 - 6.0) - 0.0   # mesmo ângulo; vértice no centro (x 8,6), base y 139
    ang = dx / 19.0
    esq = [(xb_v - ang * (25.0 - 6.0), 6.0), (xb_v, 25.0)]; dirr = [(2 * xb_v - esq[0][0], 6.0), (xb_v, 25.0)]
    return t([(esq, WX, WY), (dirr, WX, WY)], (0, 0, 18, 26), [(0, 18, 0, 8.78), (0, 18, 24.0, 26)]), dict(inclinacao_px_por_linha=round(ang, 3))


def o_acento(W):
    o = W[115:141, 129:146].copy(); o[:, -1] = 0                                  # o original (x 129–145; col. 145 limpa do vizinho)
    ag = t([([(6.6, 6.4), (10.4, 2.8)], 4.2, 3.8)], (0, 0, 17, 26), [(0, 17, 7.0, 26), (0, 17, 0, 1.6)])   # agudo: base em y 122, topo ≥ 116,6
    return 1 - (1 - o) * (1 - ag), ag


def espessuras(c, col):
    """espessura vertical (linhas com cobertura > 0,5) dos trechos de tinta ao longo de uma coluna"""
    v = c[:, col] > 0.5; out = []; n = 0
    for b in v:
        if b:
            n += 1
        elif n:
            out.append(n); n = 0
    if n:
        out.append(n)
    return out


def main():
    D = G.DEST; v1 = D / "glifos_v1.npz"
    if not v1.exists():
        shutil.copy2(D / "glifos.npz", v1)
    W = G.original_w(); cal = json.load(open(D / "calibracao.json"))
    s2, info_s = s_v2(cal["S"]["pontos"], cal["S"]["cortes"]); a2 = a_v2(); l = l_orig(W); H = H_v2(l)
    braco = ajustar_braco_y(W); v, info_v = v_v2(braco); oa, ag = o_acento(W)
    Z1 = np.load(v1); o = W[115:141, 129:146].copy(); o[:, -1] = 0
    tinta = lambda c: float(c[8:24].sum())
    med = dict(tinta_rel_o=dict(a_v1=round(tinta(Z1["a"]) / tinta(o), 3), a_v2=round(tinta(a2) / tinta(o), 3), s_v1=round(tinta(Z1["s"]) / tinta(o), 3),
                                s_v2=round(tinta(s2) / tinta(o), 3), e=round(tinta(W[115:141, 175:193]) / tinta(o), 3), n=round(tinta(W[115:141, 111:129]) / tinta(o), 3)),
               espessura_vertical_s=dict(v1_col8=espessuras(Z1["s"], 8), v2_col8=espessuras(s2, 8), v1_col6=espessuras(Z1["s"], 6), v2_col6=espessuras(s2, 6),
                                         S_orig_col_meio=espessuras(W[115:141, 209:228], 9)),
               contraforma_a=dict(v1_px_vazios_no_bojo=int((Z1["a"][16:23, 5:12] < 0.3).sum()), v2_px_vazios_no_bojo=int((a2[16:23, 5:12] < 0.3).sum())),
               braco_v=dict(erro_medio_no_y=round(braco[0], 4), eixo_topo=braco[1], eixo_base=braco[2], **info_v), s=info_s)
    np.savez(D / "glifos_v2.npz", a=a2, s=s2, l=l, H=H, v=v, o_acento=oa, acento=ag, a_v1=Z1["a"], s_v1=Z1["s"])
    json.dump(med, open(D / "medidas_v2.json", "w"), indent=1, ensure_ascii=False, default=float); print(json.dumps(med, ensure_ascii=False, default=float))
    for nome, c in (("a v2", a2), ("s v2", s2), ("H", H), ("v", v), ("ó", oa)):
        G.mostra(nome, c, 115)


if __name__ == "__main__":
    main()
