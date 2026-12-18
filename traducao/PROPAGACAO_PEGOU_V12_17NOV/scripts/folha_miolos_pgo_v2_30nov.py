#!/usr/bin/env python3
"""Folhas da PROPOSTA 2 dos miolos de P, g, o (30/11): GET! JP | 'Pegou!' aprovado (22NOV_l) | tentativa REJEITADA (1ª) | nova proposta |
mapa dos pixels alterados (nova × aprovado), nas 10 amostras dos 2 discos.
  A) 1× (cut-in inteiro) e 6× (faixa do lettering);  B) 12× (palavra), uma folha por disco;  C) 24× — zoom dos miolos de P, g, o
  (aprovado · rejeitada · nova) + o acabamento interno do GET! JP da mesma textura (abertura do 'e' do GET!: meio-tom → sombra → cauda).
Recusa sobrescrever. Uso: folha_miolos_pgo_v2_30nov.py"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_perninha_gama_30nov as G  # noqa: E402
import pegou_miolos_pgo_30nov as PM  # noqa: E402

REJ = PM.RAIZ / "lote_final_b_30nov/miolos_pgo_30nov"; S = PM.RAIZ / "lote_final_b_30nov/miolos_pgo_v2_30nov"
AM = [("vermelho / LOLICON", "2", 146), ("vermelho", "1", 22), ("claro", "2", 113), ("claro", "1", 26), ("escuro", "2", 115), ("escuro", "1", 3),
      ("azul", "2", 121), ("azul", "1", 10), ("transparência", "2", 131), ("transparência", "1", 40)]
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 26)
COLS = ["GET! (JP original)", "Pegou! aprovado (22NOV_l)", "tentativa rejeitada", "nova proposta", "mapa (vermelho = alterado)"]


def chk(a, k):
    im = Image.fromarray(a.astype(np.uint8), "RGBA").resize((a.shape[1] * k, a.shape[0] * k), Image.NEAREST)
    w, h = im.size; y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(im); return bg.convert("RGB")


def mapa(a, mud, k):
    g = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) * 0.45 + 120
    rgb = np.stack([g, g, g], -1); rgb[mud] = (255, 0, 0)
    return Image.fromarray(rgb.astype(np.uint8), "RGB").resize((a.shape[1] * k, a.shape[0] * k), Image.NEAREST)


def dados(d, k):
    ler = lambda p: np.array(Image.open(p).convert("RGBA")).astype(int)
    J = G.jp(d, k).astype(int); ap = ler(PM.BASE / f"D{d}" / f"CUT_ORN{k:02d}.png"); rj = ler(REJ / f"D{d}" / f"CUT_ORN{k:02d}.png")
    nv = ler(S / f"D{d}" / f"CUT_ORN{k:02d}.png"); mud = (nv != ap).any(-1)
    z = np.load(PM.GEO / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); A = PM.alvos(z["letra"], z["forma"])
    return J, ap, rj, nv, mud, A, G.canto_get(d, k)[:2]


def grade(titulo, notas, linhas, cols=COLS):
    """linhas = [(rótulo, [Image…])]"""
    W = max(sum(i.width + 24 for i in l) for _, l in linhas) + 20; H = 60 + 26 * len(notas) + sum(max(i.height for i in l) + 64 for _, l in linhas)
    can = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(can); y = 10
    dr.text((10, y), titulo, font=FB, fill="black"); y += 38
    for t in notas: dr.text((10, y), t, font=F, fill=(50, 50, 50)); y += 26
    for rot, l in linhas:
        dr.text((10, y), rot, font=F, fill="black"); x = 10
        for i, im in enumerate(l):
            dr.text((x, y + 24), cols[i] if i < len(cols) else "", font=F, fill=(120, 0, 0)); can.paste(im, (x, y + 50)); x += im.width + 24
        y += max(i.height for i in l) + 64
    return can


def salvar(can, nome):
    out = S / nome; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


NOTAS = ["Proposta 2: só os furos de P, g, o (letra 0, contorno < 0,95). Contorno branco com borda nítida (antisserrilhado mantido) e, por baixo, o branco",
         "do contorno + a sombra do MODELO APROVADO (deslocamento +2,+2 e desfoque do disco) na cor de sombra do GET! — no lugar dos restos do 'Get!' que",
         "apareciam pela fresta. Intensidade máx. 0,75 (= meio-tom do GET!; a sombra cheia do GET! não é imposta). Geometria, contorno, degradê, faixa,",
         "posição, olho do 'e' e miolo do 'u': byte a byte (mapa)."]


def main():
    linhas = []
    for tipo, d, k in AM:
        J, ap, rj, nv, mud, A, _ = dados(d, k)
        linhas.append((f"D{d} CUT_ORN{k:02d} — {tipo} — 1× | 6× — {int(mud.sum())} px alterados",
                       [chk(a, 1) for a in (J, ap, rj, nv)] + [mapa(nv, mud, 1)]))
        linhas.append(("    6× (y 76–124)", [chk(a[76:124], 6) for a in (J, ap, rj, nv)] + [mapa(nv[76:124], mud[76:124], 6)]))
    salvar(grade("Miolos de P, g, o — PROPOSTA 2 — 1× e 6×", NOTAS, linhas), "MIOLOS_PGO_v2_1x_6x_30nov.png")
    for dd in ("2", "1"):
        linhas = []
        for tipo, d, k in [a for a in AM if a[1] == dd]:
            J, ap, rj, nv, mud, A, _ = dados(d, k); r = (slice(80, 124), slice(0, 100))
            linhas.append((f"CUT_ORN{k:02d} — {tipo} — 12× (x 0–100, y 80–124)", [chk(a[r], 12) for a in (J, ap, rj, nv)] + [mapa(nv[r], mud[r], 12)]))
        salvar(grade(f"Miolos de P, g, o — PROPOSTA 2 — Disco {dd} — 12×", NOTAS, linhas), f"MIOLOS_PGO_v2_12x_D{dd}_30nov.png")
    linhas = []
    for tipo, d, k in AM:
        J, ap, rj, nv, mud, A, (yg, xg) = dados(d, k)
        ims = [chk(J[yg - 10:yg + 6, xg - 4:xg + 6], 24)]
        for n in ("P", "g", "o"):
            yy, xx = np.where(A[n]); y0, x0 = yy.min() - 2, xx.min() - 2
            for a in (ap, rj, nv): ims.append(chk(a[y0:y0 + 20, x0:x0 + 8], 24))
        linhas.append((f"D{d} CUT_ORN{k:02d} — {tipo} — 24×: acabamento interno do GET! | P aprovado · rejeitada · NOVA | g aprovado · rejeitada · NOVA | "
                       f"o aprovado · rejeitada · NOVA", ims))
    can = grade("Miolos de P, g, o — PROPOSTA 2 — 24× (zoom dos miolos)", NOTAS, linhas,
                ["GET! interno", "P aprovado", "P rejeitada", "P NOVA", "g aprovado", "g rejeitada", "g NOVA", "o aprovado", "o rejeitada", "o NOVA"])
    salvar(can, "MIOLOS_PGO_v2_24x_zoom_30nov.png")


if __name__ == "__main__":
    main()
