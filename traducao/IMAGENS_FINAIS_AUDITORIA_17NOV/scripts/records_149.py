#!/usr/bin/env python3
"""D2 Record 149 「腐」 — EN "ROTTEN" → PT "PODRE" (ornamento 128×128; base do cut-in e do pequeno).

Decisão: 腐 = "podre" (腐る = apodrecer); é o 腐 de 腐女子 (fujoshi, "garota podre"), e o próprio Record diz 腐ってるんだもの
→ "Porque ela é podre." (envpsp 2753, NT do trocadilho). O D1 já usa "podre" para o mesmo trocadilho ("Superpodre", "Tá podre").
"PODRE" (rascunho do Mike) é a tradução direta e coerente com o texto; o EN fez o mesmo ("ROTTEN"/"I'm Rotten.").
Composição = a do EN (letras brancas "gastas" com contorno/brilho vermelho em arco descendente, caveira): PT tem 5 letras
nas 5 primeiras posições do arco ("RoTTE"), e a 6ª posição (N) sai.
Método (base = textura EN; só pixels das letras do EN são reaproveitados, nada de fonte nova):
  * P = o R do EN sem a perna (mesmo desenho, mesma textura gasta);
  * O = o "o" do EN (inalterado); E = o E do EN (inalterado);
  * D = o R do EN sem a perna com a barriga esticada até a base (haste + bojo), reduzido e girado para o lugar do 1º T
    (altura e inclinação medidas do T: −27°);
  * R = o R do EN reduzido e girado para o lugar do 2º T (−31°);
  * fundo onde havia letra antiga (T, T, N e a perna do R) e não há letra nova: o redemoinho vermelho é concêntrico
    (centro medido pelas normais dos arcos: ≈ 95,9; 61,2) → cada pixel vem dos vizinhos limpos NO MESMO RAIO, em RGBA
    pré-multiplicado.
  build/venv/bin/python records_149.py
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
EN = ROOT / "build/imagens/disco2/en/image_ornament__ORN149.gim.png"
CX, CY = 95.9, 61.2
EL = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))


def dil(m, r):
    return cv2.dilate(m.astype(np.uint8), EL(r)).astype(bool)


def pm(a):
    p = a.astype(float).copy(); p[..., :3] *= p[..., 3:] / 255; return p


def de_pm(p):
    rgb = np.where(p[..., 3:] > 0, p[..., :3] * 255 / np.maximum(p[..., 3:], 1e-6), 255)
    return np.clip(np.round(np.dstack([rgb, p[..., 3]])), 0, 255).astype(np.uint8)


def preencher(P, buraco, proibido):
    out = P.copy(); limpo = ~(buraco | proibido)
    for y, x in zip(*np.where(buraco)):
        r = np.hypot(x - CX, y - CY); th = np.arctan2(y - CY, x - CX); am = []
        for sgn in (1, -1):
            for k in range(1, 600):
                t = th + sgn * k * 0.5 / max(r, 1)
                xx, yy = int(round(CX + r * np.cos(t))), int(round(CY + r * np.sin(t)))
                if not (0 <= xx < 128 and 0 <= yy < 128): break
                if limpo[yy, xx]:
                    am.append((k, P[yy, xx])); break
        assert am, (x, y)
        w = np.array([1 / k for k, _ in am]); out[y, x] = (np.array([c for _, c in am]) * w[:, None]).sum(0) / w.sum()
    return out


def sprite(P, mask, box):
    """recorte pré-multiplicado com alfa = máscara suavizada (letra + contorno vermelho)"""
    x0, y0, x1, y1 = box
    s = P[y0:y1, x0:x1].copy() * mask[y0:y1, x0:x1, None]
    return s


def transformar(s, escala_xy, ang, centro_dest, shape=(128, 128)):
    h, w = s.shape[:2]
    sx, sy = escala_xy
    c = np.array([w / 2, h / 2])
    R = cv2.getRotationMatrix2D((0, 0), ang, 1.0)[:, :2]
    S = np.diag([sx, sy])
    M = R @ S
    t = np.array(centro_dest) - M @ c
    A = np.hstack([M, t[:, None]])
    out = np.zeros(shape + (4,))
    for ch in range(4):
        out[..., ch] = cv2.warpAffine(np.ascontiguousarray(s[..., ch]).astype(np.float32), A.astype(np.float32), shape[::-1], flags=cv2.INTER_AREA if max(sx, sy) < 1 else cv2.INTER_LINEAR, borderValue=0)
    return out


def over(S, P):
    return S + (1 - S[..., 3:] / 255) * P


def na_paleta(o, ref, mudou):
    pal = np.unique(ref.reshape(-1, 4), axis=0).astype(float)
    pre = lambda q: np.concatenate([q[..., :3] * q[..., 3:] / 255, q[..., 3:]], -1)
    idx = ((pre(o[mudou].astype(float))[:, None] - pre(pal)[None]) ** 2).sum(2).argmin(1)
    r = o.copy(); r[mudou] = pal[idx].astype(np.uint8); return r


def main():
    a = np.array(Image.open(EN).convert("RGBA")); P = pm(a)
    w = (a[..., :3].astype(int).min(-1) > 215) & (a[..., 3] > 200); w[:, :55] = False; w[80:] = False
    n, lab, st, cen = cv2.connectedComponentsWithStats(w.astype(np.uint8), 8)
    def comp(cx, cy):
        return lab == min(range(1, n), key=lambda i: np.hypot(cen[i][0] - cx, cen[i][1] - cy))
    mR, mo, mT1, mT2, mE, mN = comp(62.7, 21.9), comp(77.4, 31.4), comp(91.9, 25.3), comp(98.5, 38.4), comp(100.7, 54.7), comp(117.5, 48.3)
    mE = mE | comp(108.0, 46.6) | comp(108.9, 53.6)                     # braços do E
    yy, xx = np.mgrid[0:128, 0:128]
    perna = mR & (xx >= 62) & (yy >= 26)
    mP = mR & ~perna
    letras_ficam = mP | mo | mE
    # ---- fundo: tira T1, T2, N e a perna do R (com o contorno vermelho deles: 3 px)
    sai_ = mT1 | mT2 | mN | perna
    buraco = dil(sai_, 3) & ~dil(letras_ficam, 1)
    proibido = dil(w, 3) & ~buraco
    proibido |= (xx < 55) & (yy > 40)                                  # a mancha vermelha/caveira/personagem não é redemoinho
    Q = preencher(P, buraco, proibido)
    # ---- sprites (letra + 2 px do contorno vermelho, alfa suavizado)
    def mascara(m):
        return np.clip(cv2.GaussianBlur(dil(m, 2).astype(np.float32), (0, 0), 0.7), 0, 1)
    ys, xs = np.where(mP); boxP = (xs.min() - 3, ys.min() - 3, xs.max() + 4, ys.max() + 4)
    spP = sprite(P, mascara(mP), boxP)
    ys, xs = np.where(mR); boxR = (xs.min() - 3, ys.min() - 3, xs.max() + 4, ys.max() + 4)
    spR = sprite(P, mascara(mR), boxR)
    # D: bojo do P (linhas acima da barra do meio) esticado até a base, haste inteira
    h = spP.shape[0]; corte = 26 - boxP[1]                     # linha da barra inferior do bojo no recorte
    xcorte = 62 - boxP[0]
    spD = spP.copy()
    bojo = spP[:corte + 1, xcorte:]
    spD[:, xcorte:] = cv2.resize(bojo.astype(np.float32), (bojo.shape[1], h), interpolation=cv2.INTER_LINEAR)
    # alvo: centro e altura dos T (altura do glifo ao longo do eixo ≈ bbox_h / 1,25 para ~30°)
    def alvo(m):
        ys, xs = np.where(m); return ((xs.min() + xs.max() + 1) / 2, (ys.min() + ys.max() + 1) / 2), (ys.max() - ys.min() + 1)
    (c1, h1), (c2, h2) = alvo(mT1), alvo(mT2)
    altR = mR.any(1).sum()
    e1 = (h1 / 1.18) / altR; e2 = (h2 / 1.18) / altR
    sD = transformar(spD, (e1, e1), -27.5, c1)            # cv2: ângulo + = anti-horário; os T do EN pendem para a direita
    sR = transformar(spR, (e2, e2), -31.6, c2)
    # P no lugar: só a perna sai (já reconstruída); repõe o P por cima (inalterado)
    Q = over(sD, Q); Q = over(sR, Q)
    out = de_pm(Q)
    keep = dil(letras_ficam, 2) & ~buraco
    out[keep] = a[keep]
    mudou = (out.astype(int) != a.astype(int)).any(-1)
    out = na_paleta(out, a, mudou)
    sai = OUT / "candidatas/d2/records"; sai.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out, "RGBA").save(sai / "ORN149_ornament.png")
    info = dict(texto="PODRE", escalas=dict(D=round(e1, 3), R=round(e2, 3)), giros_graus=dict(D=27.5, R=31.6), centro_redemoinho=[CX, CY],
                px_reconstruidos=int(buraco.sum()), px_alterados_vs_EN=int(mudou.sum()), cores=len(np.unique(out.reshape(-1, 4), axis=0)))
    json.dump(info, open(sai / "medidas_149.json", "w"), indent=1, ensure_ascii=False)
    print(info)


if __name__ == "__main__":
    main()
