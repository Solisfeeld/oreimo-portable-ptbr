#!/usr/bin/env python3
"""CG301A — construção MANUAL dos glifos que faltam ("a", "s") — ESTUDO (21/11). Nada é integrado; nenhuma arte final é gerada aqui.
Método (desenho de tipos, não escalonamento de bitmap):
  * cada letra = ESQUELETO (spline Catmull-Rom por pontos) traçado com PENA ELÍPTICA (largura horizontal wx, vertical wy) em 16× de
    superamostragem; cobertura do pixel = média das subamostras (antisserrilhado por área);
  * terminais em corte horizontal (como no e, S e r originais) = cortes limitados a uma janela (x e y);
  * PENA calibrada no "o" original do próprio CG301A: wx 6,0 × wy 4,5 → erro médio 0,023 / máx 0,50 por pixel (busca em grade, 21/11);
  * ESQUELETO DO S ajustado ponto a ponto ao "S" original (mesma pena) — prova de que o método reproduz a letra da fonte;
  * "s" = o MESMO esqueleto do S levado à caixa das minúsculas (altura e largura das minúsculas), com a MESMA pena: o traço continua com a
    espessura da fonte (reduzir o bitmap do S afinaria o traço — não é feito);
  * "a" de dois andares com medidas do próprio original: haste direita na posição/largura da haste do "u"; arco superior com a altura e a
    espessura do topo do "o"; terminal superior esquerdo em corte horizontal; bojo com a base do "o"; a barra de cima do bojo com pena mais
    baixa (como nas grotescas black, senão os dois miolos não cabem em 16 px).
Coordenadas locais das letras novas: y_local = y − 115 (topo das minúsculas y 123 → 8; linha de base y 138 → 23); x_local 0..17.
Saída: candidatas/_testes_CG30x/cg301a_glifos/glifos.npz + calibracao.json
  build/venv/bin/python cg301a_glifos.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402

SS = 16
VERDE = np.array([139, 213, 38.0])
DEST = C.TST / "cg301a_glifos"
WX, WY = 6.0, 4.5          # pena calibrada no "o" original


def original_w():
    a = np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")).astype(float)
    return np.clip(((a - VERDE) / (255 - VERDE)).mean(-1), 0, 1)


def catmull(pts, n=40):
    pts = np.array(pts, float); P = np.vstack([pts[0], pts, pts[-1]]); out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(pts[-1]); return np.array(out)


def tracar(caminhos, caixa, cortes=()):
    """caminhos: [(pontos, wx, wy)]; caixa = (x0, y0, x1, y1); cortes: (x_min, x_max, y_min, y_max) = retângulo removido"""
    x0, y0, x1, y1 = caixa
    xs = (np.arange((x1 - x0) * SS) + 0.5) / SS + x0; ys = (np.arange((y1 - y0) * SS) + 0.5) / SS + y0
    XX, YY = np.meshgrid(xs, ys); m = np.zeros(XX.shape, bool)
    for pts, wx, wy in caminhos:
        for px, py in catmull(pts):
            i0 = max(0, int((py - wy / 2 - y0) * SS) - 1); i1 = min(m.shape[0], int((py + wy / 2 - y0) * SS) + 2)
            j0 = max(0, int((px - wx / 2 - x0) * SS) - 1); j1 = min(m.shape[1], int((px + wx / 2 - x0) * SS) + 2)
            if i0 < i1 and j0 < j1:
                m[i0:i1, j0:j1] |= ((XX[i0:i1, j0:j1] - px) / (wx / 2)) ** 2 + ((YY[i0:i1, j0:j1] - py) / (wy / 2)) ** 2 <= 1
    for xa, xb, ya, yb in cortes:
        m &= ~((XX >= xa) & (XX <= xb) & (YY >= ya) & (YY <= yb))
    return m.reshape(y1 - y0, SS, x1 - x0, SS).mean((1, 3))


# esqueleto do S maiúsculo (coordenadas de pixel da textura), do terminal superior direito ao inferior esquerdo
S_PTS = [(224.3, 124.6), (223.8, 121.0), (221.0, 119.4), (217.5, 119.2), (214.0, 119.6), (212.0, 121.6), (212.3, 124.2), (214.5, 126.0),
         (218.5, 127.8), (222.5, 129.6), (224.3, 132.3), (223.3, 135.2), (220.0, 136.7), (216.5, 136.8), (213.0, 135.8), (211.6, 133.5),
         (211.5, 131.0)]
S_CORTES = [(219.5, 230.0, 124.0, 127.0), (205.0, 217.5, 128.0, 131.6)]      # corte horizontal dos dois terminais


def ajustar_S(W):
    caixa = (208, 115, 229, 141); alvo = W[115:141, 208:229].copy(); alvo[:, -1] = np.minimum(alvo[:, -1], 0)   # col. 228 = vizinho "t"
    pts = [list(p) for p in S_PTS]; cortes = [list(c) for c in S_CORTES]
    def e():
        return float(np.abs(tracar([(pts, WX, WY)], caixa, cortes) - alvo).mean())
    atual = e(); hist = [round(atual, 4)]
    for passo in (0.5, 0.25):
        for _ in range(2):
            for i in range(len(pts)):
                for k in (0, 1):
                    for d in (passo, -passo):
                        pts[i][k] += d; novo = e()
                        if novo < atual - 1e-6:
                            atual = novo; break
                        pts[i][k] -= d
            for i in range(len(cortes)):
                k = 3 if i == 0 else 2           # y do corte (borda do terminal)
                for d in (passo, -passo):
                    cortes[i][k if i == 1 else 2] += d; novo = e()
                    if novo < atual - 1e-6:
                        atual = novo; break
                    cortes[i][k if i == 1 else 2] -= d
            hist.append(round(atual, 4))
    c = tracar([(pts, WX, WY)], caixa, cortes)
    return pts, cortes, c, alvo, dict(erro_medio=round(atual, 4), erro_max=round(float(np.abs(c - alvo).max()), 3), historico=hist)


def construir_s(pts_S, cortes_S):
    """s = esqueleto do S na caixa das minúsculas; MESMA pena. Topo/fundo do traço como no "o" (centro do traço em y 125,4 / 136,8)"""
    ys = np.array([p[1] for p in pts_S]); xs = np.array([p[0] for p in pts_S])
    ytop, ybot = ys.min(), ys.max(); xc = (xs.min() + xs.max()) / 2
    alvo_top, alvo_bot = 125.4 - 115, 136.8 - 115; escy = (alvo_bot - alvo_top) / (ybot - ytop); escx = 0.78; cx_local = 8.0
    f = lambda x, y: ((x - xc) * escx + cx_local, (y - ytop) * escy + alvo_top)
    pts = [f(x, y) for x, y in pts_S]
    cortes = []
    for xa, xb, ya, yb in cortes_S:
        (xa2, ya2), (xb2, yb2) = f(xa, ya), f(xb, yb); cortes.append((min(xa2, xb2), max(xa2, xb2), min(ya2, yb2), max(ya2, yb2)))
    return tracar([(pts, WX, WY)], (0, 0, 17, 26), cortes), dict(escala_y=round(float(escy), 3), escala_x=escx, pena=[WX, WY])


def construir_a():
    haste = [(13.0, 10.6), (13.0, 25.0)]                                   # haste direita (eixo x 13 = haste do "u" em 15 px de largura)
    arco = [(3.6, 12.9), (4.3, 11.2), (7.4, 10.55), (10.4, 10.6), (12.6, 11.6), (13.0, 13.4)]   # topo: centro do traço em y 125,6
    bojo_topo = [(13.0, 15.8), (9.5, 15.6), (6.0, 16.0)]                    # barra de cima do bojo (pena mais baixa: 3,0)
    bojo = [(6.0, 16.0), (4.0, 17.5), (3.6, 19.6), (4.4, 21.5), (6.9, 22.2), (10.0, 21.9), (12.8, 20.6)]   # base com pena 4,2
    cortes = [(0.0, 6.6, 13.0, 15.0),            # terminal superior esquerdo: corte horizontal em y 128 (local 13)
              (9.5, 17.0, 24.0, 26.0)]           # pé da haste: corte horizontal na linha de base (y 139 = borda de baixo da linha 138)
    return tracar([(haste, WX, WY), (arco, WX, WY), (bojo_topo, WX, 3.0), (bojo, WX, 4.2)], (0, 0, 17, 26), cortes), \
        dict(haste="x local 13 (como a haste direita do u)", arco_y="centro 125,6 (topo do o)", terminal="corte em y 128",
             bojo="barra de cima pena 6,0×3,0; base pena 6,0×4,2 (vãos internos de 2 linhas, como os do e)", pena=[WX, WY])


def mostra(nome, c, y0=0):
    print(nome)
    for y in range(c.shape[0]):
        linha = "".join(str(min(9, int(round(v * 9)))) if v > 0.02 else "." for v in c[y])
        if linha.strip("."):
            print(f"  {y0 + y:3d}", linha)


def main():
    DEST.mkdir(parents=True, exist_ok=True); W = original_w()
    pts, cortes, c_S, alvoS, infoS = ajustar_S(W); print("S ajustado:", infoS)
    s_cov, info_s = construir_s(pts, cortes); a_cov, info_a = construir_a()
    np.savez(DEST / "glifos.npz", a=a_cov, s=s_cov, S_calibrado=c_S)
    json.dump(dict(pena=dict(wx=WX, wy=WY, calibrada_no="o original: erro médio 0,023, máx 0,50"), S=dict(**infoS, pontos=pts, cortes=cortes),
                   s=info_s, a=info_a), open(DEST / "calibracao.json", "w"), indent=1, ensure_ascii=False)
    print("S original × S traçado:")
    for y in range(alvoS.shape[0]):
        print(f"  {115 + y:3d}", "".join(str(min(9, int(round(v * 9)))) if v > 0.02 else "." for v in alvoS[y]), "  ",
              "".join(str(min(9, int(round(v * 9)))) if v > 0.02 else "." for v in c_S[y]))
    mostra("a (y real)", a_cov, 115); mostra("s (y real)", s_cov, 115)


if __name__ == "__main__":
    main()
