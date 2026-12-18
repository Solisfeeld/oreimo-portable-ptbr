#!/usr/bin/env python3
"""Retomada 16/11 — diagnóstico (só leitura) da família de botões com mancha de pincel do minijogo:
bd_tmenu (Iniciar/Ajuda/Sair: 3 linhas × 2 colunas de 128×56) e bd_pmenu (Continuar/Personagens/Título/Próximo/Repetir:
5 linhas × 2 colunas). Coluna esquerda = estado normal; direita = selecionado.
  bd_pmenu: normal = mancha BRANCA com texto VAZADO (transparente); selecionado = D2 mancha PRETA + texto rosa,
            D1 mancha BRANCA + texto verde.
Mede:
  1. silhuetas das manchas (com o texto que cobre a borda): IoU após a melhor translação (±16 px) entre todas as 8 manchas
     de cada disco, e entre os discos;
  2. textos (JP: katakana principal, sem a legenda inglesa; PT: palavra): caixa, altura, largura, traço (2×distância à
     borda na crista, a 4×), inclinação da base (pés das colunas), centro × centro visual da mancha, px fora da mancha;
  3. restos: na coluna normal do PT, furos (transparência dentro da silhueta) que não são a palavra PT; contorno da
     mancha PT × JP (px de diferença fora da zona do texto).
  medir_pmenu.py SAIDA.txt
"""
import sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"); N = E / "RETOMADA_CORRECOES_15NOV"
TM = ["Iniciar", "Ajuda", "Sair"]; PM = ["Continuar", "Personagens", "Título", "Próximo", "Repetir"]
JPN = {"Continuar": "つづける", "Personagens": "キャラ選択", "Título": "タイトル", "Próximo": "次へ", "Repetir": "リトライ",
       "Iniciar": "スタート", "Ajuda": "ヘルプ", "Sair": "やめる"}
ARQ = lambda d, v, n: {"JP": E / f"_trabalho/png/d{d}/jp/{n}", "PT": E / f"_trabalho/png/d{d}/pt/{n}",
                       "v1": E / f"RECURSOS_CORRIGIDOS/imagens/d{d}_{n.split('__')[-1].replace('.gim.png', '')}_v1.png"}[v]
TMN, PMN = "image_block__title__bd_tmenu.gim.png", "image_block__game_sharing__bd_pmenu.gim.png"


def carrega(p): return np.array(Image.open(p).convert("RGBA")).astype(float)


def silhueta(a, li, col):
    al = a[li * 56:(li + 1) * 56, col * 128:(col + 1) * 128, 3] / 255
    m = (al > 0.5).astype(np.uint8)
    # fecha furos internos (texto vazado) sem crescer a borda: preenche o que não é alcançável a partir das bordas
    h, w = m.shape; ff = m.copy(); msk = np.zeros((h + 2, w + 2), np.uint8)
    for y, x in [(0, 0), (0, w - 1), (h - 1, 0), (h - 1, w - 1)]:
        if ff[y, x] == 0: cv2.floodFill(ff, msk, (x, y), 2)
    return (ff != 2)


def melhor_iou(A, B, r=16):
    best = (0, (0, 0))
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            Bs = np.roll(np.roll(B, dy, 0), dx, 1)
            i = (A & Bs).sum() / max(1, (A | Bs).sum())
            if i > best[0]: best = (i, (dx, dy))
    return best


def texto_cor(a, li, col, d):
    """texto colorido (coluna selecionada) — rosa (D2) ou verde (D1)"""
    c = a[li * 56:(li + 1) * 56, col * 128:(col + 1) * 128]
    rgb = c[..., :3]; sat = rgb.max(-1) - rgb.min(-1)
    return (c[..., 3] > 128) & (sat > 60)


def medir_texto(t, jp):
    t = t.copy()
    if jp:
        prof = t.sum(1); r = np.nonzero(prof)[0]
        meio = r.min() + 8 + int(np.argmin(prof[r.min() + 8: r.max() - 6])); t[meio:] = False
    ys, xs = np.nonzero(t)
    big = cv2.resize(t.astype(np.float32), (t.shape[1] * 4, t.shape[0] * 4), interpolation=cv2.INTER_LINEAR) > 0.5
    dt = cv2.distanceTransform(big.astype(np.uint8), cv2.DIST_L2, 5)
    cr = (dt >= cv2.dilate(dt, np.ones((3, 3), np.uint8)) - 1e-3) & (dt > 1)
    esp = 2 * dt[cr] / 4
    px, py = [], []
    for x in range(xs.min(), xs.max() + 1):
        c = np.nonzero(t[:, x])[0]
        if len(c): px.append(x); py.append(c.max())
    p = np.polyfit(px, py, 1) if len(px) > 3 else [0, 0]
    return dict(x0=int(xs.min()), x1=int(xs.max() + 1), y0=int(ys.min()), y1=int(ys.max() + 1), larg=int(xs.max() + 1 - xs.min()),
                alt=int(ys.max() + 1 - ys.min()), traco=float(np.median(esp)) if len(esp) else 0, ang=float(-np.degrees(np.arctan(p[0]))), t=t)


def main():
    linhas = []
    P = lambda *s: (linhas.append(" ".join(str(x) for x in s)), print(*s))
    sil = {}
    for d in (1, 2):
        P(f"\n===== DISCO {d} =====")
        tj, pj = carrega(ARQ(d, "JP", TMN)), carrega(ARQ(d, "JP", PMN))
        # 1. silhuetas: tmenu (3) + pmenu (5), coluna selecionada (silhueta inteira; no D2 pmenu = preta)
        S = {}
        for li, n in enumerate(TM): S[n] = silhueta(tj, li, 0)
        for li, n in enumerate(PM): S[n] = silhueta(pj, li, 1)
        sil[d] = S
        P("Silhuetas (bbox):", {n: (int(np.ptp(np.nonzero(m.any(0))[0]) + 1), int(np.ptp(np.nonzero(m.any(1))[0]) + 1)) for n, m in S.items()})
        nomes = TM + PM
        P("IoU após a melhor translação (linha × coluna):")
        P(" " * 12 + " ".join(f"{n[:7]:>8}" for n in nomes))
        for a_ in nomes:
            P(f"{a_[:11]:<12}" + " ".join(f"{melhor_iou(S[a_], S[b_])[0]:8.3f}" for b_ in nomes))
        # pmenu: as duas colunas têm a mesma mancha?
        for li, n in enumerate(PM):
            i, dd = melhor_iou(silhueta(pj, li, 0), silhueta(pj, li, 1), 3)
            P(f"  pmenu {n}: mancha normal × selecionada IoU {i:.3f} desloc {dd}")
        # 2. textos
        for ver in ("JP", "PT", "v1"):
            a = carrega(ARQ(d, ver, PMN))
            for li, n in enumerate(PM):
                t = texto_cor(a, li, 1, d)
                if not t.any():
                    P(f"  {ver} {n}: sem texto colorido"); continue
                m = medir_texto(t, ver == "JP")
                Sb = silhueta(a, li, 1)
                ys, xs = np.nonzero(Sb)
                fora = int((m["t"] & ~Sb).sum())
                cxm = (xs.min() + xs.max() + 1) / 2
                P(f"  {ver:<2} {n if ver != 'JP' else JPN[n]:<12} {m['larg']:3d}×{m['alt']:2d} px  traço {m['traco']:.2f}  base {m['ang']:+.1f}°  "
                  f"centro x {(m['x0'] + m['x1']) / 2:5.1f} (mancha {cxm:5.1f})  y {(m['y0'] + m['y1']) / 2:4.1f}  fora da mancha {fora} px")
        # 3. restos (PT e v1): furos na coluna normal que não são a palavra; contorno PT × JP
        for ver in ("PT", "v1"):
            a = carrega(ARQ(d, ver, PMN))
            for li, n in enumerate(PM):
                Sl = silhueta(a, li, 0)
                furos = Sl & (a[li * 56:(li + 1) * 56, 0:128, 3] < 128)
                tc = texto_cor(a, li, 1, d)
                tcd = cv2.dilate(tc.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
                resto = furos & ~tcd
                geo = int((furos ^ tc).sum())
                SJ = silhueta(pj, li, 1)
                Sp = silhueta(a, li, 1)
                tjz = cv2.dilate(texto_cor(pj, li, 1, d).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
                dif_contorno = int(((Sp ^ SJ) & ~tjz).sum())
                P(f"  {ver} {n:<12} furos que não são letra: {int(resto.sum()):3d} px | vazado × colorido (geometria): {geo:3d} px diferentes |"
                  f" contorno × JP fora do texto: {dif_contorno} px | zona do texto JP: {int(((Sp ^ SJ) & tjz).sum())} px")
    P("\n===== DISCO 1 × DISCO 2 (mesma mancha?) =====")
    for n in TM + PM:
        i, dd = melhor_iou(sil[1][n], sil[2][n], 6)
        P(f"  {n:<12} IoU {i:.3f} desloc {dd}")
    Path(sys.argv[1]).write_text("\n".join(linhas) + "\n")


if __name__ == "__main__":
    main()
