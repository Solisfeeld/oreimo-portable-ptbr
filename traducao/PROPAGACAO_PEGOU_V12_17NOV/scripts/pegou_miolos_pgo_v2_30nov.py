#!/usr/bin/env python3
"""Miolos de P, g, o do 'Pegou!' — PROPOSTA 2 (30/11), retoque DELICADO sobre o aprovado do manifesto 22NOV_l.
A 1ª tentativa (pegou_miolos_pgo_30nov.py: sombra SÓLIDA em todo pixel com contorno ≤ 0,8) foi REJEITADA pelo Mike (escura/pesada/artificial).

Diagnóstico: no lote aprovado, a base sob o letreiro é o cut-in JP (com o 'Get!'); nos miolos estreitos de P, g, o (1–3 px) a cobertura do
contorno branco nunca chega a 0 nem a 1 e o que aparece pela fresta são restos do 'Get!' (laranja/verde e o contorno branco antigo) misturados
ao branco → 'branco embaçado'.
Acabamento do GET! JP medido (abertura/olho do 'e', D1 22/40, D2 146): parede branca nítida → meio-tom (D2 171, D1 103) → 1 px de sombra
cheia (D2 144; D1 preto α 222) → cauda suave (D2 225; D1 preto α 84) → fundo. É a projeção (+2, +2) da parede de cima/esquerda (forma em L).

Proposta 2 (só nos pixels dos furos de P, g, o — letra 0, contorno < 0,95; tudo o mais byte a byte):
 1) contorno branco com borda nítida como no GET!: F' = clip((cf − 0,5) / 0,4, 0, 1) (antisserrilhado preservado; fora dos furos F' = cf);
 2) por baixo do contorno, no lugar dos restos do 'Get!': o branco do próprio contorno (W) com a SOMBRA DO MODELO APROVADO (deslocamento e
    desfoque do compositor do disco: D2 (2, 2, 0,4), D1 (2, 2, 0,7)) calculada sobre F' — s = AMP · blur(shift(F')) · (1 − F') —, na cor de
    sombra do GET! JP da mesma textura (canto_get). AMP = intensidade (calibrada no GET!: variantes).
    pixel = F'·W + (1 − F')·[(1 − s)·W + s·sombra]   (pré-multiplicado)
 3) paleta: cores dos pixels intocados fixas; vagas preenchidas de forma gulosa pelas cores novas (erro pré-mult. mínimo); ≤ 256; cor
    desejada neutra → só cores neutras da paleta (croma ≤ 12), como no olho do 'e' aprovado.
Base: lote final aprovado (22NOV_l). NÃO é lote; NÃO entra no manifesto.
Uso: pegou_miolos_pgo_v2_30nov.py SAIDA DISCO K[,K…] [AMP] → SAIDA/D{n}/CUT_ORNk.png (0444) + mapa .npy + medidas_d{n}.json"""
import json, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_polida_pos_30nov as Q  # noqa: E402
import pegou_perninha_gama_30nov as G  # noqa: E402
import pegou_miolos_pgo_30nov as PM  # noqa: E402   (alvos(), BASE, GEO)

SOMBRA = {"1": (2, 2, 0.7), "2": (2, 2, 0.4)}                     # dx, dy, desfoque do compositor aprovado de cada disco


def pre(c):
    c = c.astype(float); return np.concatenate([c[..., :3] * c[..., 3:] / 255, c[..., 3:]], -1)


def des(p):
    a = p[..., 3:]; rgb = np.where(a > 0, p[..., :3] * 255 / np.maximum(a, 1e-6), 0)
    return np.clip(np.concatenate([rgb, a], -1) + 0.5, 0, 255).astype(int)


def paleta_gulosa(fixas, px):
    """fixas = cores intocadas; px = cores desejadas dos pixels retocados → (cores escolhidas por pixel, erro)"""
    vagas = 256 - len(fixas); cores, inv, cnt = np.unique(px, axis=0, return_inverse=True, return_counts=True)
    P = pre(cores); pal = fixas.copy()
    dist = lambda pl: np.abs(P[:, None] - pre(pl)[None]).max(-1)
    for _ in range(max(vagas, 0)):
        d = dist(pal).min(1)
        if d.max() <= 2: break
        ganho = [(cnt * np.maximum(d - np.abs(P - P[i]).max(-1), 0)).sum() for i in range(len(cores))]
        pal = np.vstack([pal, cores[int(np.argmax(ganho))]])
    D = dist(pal)
    # cor desejada neutra (cinza/branco/preto) → só cores NEUTRAS da paleta (sem rosado/esverdeado), como no olho do 'e' aprovado
    croma = lambda c: c[..., :3].max(-1) - c[..., :3].min(-1)
    neutra_pal = croma(pal.astype(int)) <= 12
    for i in range(len(cores)):
        if croma(cores[i].astype(int)) <= 12 and neutra_pal.any():
            j = np.where(neutra_pal)[0][int(D[i, neutra_pal].argmin())]; D[i] = np.inf; D[i, j] = dist(pal[j:j + 1])[i, 0]
    return pal[D.argmin(1)][inv.ravel()], D.min(1)[inv.ravel()]


def retocar(d, k, amp):
    base = np.array(Image.open(PM.BASE / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
    z = np.load(PM.GEO / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); cl, cf = z["letra"], z["forma"]
    A = PM.alvos(cl, cf); alvo = np.zeros_like(cl, bool)
    for m in A.values(): alvo |= m
    Fp = cf.astype(np.float32).copy(); Fp[alvo] = np.clip((cf[alvo] - 0.5) / 0.4, 0, 1)
    dx, dy, sg = SOMBRA[d]
    s = amp * cv2.GaussianBlur(np.roll(np.roll(np.maximum(Fp, (cl >= 0.5).astype(np.float32)), dy, 0), dx, 1), (0, 0), sg) * (1 - Fp)
    W = np.median(base[(cl <= 0.001) & (cf >= 0.999)][:, :4], 0)
    yg, xg, _, J = G.canto_get(d, k); tom = J[yg, xg].astype(float)
    Wp, Tp = pre(W[None])[0], pre(tom[None])[0]
    baixo = (1 - s[..., None]) * Wp + s[..., None] * Tp
    P = Fp[..., None] * Wp + (1 - Fp[..., None]) * baixo
    desejo = des(P)
    fixas = np.unique(base[~alvo].reshape(-1, 4), axis=0)
    q, err = paleta_gulosa(fixas, desejo[alvo])
    nova = base.copy(); nova[alvo] = q
    mud = (nova != base).any(-1)
    assert not (mud & ~alvo).any() and len(np.unique(nova.reshape(-1, 4), axis=0)) <= 256
    return nova, mud, A, dict(px_mudados=int(mud.sum()), por_letra={n: int((m & mud).sum()) for n, m in A.items()}, amp=amp,
                              sombra_modelo=[dx, dy, sg], tom_sombra_get=tom.astype(int).tolist(), branco=W.astype(int).tolist(),
                              s_max=round(float(s[alvo].max()), 3), s_medio=round(float(s[alvo].mean()), 3),
                              erro_paleta_max=round(float(err.max()), 1), cores=int(len(np.unique(nova.reshape(-1, 4), axis=0))))


def main():
    S, d, ks = Path(sys.argv[1]), sys.argv[2], [int(v) for v in sys.argv[3].split(",")]
    amp = float(sys.argv[4]) if len(sys.argv) > 4 else 0.75
    out = S / f"D{d}"; out.mkdir(parents=True, exist_ok=True); med = {}
    for k in ks:
        nova, mud, A, m = retocar(d, k, amp)
        arq = out / f"CUT_ORN{k:02d}.png"; assert not arq.exists(), arq
        Image.fromarray(nova.astype(np.uint8), "RGBA").save(arq); arq.chmod(0o444)
        mp = out / f"mapa_CUT_ORN{k:02d}.npy"; assert not mp.exists(); np.save(mp, mud)
        med[k] = m; print(d, k, json.dumps(m, ensure_ascii=False))
    j = S / f"medidas_d{d}.json"; assert not j.exists(); j.write_text(json.dumps(med, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
