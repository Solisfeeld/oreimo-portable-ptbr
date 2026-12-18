#!/usr/bin/env python3
"""os_icon — lettering ESCOLHER / USAR? (e ESCOLHA), 2ª rodada de CANDIDATAS (complemento do Mike, 06/12/2026). NÃO vigente.

Modelo de construção MEDIDO no SELECT/SET? do JP (D1 e D2):
  1. tinta = texto antisserrilhado (cobertura c ∈ [0,1]), traço ≈1 px com posição sub-pixel (hastes do JP: 70/38, 94/7, 89/26…);
  2. placa = DILATAÇÃO EM TONS DE CINZA da tinta: alfa_placa = f(máximo de c na vizinhança 3×3), com f medida no JP de cada disco
     (D2: viz. 0,3–0,5 → 0,35; 0,5–0,7 → 0,56; ≥0,7 → opaca; D1 mais macio) — é daí que vêm a borda de 1 px, os vazados (onde não há
     tinta a ≤1 px a placa some) e as transições suaves de transparência ("embaçado" da textura);
  3. cor = branco·c + cor_da_placa·(1−c) (sem halo claro fora da placa);
  4. sombra = alfa da placa deslocado (+1,+1) × alfa da sombra do JP do disco, com a cor da sombra do JP, por baixo.
Os glifos são desenhados como TRAÇOS VETORIAIS (linhas centrais) e rasterizados por distância a 16× com redução por média
(antisserrilhado real); a espessura t e o deslocamento sub-pixel δ das hastes são parâmetros — é assim que se afina o peso sem
diminuir a altura nem a largura das letras.
Calibração: o mesmo motor desenha "SELECT" e "SET?" para comparação com o original (folhas).

Uso: lettering_os_icon_v2.py DISCO(1|2) TEXTO_SELECT TEXTO_SET ESPESSURA DELTA SAIDA.png [--circulo-jp] [--glifos 2.1] [--aberta]
  --glifos 2.1: S/C/R/? redesenhados (revisão de 06/12); sem a opção = glifos 2.0 (reproduz as CAND2 N1–N3)
  --aberta: U/A/R com 5 px (só nas células de 7 linhas: USAR?)
  --circulo-jp: círculos das células 0–3 copiados do JP do disco (só faz sentido no D2; USOU!! continua = v6)
  ex.: lettering_os_icon_v2.py 2 ESCOLHER USAR? 0.9 0.0 saida.png
"""
import glob
import sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
ETAPA = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
V6 = ETAPA / "RETOMADA_CORRECOES_15NOV/recursos"
SS = 16
NIV = 12    # níveis de cobertura/alfa por canal na zona do rótulo (limita as cores da paleta)
# f(máximo de cobertura vizinha) -> alfa da placa, medida no JP (medianas por faixa; ver LEIA-ME)
F_PLACA = {2: ([0, 0.10, 0.40, 0.60, 0.72, 1.0], [0, 0, 0.35, 0.56, 0.97, 1.0]),
           1: ([0, 0.05, 0.10, 0.22, 0.40, 0.60, 0.72, 1.0], [0, 0.2, 0.42, 0.60, 0.73, 0.94, 0.98, 1.0])}
# zonas (linha do topo das maiúsculas, altura) na textura 64×240: células 0/1 = SELECT, 2/3 = SET?
ZONAS_SEL = (31, 71)
ZONAS_SET = (110, 150)


# ---------- glifos: lista de polilinhas (x, y) em px; caixa 0..w × 0..H; linhas centrais a 0,5 da borda ----------
def glifo(ch, H, w):
    r = 0.85                     # corte das curvas (raio aproximado)
    a, b = 0.5, w - 0.5          # x das hastes esquerda/direita
    top, bot = 0.5, H - 0.5
    m6 = H / 2.0 - 0.5 if H == 6 else 3.5          # barra do meio (linha 2 no SELECT, 3 no SET?)
    if ch == "E":
        return [[(a, top), (a, bot)], [(a, top), (b, top)], [(a, m6), (b - 0.6, m6)], [(a, bot), (b, bot)]]
    if ch == "L":
        return [[(a, top), (a, bot), (b, bot)]]
    if ch == "H":
        return [[(a, top), (a, bot)], [(b, top), (b, bot)], [(a, m6), (b, m6)]]
    if ch == "C":
        return [[(b, top + 0.55), (b - r, top), (a + r, top), (a, top + r), (a, bot - r), (a + r, bot), (b - r, bot),
                 (b, bot - 0.55)]]
    if ch == "O":
        return [[(a + r, top), (b - r, top), (b, top + r), (b, bot - r), (b - r, bot), (a + r, bot), (a, bot - r), (a, top + r),
                 (a + r, top)]]
    if ch == "U":
        return [[(a, top), (a, bot - r), (a + r, bot), (b - r, bot), (b, bot - r), (b, top)]]
    if ch == "A":
        mA = H - 2.5 if H == 7 else 3.5
        return [[(a, bot), (a, top + r), (a + r, top), (b - r, top), (b, top + r), (b, bot)], [(a, mA), (b, mA)]]
    if ch == "R":
        mR = 3.5 if H == 7 else 2.5
        return [[(a, bot), (a, top), (b - r, top), (b, top + r), (b, mR - r), (b - r, mR), (a, mR)],
                [(b - 1.4, mR), (b, bot)]]
    if ch == "S":
        mid = H / 2.0
        return [[(b, top + 0.6), (b - r, top), (a + r, top), (a, top + r), (a, mid - 1.0), (a + 0.6, mid - 0.4),
                 (b - 0.6, mid + 0.4), (b, mid + 1.0), (b, bot - r), (b - r, bot), (a + r, bot), (a, bot - 0.6)]]
    if ch == "T":
        return [[(0.5, top), (w - 0.5, top)], [(w / 2.0, top), (w / 2.0, bot)]]
    if ch == "?":
        return [[(a, top + r), (a + r, top), (b - r, top), (b, top + r), (b, 2.1), (b - 0.7, 2.8), (a + 1.2, 3.5),
                 (a + 1.2, H - 2.6)], [(a + 1.2, bot - 0.25), (a + 1.2, bot + 0.05)]]
    raise KeyError(ch)


GLIFOS = "2.0"     # "2.1": S/C/R/? redesenhados sobre o centro dos pixels (revisão de 06/12; o 2.0 fica como controle)
ABERTA = False     # True: U/A/R com 5 px no USAR? (contraformas de 3 px -> vazados naturais pela regra do JP)


def glifo21(ch, H, w):
    a, b = 0.5, w - 0.5
    top, bot = 0.5, H - 0.5
    if ch == "S":   # espinha em linha de pixel: barra do meio na linha 2 (6 linhas) ou 3 (7 linhas); bojo inferior maior
        m = 2.5 if H == 6 else 3.5
        k = 0.7
        return [[(b, top + 0.3), (b - k, top), (a + k, top), (a, top + k), (a, m - k), (a + k, m), (b - k, m), (b, m + k),
                 (b, bot - k), (b - k, bot), (a + k, bot), (a, bot - 0.3)]]
    if ch == "C":   # braços terminam na horizontal (sem gancho: o gancho fazia o C ler como G)
        r = 0.85
        return [[(b, top), (a + r, top), (a, top + r), (a, bot - r), (a + r, bot), (b, bot)]]
    if ch == "R" and H == 7:   # bojo nas linhas 0–3; perna: coluna b−1 na linha 4, coluna b nas linhas 5–6
        r, mR = 0.85, 3.5
        return [[(a, bot), (a, top), (b - r, top), (b, top + r), (b, mR - r), (b - r, mR), (a, mR)],
                [(b - 1.0, mR), (b - 1.0, mR + 1.0), (b, mR + 2.0), (b, bot)]]
    if ch == "?" and H == 7:   # forma clássica de fonte de pixel: gancho, lateral direita, diagonal de 45° descendo para a
        # esquerda sobre o centro dos pixels, haste e ponto na coluna 1 (com a haste na coluna 2 o ? lia como 7 em tamanho real)
        x = a + 1.0
        return [[(a, 1.9), (a, 1.2), (a + 0.7, top), (b - 0.7, top), (b, 1.2), (b, 2.5), (b - 1.0, 3.5), (x, 4.5)],
                [(x, 6.3), (x, 6.5)]]
    return glifo(ch, H, w)


LARG = {6: {"E": 4, "S": 3, "C": 4, "O": 4, "L": 3, "H": 4, "A": 4, "R": 4, "T": 3},
        7: {"U": 4, "S": 4, "A": 4, "R": 4, "?": 4, "E": 4, "T": 5}}


def rasterizar(texto, H, t, delta, gap=1, dy=0.0):
    """Cobertura (H × W) do texto; t = espessura do traço (px); delta = deslocamento sub-pixel horizontal das letras."""
    lw = dict(LARG[H])
    if ABERTA and H == 7:
        lw.update(U=5, A=5, R=5)
    desenha = glifo21 if GLIFOS == "2.1" else glifo
    W = sum(lw[c] for c in texto) + gap * (len(texto) - 1)
    ys, xs = np.mgrid[0:H * SS, 0:(W + 2) * SS]
    px = (xs + 0.5) / SS - 1.0       # 1 px de folga à esquerda (o AA pode sair da caixa)
    py = (ys + 0.5) / SS
    dist = np.full(px.shape, 9e9)
    x0 = 0.0
    for c in texto:
        for pl in desenha(c, H, lw[c]):
            pts = [(x + x0 + delta, y + dy) for x, y in pl]
            if len(pts) == 2 and pts[0] == pts[1]:
                pts = [pts[0], (pts[0][0], pts[0][1] + 1e-3)]
            for (xa, ya), (xb, yb) in zip(pts[:-1], pts[1:]):
                vx, vy = xb - xa, yb - ya
                L2 = vx * vx + vy * vy
                u = np.clip(((px - xa) * vx + (py - ya) * vy) / L2, 0, 1)
                d = np.hypot(px - xa - u * vx, py - ya - u * vy)
                np.minimum(dist, d, out=dist)
        x0 += lw[c] + gap
    dentro = (dist <= t / 2.0).astype(float)
    cov = dentro.reshape(H, SS, W + 2, SS).mean((1, 3))
    return cov, W        # cov tem W+2 colunas; a coluna 1 corresponde a x=0 do texto


def compor(cel_jp, base_cel, cov, linha_cap, centro_x, disco, cor_placa, cor_sombra, a_sombra):
    """Zona do rótulo de UMA célula (40×64): mantém o círculo (linhas < linha_cap−1) da base; recompõe tinta/placa/sombra."""
    out = base_cel.astype(float).copy()
    H, Wc = cov.shape
    ink = np.zeros((40, 64))
    x_ini = int(round(centro_x - (Wc - 2 - 1) / 2.0)) - 1
    x_ini = max(x_ini, 0)            # a tinta começa em x ≥ 1, para caber a placa de 1 px (ESCOLHER: 37 px)
    for y in range(H):
        for x in range(Wc):
            X = x_ini + x
            if 0 <= X < 64 and linha_cap + y < 40:
                ink[linha_cap + y, X] = cov[y, x]
    # placa = dilatação em tons de cinza da tinta, mapeada pela curva medida no JP do disco
    from scipy.ndimage import maximum_filter
    ink = np.round(ink * NIV) / NIV          # níveis discretos (paleta P8 ≤ 256 cores na textura inteira)
    mx = maximum_filter(ink, size=3, mode="constant")
    xp, fp = F_PLACA[disco]
    P = np.round(np.interp(mx, xp, fp) * NIV) / NIV
    P = np.maximum(P, ink)
    S = np.zeros_like(P)
    S[1:, 1:] = P[:-1, :-1] * a_sombra
    # limpa a faixa do rótulo antigo (da linha_cap−1 para baixo), preservando o círculo/ponte acima
    lim = linha_cap - 1
    reg = np.zeros((40, 64), bool)
    reg[lim:, :44] = True
    velho = out.copy()
    out[reg] = [255, 255, 255, 0]
    # camada 1 (tinta + placa)
    A1 = P
    C1 = np.where(A1[..., None] > 0, (255.0 * ink[..., None] + cor_placa[None, None, :3] * (A1 - ink)[..., None])
                  / np.maximum(A1, 1e-6)[..., None], 255.0)
    # composição: camada 1 sobre a sombra
    A = A1 + S * (1 - A1)
    C = np.where(A[..., None] > 0, (C1 * A1[..., None] + cor_sombra[None, None, :3] * (S * (1 - A1))[..., None])
                 / np.maximum(A, 1e-6)[..., None], 255.0)
    novo = np.concatenate([C, (A * 255)[..., None]], -1)
    # a linha lim (ponte com o círculo): o que já era opaco na base fica; o novo entra por cima (máximo de alfa)
    for y in range(lim, 40):
        for x in range(44):
            if y == lim and velho[y, x, 3] > novo[y, x, 3]:
                out[y, x] = velho[y, x]
            else:
                out[y, x] = novo[y, x] if novo[y, x, 3] > 0 else [255, 255, 255, 0]
    return np.clip(out.round(), 0, 255).astype(np.uint8), ink


def cores_jp(J, cel, linha_cap):
    c = J[cel * 40:(cel + 1) * 40].astype(float)
    band = c[linha_cap - 1:linha_cap + 8, :44]
    op = (band[..., 3] > 250) & (band[..., :3].min(-1) < 200)
    cores, n = np.unique(band[op].round(), axis=0, return_counts=True)
    placa = cores[n.argmax()]
    lsom = c[37:40, :44].reshape(-1, 4)
    s = lsom[(lsom[:, 3] > 5) & (lsom[:, 3] < 120) & ((lsom[:, :3].max(1) < 30) | (lsom[:, :3].min(1) > 150))]
    if len(s):
        cs, ns = np.unique(s.round(), axis=0, return_counts=True)
        som = cs[ns.argmax()]
    else:
        som = np.array([0, 0, 0, 57.0])
    return placa, som


def gerar(disco, txt_sel, txt_set, t, delta, base=None, circulo_jp=False):
    J = np.array(Image.open(glob.glob(str(ETAPA / f"_trabalho/png/d{disco}/jp/*__os_icon.gim.png"))[0]).convert("RGBA"))
    B = np.array(Image.open(base or (V6 / f"d{disco}_os_icon_v6.png")).convert("RGBA"))
    if circulo_jp:   # círculo/ponte das células 0–3 = JP pixel a pixel (corrige a quantização do v6: miolo do □ rosado no D2)
        B = B.copy()
        for cel, cap in ((0, 31), (1, 31), (2, 30), (3, 30)):
            B[cel * 40:cel * 40 + cap - 1] = J[cel * 40:cel * 40 + cap - 1]
    out = B.copy()
    info = []
    for cel, H, txt, cap, cx in ((0, 6, txt_sel, 31, 18.5), (1, 6, txt_sel, 31, 18.5), (2, 7, txt_set, 30, 19.0),
                                 (3, 7, txt_set, 30, 19.0)):
        if txt is None:
            continue
        cov, W = rasterizar(txt, H, t, delta)
        placa, som = cores_jp(J, cel, cap)
        cel_out, ink = compor(J[cel * 40:(cel + 1) * 40], B[cel * 40:(cel + 1) * 40], cov, cap, cx, disco, placa, som,
                              som[3] / 255.0)
        out[cel * 40:(cel + 1) * 40] = cel_out
        xs = np.nonzero(ink.max(0) > 0.1)[0]
        info.append(f"cél.{cel} {txt}: {H} linhas, tinta x {xs.min()}–{xs.max()} ({xs.max() - xs.min() + 1} px), "
                    f"massa {ink.sum():.1f}, branco≥0,9: {(ink >= 0.9).sum()}, meios-tons: {((ink > 0.05) & (ink < 0.9)).sum()}; "
                    f"placa {placa.astype(int).tolist()}, sombra {som.astype(int).tolist()}")
    return out, info


def main():
    a = sys.argv[1:]
    disco, ts, tt, t, delta, saida = int(a[0]), a[1], a[2], float(a[3]), float(a[4]), Path(a[5])
    cj = "--circulo-jp" in a
    global GLIFOS, ABERTA
    if "--glifos" in a:
        GLIFOS = a[a.index("--glifos") + 1]
    ABERTA = "--aberta" in a
    out, info = gerar(disco, None if ts == "-" else ts, None if tt == "-" else tt, t, delta, circulo_jp=cj)
    for i in info:
        print("  " + i)
    base = np.array(Image.open(V6 / f"d{disco}_os_icon_v6.png").convert("RGBA"))
    if cj:
        J = np.array(Image.open(glob.glob(str(ETAPA / f"_trabalho/png/d{disco}/jp/*__os_icon.gim.png"))[0]).convert("RGBA"))
        print("  círculos (células 0–3, acima do rótulo) = JP:", all((out[c * 40:c * 40 + k - 1] == J[c * 40:c * 40 + k - 1]).all()
                                                                    for c, k in ((0, 31), (1, 31), (2, 30), (3, 30))))
    fora = (out[160:] == base[160:]).all() and (cj or all((out[y0:y1] == base[y0:y1]).all()
                                                         for y0, y1 in ((0, 29), (40, 69), (80, 108), (120, 148))))
    print(f"D{disco} t={t} δ={delta}: cores {len(np.unique(out.reshape(-1, 4), axis=0))} (P8 ≤256); fora das faixas = v6: {fora}")
    saida.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, "RGBA").save(saida)


if __name__ == "__main__":
    main()
