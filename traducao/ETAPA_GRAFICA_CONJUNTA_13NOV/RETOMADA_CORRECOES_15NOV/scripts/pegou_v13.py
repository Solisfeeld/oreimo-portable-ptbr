#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v13: ajuste fino da v12 (mesmo desenho-mestre: letras da v11/ref5, condensação com hastes
preservadas em 50 %, mesma altura 44 px), com:
  * ESPAÇAMENTO PELO CONTORNO (ótico): cada letra encosta na anterior até a menor distância entre as FORMAS (linha a linha,
    não entre as caixas) = DIST px a 1× — some o "buraco" embaixo do bojo do P e entre as curvas, a distribuição fica
    uniforme e a palavra encurta sem estreitar letra;
  * parte da largura economizada compacta a palavra (LARG menor que os 118 da v12) e parte devolve largura às letras
    (condensação menor que a da v12);
  * POSIÇÃO pela MASSA da letra: centroide do preenchimento (sem contorno, sem sombra) = centroide do preenchimento do
    "Get!" do mesmo cut-in (x); faixa vertical do "Get!" (y, como na v12). Translação de px inteiros (geometria idêntica).

  pegou_v13.py SAIDA [--ks D1:5,D1:10,D2:113] [--alt 44] [--larg 115] [--dist 1.6] [--alfa 0.5]
"""
import argparse, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_v12 as v12  # noqa: E402
rp = v12.rp
HR = v12.HR
DIST = 1.6
MESTRE = v12.MESTRE


def partes(k, c, alfa):
    aj = json.loads(v12.AJUSTE.read_text()); G = v12._glifos()
    out = []
    for ch in "Pegou!":
        p = aj[ch]
        b, _ = v12.letra_hr(G[ch], p["sx"], p["sy"], k, c, alfa, condensa=(ch != "!"))
        ys = np.where(b.any(1))[0]; xs = np.where(b.any(0))[0]
        out.append((b[ys.min():ys.max() + 1, xs.min():xs.max() + 1], p["ty"] * k * HR + ys.min()))
    return out


def monta_otico(k, c, alfa, dist=None):
    """encosta cada letra na anterior até a menor distância entre as formas (linhas comuns) = dist px de 1×"""
    dist = DIST if dist is None else dist
    P = partes(k, c, alfa)
    topo0 = min(t for _, t in P); fundo = max(t + b.shape[0] for b, t in P)
    H = int(np.ceil(fundo - topo0)) + 2 * HR
    W = sum(b.shape[1] for b, _ in P) + 10 * HR
    img = np.zeros((H, W), np.uint8)
    dir_ = np.full(H, -10 ** 6)                       # borda direita acumulada por linha
    x_ant = 2 * HR
    pos = []
    for i, (b, t) in enumerate(P):
        y = int(round(t - topo0)) + HR
        esq = np.full(H, 10 ** 6)
        lin = np.where(b.any(1))[0]
        esq[y + lin] = b[lin].argmax(1)               # borda esquerda da letra (relativa ao x da letra)
        if i == 0:
            x = 2 * HR
        else:
            comuns = (dir_ > -10 ** 6) & (esq < 10 ** 6)
            # x mínimo tal que esq + x - dir ≥ dist·HR em todas as linhas comuns (e ±HR/2 de vizinhança vertical)
            viz = np.maximum.reduce([np.roll(dir_, s) for s in range(-HR // 2, HR // 2 + 1)])
            ok = (viz > -10 ** 6) & (esq < 10 ** 6)
            x = int(np.ceil(np.max(viz[ok] - esq[ok]) + dist * HR + 1)) if ok.any() else x_ant
        img[y:y + b.shape[0], x:x + b.shape[1]] |= b
        rr = np.where(b.any(1))[0]
        dir_[y + rr] = np.maximum(dir_[y + rr], x + b.shape[1] - 1 - np.argmax(b[rr, ::-1], axis=1))
        pos.append(x)
        x_ant = x + b.shape[1]
    return img


def mestre(alt, larg, alfa, dist, log=print):
    k = alt / 55.0
    for _ in range(12):
        lo, hi = 0.55, 1.0
        for _ in range(18):
            c = (lo + hi) / 2
            w1, h1 = v12.medidas_1x(v12.para_1x(monta_otico(k, c, alfa, dist)))
            if w1 > larg:
                hi = c
            else:
                lo = c
        c = lo
        img = monta_otico(k, c, alfa, dist)
        w1, h1 = v12.medidas_1x(v12.para_1x(img))
        if h1 == alt and w1 == larg:
            break
        if h1 != alt:
            k *= alt / h1
        else:
            k *= 1.0005
    log(f"mestre v13: {w1} × {h1} px; k {k:.4f}; condensação c = {c:.3f}; distância entre formas {dist} px")
    return img, dict(k=k, c=c, alt=h1, larg=w1, alfa=alfa, dist=dist)


def camada_v13(est, ESP_MIN, corte_haste, gancho, desce, Kx=4):
    m1 = MESTRE["m1"]; letra4 = MESTRE["m4"]
    ys, xs = np.where(est["miolo"])
    g_cx = xs.mean() + 0.5                                 # massa do preenchimento do Get! (sem contorno/sombra)
    gy0, gy1 = ys.min(), ys.max() + 1
    b = m1 >= 0.5
    yy, xx = np.where(b)
    m_cx = (m1 * np.arange(m1.shape[1])[None, :]).sum() / m1.sum() + 0.5     # massa (cobertura) do mestre
    bx0, bx1, by0, by1 = xx.min(), xx.max() + 1, yy.min(), yy.max() + 1
    esp, (dxs, dys, sg, _) = est["espessura"], est["sombra"]
    X = min((abs(X + m_cx - g_cx), X) for X in range(-10, 40) if X + bx0 >= esp and X + bx1 <= 128 - esp - dxs)[1]
    meio_get = (gy0 + gy1) / 2
    Y = min((abs(Y + (by0 + by1) / 2 - meio_get), -Y, Y) for Y in range(40, 110) if Y + by1 <= 128 - esp - dys)[2]
    cl = np.zeros((128, 128), np.float32)
    cl[Y:Y + m1.shape[0], X:X + m1.shape[1]] = m1
    K = v12.K
    L4 = np.zeros((128 * K, 128 * K), np.float32)
    L4[Y * K:Y * K + letra4.shape[0], X * K:X * K + letra4.shape[1]] = letra4
    dist = cv2.distanceTransform(((L4 < 0.5) * 255).astype(np.uint8), cv2.DIST_L2, 5)
    cf = np.maximum(cv2.resize(np.maximum(np.clip(esp * K - dist + 0.5, 0, 1), L4), (128, 128), interpolation=cv2.INTER_AREA), cl)
    bb = cl >= 0.5; yy, xx = np.where(bb)
    info = dict(X=X, Y=Y, letra_x=(int(xx.min()), int(xx.max() + 1)), letra_y=(int(yy.min()), int(yy.max() + 1)),
                massa_x=round(float((cl * np.arange(128)[None, :]).sum() / cl.sum() + 0.5), 2), massa_get_x=round(float(g_cx), 2))
    MESTRE.setdefault("pos", {})[est["k"]] = info
    MESTRE.setdefault("cl", {})[est["k"]] = cl
    return cl, cf, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--ks", default="D1:5,D1:10,D2:113")
    ap.add_argument("--alt", type=int, default=44); ap.add_argument("--larg", type=int, default=115)
    ap.add_argument("--dist", type=float, default=1.6); ap.add_argument("--alfa", type=float, default=0.5)
    a = ap.parse_args()
    img, par = mestre(a.alt, a.larg, a.alfa, a.dist)
    m1 = v12.para_1x(img)
    m4 = cv2.resize(np.pad(img.astype(np.float32), ((HR, HR), (HR, HR)))[:m1.shape[0] * HR, :m1.shape[1] * HR],
                    (m1.shape[1] * v12.K, m1.shape[0] * v12.K), interpolation=cv2.INTER_AREA)
    MESTRE.update(m1=m1, m4=m4, par=par)
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    np.save(sai / "mestre_1x.npy", m1)
    rp.camada = camada_v13
    for item in a.ks.split(","):
        disco, k = item.split(":")
        sys.argv = ["refazer_pegou.py", disco[1], str(sai / disco), "--ks", k, "--fonte", "nunito"]
        rp.main()
    np.savez_compressed(sai / "camadas_letra.npz", **{f"k{kk}": vv for kk, vv in MESTRE["cl"].items()})
    json.dump(dict(par={kk: float(vv) for kk, vv in par.items()}, pos={str(kk): vv for kk, vv in MESTRE["pos"].items()}),
              open(sai / "mestre.json", "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
