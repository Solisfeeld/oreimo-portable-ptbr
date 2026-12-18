#!/usr/bin/env python3
"""os_icon — lettering ESCOLHER / USAR?, CAND4 (pedido do Mike de 15/12/2026, G-3: refinar a partir da N2). NÃO vigente.

Usa o motor da CAND3 (`lettering_os_icon_v2.py`: glifos 2.1 por traços vetoriais, placa por dilatação em tons de cinza com a curva
medida no JP do disco, sombra do JP, círculos do JP no D2) e muda só o que a análise de 15/12 mostrou ser a causa do aspecto
"pixelado" e da falta de vazados no USAR?:

  1. PENA ANISOTRÓPICA E FASE SUB-PIXEL (como o SET?/SELECT do JP, que tem hastes com fase sub-pixel: 9/4, 8/2, 0/9/4; barras
     horizontais sobre a linha de pixel). Na N2 todas as hastes caem no centro de uma coluna, com 0,85 de cobertura e nada nas
     vizinhas: traço de 1 px "duro". Aqui as hastes têm espessura horizontal TX e as barras espessura vertical TY; as letras são
     posicionadas por avanço fracionário, e cada haste ganha a sua fase (meio-tom na coluna vizinha), sem desfoque.
  2. "?" COM A ANATOMIA DO ? DO JP (medida no SET?): gancho com a ponta esquerda só até a linha 1, lado direito nas linhas 1–2,
     diagonal na linha 3, haste no meio da caixa (x ≈ 1,6) na linha 4, linha 5 livre, ponto em x ≈ 1,4. O lado esquerdo do ?
     abaixo do gancho fica vazio, como o espaço à direita da haste do T no SET?: é daí que vem o vazado entre o T e o ? no JP.
  3. ESPAÇAMENTO: posição de cada letra (lista POS), com o par R–? mais aberto; largura total um pouco maior que a da N2.
A altura (7 linhas no USAR?, 6 no ESCOLHER) não muda. Os vazados surgem só da regra da placa (sem perfuração).

Uso: lettering_os_icon_v3.py DISCO SAIDA.png [--tx 1.0] [--ty 0.9] [--pos-usar "0,5,10.3,15.25,21.35"]
                             [--pos-escolher "x0,…,x7"] [--circulo-jp]
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lettering_os_icon_v2 as L  # noqa: E402

L.GLIFOS = "2.1"
# posição x (px, fracionária) de cada letra; a parte fracionária é a fase sub-pixel da letra (como no SET? do JP: S na grade,
# E/T/? deslocados). ESCOLHER = posições da N2 (letras na grade, 1 px entre letras).
P = dict(tx=0.9, ty=0.85, pos={7: [0.0, 5.2, 10.2, 15.3, 21.0], 6: None}, q_larg=5, q_haste=2.65)


def glifo_v3(ch, H, w):
    if ch == "?" and H == 7:
        # medido no ? do SET? (D2 JP, caixa de 4 px): y0 barra; y1 ponta esquerda + lado direito; y2 lado direito;
        # y3 diagonal (x≈2,4); y4 haste (x≈1,7); y5 livre; y6 ponto (x≈1,5)
        a, b = 0.5, w - 0.5
        xh, xp = (1.75, 1.6) if w == 4 else (P["q_haste"], P["q_haste"] - 0.1)   # haste e ponto
        return [[(a, 1.35), (a + 0.6, 0.5), (b - 0.6, 0.5), (b, 1.1), (b, 2.3), (b - 1.0, 3.4), (xh, 4.0), (xh, 4.6)],
                [(xp, 6.45), (xp, 6.55)]]
    return L.glifo21(ch, H, w)


def rasterizar(texto, H, t, delta, gap=1, dy=0.0):
    """Como L.rasterizar, com pena elíptica (TX na horizontal, TY na vertical) e posições fracionárias (P['pos'][H])."""
    lw = dict(L.LARG[H])
    if H == 7:
        lw["?"] = P["q_larg"]
    if P["pos"][H] is None:                     # N2: letras na grade, 1 px entre elas
        xs0, x = [], 0.0
        for c in texto:
            xs0.append(x); x += lw[c] + gap
        x -= gap
    else:
        xs0 = list(P["pos"][H]); assert len(xs0) == len(texto), (texto, xs0)
        x = xs0[-1] + lw[texto[-1]]
    W = max(int(np.ceil(x)), P.get("larg_min", {}).get(H, 0))   # largura mínima da caixa: mantém a centragem (x inicial) da palavra
    SS = L.SS
    ys, xs = np.mgrid[0:H * SS, 0:(W + 2) * SS]
    px = (xs + 0.5) / SS - 1.0
    py = (ys + 0.5) / SS
    kx, ky = 1.0 / P["tx"], 1.0 / P["ty"]      # métrica da pena: dentro se hypot(dx/TX, dy/TY) ≤ 1/2
    dist = np.full(px.shape, 9e9)
    for c, x0 in zip(texto, xs0):
        for pl in glifo_v3(c, H, lw[c]):
            pts = [(xx + x0, yy + dy) for xx, yy in pl]
            if len(pts) == 2 and pts[0] == pts[1]:
                pts = [pts[0], (pts[0][0], pts[0][1] + 1e-3)]
            for (xa, ya), (xb, yb) in zip(pts[:-1], pts[1:]):
                # distância no espaço escalado (pena elíptica)
                ax, ay, bx, by = xa * kx, ya * ky, xb * kx, yb * ky
                qx, qy = px * kx, py * ky
                vx, vy = bx - ax, by - ay
                L2 = vx * vx + vy * vy
                u = np.clip(((qx - ax) * vx + (qy - ay) * vy) / max(L2, 1e-12), 0, 1)
                d = np.hypot(qx - ax - u * vx, qy - ay - u * vy)
                np.minimum(dist, d, out=dist)
    dentro = (dist <= 0.5).astype(float)
    cov = dentro.reshape(H, SS, W + 2, SS).mean((1, 3))
    return cov, W


L.rasterizar = rasterizar


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("disco", type=int); ap.add_argument("saida")
    ap.add_argument("--tx", type=float, default=P["tx"]); ap.add_argument("--ty", type=float, default=P["ty"])
    ap.add_argument("--pos-usar", default=",".join(map(str, P["pos"][7])))
    ap.add_argument("--pos-escolher", default="")
    ap.add_argument("--q-larg", type=int, default=P["q_larg"]); ap.add_argument("--q-haste", type=float, default=P["q_haste"])
    ap.add_argument("--larg-min-usar", type=int, default=0)
    ap.add_argument("--circulo-jp", action="store_true")
    a = ap.parse_args()
    P.update(q_larg=a.q_larg, q_haste=a.q_haste, larg_min={7: a.larg_min_usar})
    P.update(tx=a.tx, ty=a.ty, pos={7: [float(v) for v in a.pos_usar.split(",")],
                                    6: [float(v) for v in a.pos_escolher.split(",")] if a.pos_escolher else None})
    out, info = L.gerar(a.disco, "ESCOLHER", "USAR?", 1.0, 0.0, circulo_jp=a.circulo_jp)
    for i in info:
        print("  " + i)
    from PIL import Image
    base = np.array(Image.open(L.V6 / f"d{a.disco}_os_icon_v6.png").convert("RGBA"))
    print(f"D{a.disco} TX={a.tx} TY={a.ty} posições USAR?={P['pos'][7]} ESCOLHER={P['pos'][6] or 'N2'}: "
          f"cores {len(np.unique(out.reshape(-1, 4), axis=0))}; células 4–5 (USOU!!) = v6: {(out[160:] == base[160:]).all()}")
    Path(a.saida).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, "RGBA").save(a.saida)


if __name__ == "__main__":
    main()
