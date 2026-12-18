#!/usr/bin/env python3
"""Folhas dos miolos de P, g, o (30/11): GET! JP | 'Pegou!' atual (lote final aprovado) | nova candidata | mapa dos pixels alterados,
nas amostras por tipo de fundo dos 2 discos. Geram-se 3 folhas (recusa sobrescrever):
  A) 1× e 6× (faixa do lettering) — as 10 amostras;
  B) 12× (palavra) — as 10 amostras, uma folha por disco;
  C) 24× — zoom dos miolos (P, g, o: atual | nova) + o olho do 'e' do GET! JP da mesma textura como referência de sombra interna.
Uso: folha_miolos_pgo_30nov.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pegou_perninha_gama_30nov as G  # noqa: E402
import pegou_miolos_pgo_30nov as PM  # noqa: E402

S = PM.RAIZ / "lote_final_b_30nov/miolos_pgo_30nov"
AM = [("vermelho / LOLICON", "2", 146), ("vermelho", "1", 22), ("claro", "2", 113), ("claro", "1", 26), ("escuro", "2", 115), ("escuro", "1", 3),
      ("azul", "2", 121), ("azul", "1", 10), ("transparência", "2", 131), ("transparência", "1", 40)]
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 26)


def chk(a, k):
    im = Image.fromarray(a.astype(np.uint8), "RGBA").resize((a.shape[1] * k, a.shape[0] * k), Image.NEAREST)
    w, h = im.size; y, x = np.mgrid[0:h, 0:w]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA"); bg.alpha_composite(im); return bg.convert("RGB")


def mapa(nova, mud, k):
    g = (0.299 * nova[..., 0] + 0.587 * nova[..., 1] + 0.114 * nova[..., 2]) * 0.45 + 120
    rgb = np.stack([g, g, g], -1); rgb[mud] = (255, 0, 0)
    return Image.fromarray(rgb.astype(np.uint8), "RGB").resize((nova.shape[1] * k, nova.shape[0] * k), Image.NEAREST)


def dados(d, k):
    J = G.jp(d, k).astype(int)
    at = np.array(Image.open(PM.BASE / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
    nv = np.array(Image.open(S / f"D{d}" / f"CUT_ORN{k:02d}.png").convert("RGBA")).astype(int)
    mud = np.load(S / f"D{d}" / f"mapa_CUT_ORN{k:02d}.npy")
    z = np.load(PM.GEO / f"camadas_d{d}" / f"camadas_polidas_{k}.npz"); A = PM.alvos(z["letra"], z["forma"])
    yg, xg, _, _ = G.canto_get(d, k)
    return J, at, nv, mud, A, (yg, xg)


def salvar(can, nome):
    out = S / nome; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


def main(so_c=False):
    med = {d: json.loads((S / f"medidas_d{d}.json").read_text()) for d in ("1", "2")}
    if so_c: return folha_c()
    # A) 1× + 6×
    cols = ["GET! (JP)", "Pegou! atual", "nova candidata", "mapa (vermelho = alterado)"]
    W = 10 + 4 * (130 + 10) + 4 * (768 + 20) + 20; H = 90 + len(AM) * (288 + 60)
    can = Image.new("RGB", (W, H), "white"); dr = ImageDraw.Draw(can)
    dr.text((10, 10), "Miolos de P, g, o — GET! | atual | nova | mapa — 1× e 6× (faixa do lettering, y 76–124). Só os furos de P, g, o mudam.", font=FB, fill="black")
    y = 60
    for tipo, d, k in AM:
        J, at, nv, mud, A, _ = dados(d, k); m = med[d][str(k)]
        dr.text((10, y), f"D{d} CUT_ORN{k:02d} — {tipo} — {m['px_mudados']} px alterados (P {m['por_letra']['P']}, g {m['por_letra']['g']}, o {m['por_letra']['o']}); "
                         f"tom de sombra do GET! {tuple(m['tom_sombra_get'])} → usado {tuple(m['tom_usado'])}", font=F, fill="black")
        x = 10
        for a in (J, at, nv):
            can.paste(chk(a, 1), (x, y + 30)); x += 140
        can.paste(mapa(nv, mud, 1), (x, y + 30)); x += 150
        for i, a in enumerate((J, at, nv)):
            can.paste(chk(a[76:124], 6), (x, y + 30)); dr.text((x, y + 30 + 290), cols[i], font=F, fill="black") if False else None; x += 788
        can.paste(mapa(nv[76:124], mud[76:124], 6), (x, y + 30))
        y += 348
    dr2 = ImageDraw.Draw(can)
    salvar(can, "MIOLOS_PGO_1x_6x_30nov.png")
    # B) 12× por disco
    for dd in ("2", "1"):
        lst = [a for a in AM if a[1] == dd]; cw = 100 * 12; ch = 44 * 12
        can = Image.new("RGB", (10 + 4 * (cw + 20), 60 + len(lst) * (ch + 60))); can.paste((255, 255, 255), (0, 0) + can.size); dr = ImageDraw.Draw(can)
        dr.text((10, 10), f"Disco {dd} — 12× (x 0–100, y 80–124): GET! JP | Pegou! atual | nova candidata | mapa", font=FB, fill="black"); y = 56
        for tipo, d, k in lst:
            J, at, nv, mud, A, _ = dados(d, k); dr.text((10, y), f"CUT_ORN{k:02d} — {tipo}", font=F, fill="black"); x = 10
            for a in (J, at, nv):
                can.paste(chk(a[80:124, 0:100], 12), (x, y + 26)); x += cw + 20
            can.paste(mapa(nv[80:124, 0:100], mud[80:124, 0:100], 12), (x, y + 26)); y += ch + 60
        salvar(can, f"MIOLOS_PGO_12x_D{dd}_30nov.png")
    folha_c()


def folha_c():
    # C) 24× dos miolos
    k24 = 24; can = Image.new("RGB", (3600, 70 + len(AM) * (22 * k24 + 70)), "white"); dr = ImageDraw.Draw(can)
    dr.text((10, 10), "24× — miolos: olho do 'e' do GET! JP (referência de sombra interna) | P atual · P nova | g atual · g nova | o atual · o nova | mapa", font=FB, fill="black")
    y = 60
    for tipo, d, k in AM:
        J, at, nv, mud, A, (yg, xg) = dados(d, k); dr.text((10, y), f"D{d} CUT_ORN{k:02d} — {tipo}", font=F, fill="black"); x = 10
        can.paste(chk(J[yg - 10:yg + 12, xg - 6:xg + 6], k24), (x, y + 26)); x += 12 * k24 + 40
        for n in ("P", "g", "o"):
            yy, xx = np.where(A[n]); y0, x0 = yy.min() - 3, xx.min() - 3; cx = (y0, y0 + 22, x0, x0 + 9)
            for a in (at, nv):
                can.paste(chk(a[cx[0]:cx[1], cx[2]:cx[3]], k24), (x, y + 26)); x += 9 * k24 + 12
            x += 30
        yy, xx = np.where(mud); r = (slice(yy.min() - 3, yy.max() + 4), slice(xx.min() - 3, xx.max() + 4)); can.paste(mapa(nv[r], mud[r], 8), (x, y + 26))
        y += 22 * k24 + 70
    salvar(can, "MIOLOS_PGO_24x_zoom_30nov_b.png")   # _b: mapa com o recorte inteiro (a 1ª saída cortava o P)


if __name__ == "__main__":
    main(so_c="--so-24x" in sys.argv)
