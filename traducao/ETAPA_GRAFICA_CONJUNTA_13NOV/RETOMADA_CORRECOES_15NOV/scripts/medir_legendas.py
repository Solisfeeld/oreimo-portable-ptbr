#!/usr/bin/env python3
"""Retomada 17/11 — menu principal: régua das LEGENDAS INGLESAS do JP (Continue, Install, Omake…) × palavra PT (só leitura).
Legenda: componentes brancos do estado selecionado (col. 1, letras brancas sobre a mancha) dentro de um retângulo da célula,
desgirada pela reta dos pés das letras; medidas a 4× (limiar 0,5) e devolvidas em px de 1×:
  alt_x   altura-x (faixa de linhas com ≥ 50 % da tinta máxima)        maius  altura da maiúscula/ascendente (bbox)
  haste   largura dos traços verticais (corridas horizontais na faixa central da altura-x, mediana)
  horiz   espessura dos traços horizontais (corridas verticais curtas, mediana)
  vao     vãos entre letras (colunas vazias na faixa da altura-x): mediana, mínimo e nº de pares encostados
  cob     tinta ÷ caixa"""
import cv2
import numpy as np
from PIL import Image

LINHAS = [(4, 56), (62, 118), (124, 187), (187, 244), (245, 302), (308, 364)]
COL1 = (112, 232)
# retângulo da legenda na célula do estado 1 (x0, y0, x1, y1) e nº de letras
LEGENDA = {"Continue": (0, (12, 25, 68, 44), 8), "Install": (2, (8, 40, 48, 66), 7), "Omake": (3, (26, 25, 70, 47), 5)}


def legenda(tex, nome):
    li, (x0, y0, x1, y1), n = LEGENDA[nome]
    c = tex[LINHAS[li][0]:LINHAS[li][1], COL1[0]:COL1[1]].astype(float)
    lum = c[..., :3].mean(-1) * c[..., 3] / 255                    # branco sobre preto
    v = np.clip((lum - 40) / (230 - 40), 0, 1)
    nb, lab, st, _ = cv2.connectedComponentsWithStats((v > 0.5).astype(np.uint8), 8)
    keep = np.zeros_like(v, bool)
    for i in range(1, nb):
        x, y, w, h, a = st[i]
        if x >= x0 and y >= y0 and x + w <= x1 and y + h <= y1 and a >= 2:
            keep |= cv2.dilate((lab == i).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    return v * keep


def angulo(m):
    nb, lab, st, _ = cv2.connectedComponentsWithStats((m > 0.5).astype(np.uint8), 8)
    xs, ys = [], []
    for i in range(1, nb):
        if st[i, 4] < 6: continue
        yy, xx = np.nonzero(lab == i)
        for x in np.unique(xx):
            xs.append(x); ys.append(yy[xx == x].max())
    xs, ys = np.array(xs, float), np.array(ys, float)
    msk = np.ones(len(xs), bool)
    for _ in range(5):
        p = np.polyfit(xs[msk], ys[msk], 1); r = ys - np.polyval(p, xs)
        msk = r > -1.5          # descarta pontos acima da base (curvas/ letras que não tocam a base)
    return float(np.degrees(np.arctan(p[0])))


def desgira(m, ang, K=4):
    h, w = m.shape
    big = cv2.resize(m.astype(np.float32), (w * K, h * K), interpolation=cv2.INTER_LINEAR)
    pad = cv2.copyMakeBorder(big, 40, 40, 40, 40, cv2.BORDER_CONSTANT, 0)
    M = cv2.getRotationMatrix2D((pad.shape[1] / 2, pad.shape[0] / 2), ang, 1.0)
    return cv2.warpAffine(pad, M, (pad.shape[1], pad.shape[0]), flags=cv2.INTER_LINEAR)


def corridas(v):
    r, n = [], 0
    for b in v:
        if b: n += 1
        elif n: r.append(n); n = 0
    if n: r.append(n)
    return r


def medir(m, ang=0.0, K=4, letras=None):
    b = desgira(m, ang, K) > 0.5 if ang or True else None
    ys, xs = np.nonzero(b); b = b[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    prof = b.sum(1); fx = np.nonzero(prof >= 0.5 * prof.max())[0]
    ya, yb = fx.min(), fx.max()
    meio = b[ya + (yb - ya) // 3: yb - (yb - ya) // 3 + 1]
    hastes = [r for row in meio for r in corridas(row)]
    horiz = [r for col in b[ya:yb + 1].T for r in corridas(col) if r < 0.6 * (yb - ya + 1)]
    cols = b[ya:yb + 1].any(0)
    vaos = corridas(~cols)
    vaos = vaos[1:-1] if len(vaos) > 2 else [] if not cols[0] else vaos
    vaos = [v for v in corridas(~cols)]
    # vãos internos (entre o 1º e o último bloco)
    ini = np.argmax(cols); fim = len(cols) - np.argmax(cols[::-1])
    vaos = corridas(~cols[ini:fim])
    blocos = len(corridas(cols[ini:fim]))
    d = dict(maius=b.shape[0] / K, alt_x=(yb - ya + 1) / K, larg=b.shape[1] / K,
             haste=float(np.median(hastes)) / K, horiz=float(np.median(horiz)) / K,
             vao_med=float(np.median(vaos)) / K if vaos else 0.0, vao_min=min(vaos) / K if vaos else 0.0,
             blocos=blocos, cob=float(b.sum()) / b.size)
    if letras: d["encostados"] = max(0, letras - blocos)
    return d


def fmt(d):
    return (f"maiúsc {d['maius']:4.1f}  alt-x {d['alt_x']:4.1f}  larg {d['larg']:5.1f}  haste {d['haste']:4.2f}  horiz {d['horiz']:4.2f}  "
            f"vão med {d['vao_med']:4.2f} mín {d['vao_min']:4.2f}  blocos {d['blocos']}" + (f" (encostados {d['encostados']})" if 'encostados' in d else "")
            + f"  cob {d['cob']:.2f}")


if __name__ == "__main__":
    import sys
    for d in (1, 2):
        tex = np.array(Image.open(f"/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/png/d{d}/jp/"
                                  "image_title__image_title__sg_title_select.gim.gz.png").convert("RGBA"))
        for nome in LEGENDA:
            m = legenda(tex, nome); a = angulo(m)
            print(f"D{d} {nome:9s} ângulo {a:+5.1f}°  " + fmt(medir(m, a, letras=LEGENDA[nome][2])))
            if len(sys.argv) > 1:
                Image.fromarray((m * 255).astype(np.uint8)).resize((m.shape[1] * 6, m.shape[0] * 6), Image.NEAREST).save(f"{sys.argv[1]}/leg_{nome}_d{d}.png")


def vaos_opticos(m, ang=0.0, K=4):
    """vão visual entre letras SEM limiar: perfil do máximo de tinta por coluna na faixa da altura-x (desgirado); cada vale
    (< 0,9) entre dois blocos de tinta vale Σ(1 − máx)/K px. Devolve a lista de vales (px) da esquerda para a direita."""
    g = desgira(m, ang, K)
    b = g > 0.5
    ys, xs = np.nonzero(b); g = g[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; b = b[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    prof = b.sum(1); fx = np.nonzero(prof >= 0.5 * prof.max())[0]
    cm = g[fx.min():fx.max() + 1].max(0)
    out, acc, dentro = [], 0.0, False
    for v in cm:
        if v < 0.9:
            acc += 1 - v; dentro = True
        elif dentro:
            out.append(acc / K); acc = 0.0; dentro = False
    return out


def palavra_pt(tex, li, col=1):
    """palavra PT inteira do estado 1 (branco) ou 0 (preto) da célula"""
    xa, xb = [(0, 112), (112, 232), (232, 354), (354, 470)][col]
    c = tex[LINHAS[li][0]:LINHAS[li][1], xa:xb].astype(float)
    if col == 1:
        lum = c[..., :3].mean(-1) * c[..., 3] / 255
        return np.clip((lum - 40) / (230 - 40), 0, 1)
    al = c[..., 3] / 255; lum = c[..., :3].mean(-1)
    return np.clip((200 - lum) / (200 - 40), 0, 1) * al
