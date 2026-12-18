#!/usr/bin/env python3
"""Retomada 16/11 — menu principal (sg_title_select.gim.gz), diagnóstico na TEXTURA (só leitura).
Grade (imagens_texto.tela_titulo): 6 linhas (Continuar, Novo jogo, Instalar, Extras, Opções, Conexão de dados) × 4 colunas
(0 normal: preto + contorno branco; 1 selecionado: branco no pincel; 2 selecionado 2: verde D1 / laranja D2 no pincel;
3 desativado: cinza, só Continuar).
Por célula:
  * máscara do texto (por estado); no JP, kana × legenda inglesa separados pela projeção dos componentes no eixo
    perpendicular à escrita (2 grupos);
  * inclinação: linha de base (pés das colunas, ajuste robusto com rejeição de descendentes/acentos) — no JP, a da legenda
    inglesa (letras latinas); e eixo principal (momentos);
  * medidas com a inclinação DESFEITA: largura, altura total, altura da faixa principal (linhas com ≥ 25 % da tinta
    máxima), traço (2×distância à borda na crista, a 4×), cobertura (tinta ÷ caixa), nº de blocos (letras soltas).
  medir_titulo.py SAIDA.tsv ROTULO=PNG ...   (DISCO no rótulo: D1…/D2…)"""
import sys
import cv2
import numpy as np
from PIL import Image

LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COLS = [(0, 112), (112, 232), (232, 354), (354, 470)]
NOMES = ["Continuar", "Novo jogo", "Instalar", "Extras", "Opções", "Conexão de dados"]


def mascara(c, estado):
    rgb = c[..., :3].astype(float); al = c[..., 3] / 255
    lum = rgb.mean(-1); sat = rgb.max(-1) - rgb.min(-1)
    if estado == 0:   # preto com contorno branco
        return (al > 0.5) & (lum < 110)
    if estado == 1:   # branco no pincel preto
        return (al > 0.5) & (lum > 170) & (sat < 40)
    if estado == 2:   # colorido no pincel
        return (al > 0.5) & (sat > 60) & (lum > 60)
    return (al > 0.5) & (lum > 140) & (lum < 225) & (sat < 25)   # desativado: cinza


def reta(xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    if len(xs) < 4: return 0.0, np.ones(len(xs), bool)
    m = np.ones(len(xs), bool)
    for _ in range(4):
        p = np.polyfit(xs[m], ys[m], 1); r = ys - np.polyval(p, xs); s = np.std(r[m]) + 0.5
        m = np.abs(r) < 1.8 * s
    return float(-np.degrees(np.arctan(p[0]))), m


def base(t):
    ys, xs = np.nonzero(t)
    px, py = [], []
    for x in range(xs.min(), xs.max() + 1):
        c = np.nonzero(t[:, x])[0]
        if len(c): px.append(x); py.append(c.max())
    return reta(px, py)[0]


def eixo(t):
    ys, xs = np.nonzero(t)
    w, v = np.linalg.eigh(np.cov(np.vstack([xs - xs.mean(), ys - ys.mean()])))
    d = v[:, np.argmax(w)]; a = np.degrees(np.arctan2(-d[1], d[0]))
    return float(a - 180 if a > 90 else a + 180 if a < -90 else a)


def desgira(t, ang):
    h, w = t.shape
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -ang, 1.0)   # ang>0 = sobe para a direita → gira de volta
    big = cv2.resize(t.astype(np.float32), (w * 4, h * 4), interpolation=cv2.INTER_LINEAR)
    M4 = cv2.getRotationMatrix2D((w * 2, h * 2), -ang, 1.0)
    r = cv2.warpAffine(big, M4, (w * 4, h * 4), flags=cv2.INTER_LINEAR)
    return r   # 4×


def medidas(t4):
    b = t4 > 0.5
    ys, xs = np.nonzero(b)
    larg = (xs.max() + 1 - xs.min()) / 4; alt = (ys.max() + 1 - ys.min()) / 4
    prof = b.sum(1)
    faixa = np.nonzero(prof >= 0.25 * prof.max())[0]
    dt = cv2.distanceTransform(b.astype(np.uint8), cv2.DIST_L2, 5)
    cr = (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8)) - 1e-3) & (dt > 1)
    esp = 2 * dt[cr] / 4
    area = larg * alt
    cols = b[:, xs.min():xs.max() + 1].any(0)
    blocos = 1 + int(np.sum(np.diff(cols.astype(int)) == 1))
    return dict(larg=larg, alt=alt, faixa=(faixa.max() + 1 - faixa.min()) / 4, traco=float(np.median(esp)) if len(esp) else 0,
                cob=b.sum() / 16 / area if area else 0, blocos=blocos)


def separar_jp(t):
    """kana (em cima) × legenda inglesa (embaixo), pela projeção dos componentes no eixo perpendicular à escrita"""
    a = np.radians(eixo(t))
    n, lab, st, cen = cv2.connectedComponentsWithStats(t.astype(np.uint8), 8)
    comp = [i for i in range(1, n) if st[i, 4] >= 3]
    perp = np.array([-np.sin(a), -np.cos(a)])        # direção "para baixo" do texto
    proj = np.array([cen[i] @ perp for i in comp])
    c1, c2 = proj.min(), proj.max()
    for _ in range(20):
        g = np.abs(proj - c1) < np.abs(proj - c2)
        c1, c2 = proj[g].mean(), proj[~g].mean() if (~g).any() else c2
    cima = [comp[k] for k in range(len(comp)) if g[k]] if c1 < c2 else [comp[k] for k in range(len(comp)) if not g[k]]
    baixo = [i for i in comp if i not in cima]
    return np.isin(lab, cima), np.isin(lab, baixo)


def main():
    linhas = ["versao\tbotao\testado\tparte\tbase_graus\teixo_graus\tlarg\talt\tfaixa\ttraco\tcobertura\tblocos\tcentro"]
    for arg in sys.argv[2:]:
        rot, arq = arg.split("=", 1)
        a = np.array(Image.open(arq).convert("RGBA"))
        jp = "JP" in rot or "EN" in rot
        for li, (ya, yb) in enumerate(LINHAS):
            for ci, (xa, xb) in enumerate(COLS):
                c = a[ya:yb, xa:xb]
                t = mascara(c, ci)
                if t.sum() < 30: continue
                partes = [("principal", t)]
                if jp:
                    k, e = separar_jp(t)
                    partes = [("kana", k), ("ingles", e)]
                for nome, tt in partes:
                    if tt.sum() < 10: continue
                    bg = base(tt); ex = eixo(tt)
                    ang = bg if (nome != "kana") else ex
                    m = medidas(desgira(tt, ang))
                    ys, xs = np.nonzero(tt)
                    linhas.append("\t".join(str(v) for v in (rot, NOMES[li], ci, nome, f"{bg:+.1f}", f"{ex:+.1f}", f"{m['larg']:.1f}", f"{m['alt']:.1f}",
                                                            f"{m['faixa']:.1f}", f"{m['traco']:.2f}", f"{m['cob']:.2f}", m['blocos'],
                                                            f"({xa + xs.mean():.1f},{ya + ys.mean():.1f})")))
    open(sys.argv[1], "w").write("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
