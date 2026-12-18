#!/usr/bin/env python3
"""Retomada 16/11 — "Pegou!" v9: LETTERING a partir do desenho do Mike no Figma ("Peguei!", _trabalho/pegou_v5/ref4_figma_mike.png).
Sem fonte: P, e, g, u e ! são os contornos do próprio desenho (preenchimento verde, com a transição suave da borda como
alfa); o "o" — que não existe no desenho — é construído a partir do "u" dele (metade esquerda espelhada → curva de baixo
completa; curva de baixo espelhada para cima → topo), herdando hastes, curvatura e miolo. Posições verticais e espaçamento
do próprio desenho. A palavra entra no gerador aprovado (refazer_pegou.camada / main): encaixe, contorno, sombra e degradê
do jogo. Amostra isolada.

  pegou_v9.py SAIDA [--ks D1:5,D1:10,D2:113] [--alarga L,R] [--altura F]
"""
import argparse, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import refazer_pegou as rp  # noqa: E402

REF = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/pegou_v5/ref4_figma_mike.png")
BASE_SRC = 121          # linha de base do desenho (pé do P; e/u/o descem 1–2 px de compensação ótica, como no desenho)
GLIFOS = {}


def _extrai():
    a = np.array(Image.open(REF).convert("RGB")).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    nucleo = ((g - r > 25) & (g - b > 35)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(nucleo, 8)
    comps = sorted([i for i in range(1, n) if st[i, 4] > 40], key=lambda i: st[i, 0])
    # alfa do preenchimento: verde → 1, branco do contorno → 0 (canal azul: verde ≈ 20–50, branco 255)
    alfa = np.clip((235 - b) / 190, 0, 1)
    def recorte(ids):
        m = np.isin(lab, ids).astype(np.uint8)
        zona = cv2.dilate(m, np.ones((5, 5), np.uint8)) > 0          # só a vizinhança da letra (nada da sombra)
        al = np.where(zona, alfa, 0)
        ys, xs = np.where(al > 0.02)
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        return al[y0:y1, x0:x1], x0, y0
    nomes = ["P", "e", "g", "u", "e2", "i_ponto", "i", "!", "!ponto"]
    c = dict(zip(nomes, comps))
    out = {k: recorte([c[k]]) for k in ("P", "e", "g", "u")}
    out["!"] = recorte([c["!"], c["!ponto"]])
    # "o" a partir do "u": metade esquerda espelhada (tira o esporão da direita) e curva de baixo espelhada para cima
    u, ux0, uy0 = out["u"]
    h, w = u.shape
    # largura do "u" sem o esporão: a haste esquerda + o miolo + a haste direita medidas na metade de cima
    meio = w // 2
    esq = u[:, :meio + 1]
    larg = np.concatenate([esq, esq[:, ::-1][:, 1:]], axis=1)       # simétrico (curva de baixo completa)
    metade = h // 2
    baixo = larg[h - metade:]
    o = np.concatenate([baixo[::-1], baixo], axis=0)                  # topo = curva de baixo espelhada
    out["o"] = (o, ux0, uy0 + h - o.shape[0])                          # mesma linha de base do "u"
    return out


def palavra_figma(espaco, corte_haste, gancho, texto="Pegou!"):
    """mesma interface de refazer_pegou.palavra: máscara grande (float 0–1), linha de base, info"""
    if not GLIFOS:
        GLIFOS.update(_extrai())
    PT = rp.PT
    s = 0.70 * PT / 88.0                                  # altura do P do desenho (88 px) → ≈ maiúscula a PT
    base = PT * 3 // 2
    gaps_src = {("P", "e"): 2, ("e", "g"): 4, ("g", "o"): 5, ("o", "u"): 5, ("u", "!"): 7}   # espaçamento do desenho
    canv = []
    x = PT // 4
    H = PT * 2
    W = int(PT * 4 + espaco * 8)
    big = np.zeros((H, W), np.float32)
    ant = None
    for ch in texto:
        g, gx0, gy0 = GLIFOS[ch]
        gs = cv2.resize(g, (max(1, int(round(g.shape[1] * s))), max(1, int(round(g.shape[0] * s)))), interpolation=cv2.INTER_CUBIC)
        gs = np.clip(cv2.GaussianBlur(gs, (0, 0), s * 0.35), 0, 1)
        if ant is not None:
            x += gaps_src.get((ant, ch), 4) * s + espaco
        y = int(round(base - (BASE_SRC - gy0) * s))
        xi = int(round(x))
        big[y:y + gs.shape[0], xi:xi + gs.shape[1]] = np.maximum(big[y:y + gs.shape[0], xi:xi + gs.shape[1]], gs)
        x += gs.shape[1]
        ant = ch
    return big, base, {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--ks", default="D1:5,D1:10,D2:113")
    ap.add_argument("--alarga", default="7,7"); ap.add_argument("--altura", default="1.0")
    a = ap.parse_args()
    sai = Path(a.saida); sai.mkdir(parents=True, exist_ok=True)
    rp.palavra = palavra_figma
    for item in a.ks.split(","):
        disco, k = item.split(":")
        sys.argv = ["refazer_pegou.py", disco[1], str(sai / disco), "--ks", k, "--fonte", "nunito", "--alarga", a.alarga, "--altura", a.altura]
        rp.main()


if __name__ == "__main__":
    main()
