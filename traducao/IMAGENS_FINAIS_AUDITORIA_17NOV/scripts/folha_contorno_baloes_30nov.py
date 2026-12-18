#!/usr/bin/env python3
"""Folhas da correção do contorno dos balões (30/11). Recusa sobrescrever.
 1) KIFK_0028TD — antes × depois em 1× (textura inteira), 6× (balão), 12× ('assunto') e 24× (trecho abaixo do 'un'), + mapa.
 2) Comparações localizadas dos demais balões corrigidos (JP | antes | depois | mapa), 6×, uma linha por trecho; várias folhas por
    disco (≤ ~7000 px de altura cada).
Uso: build/venv/bin/python folha_contorno_baloes_30nov.py"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditar_contorno_baloes_30nov as A  # noqa: E402

C = A.IF / "candidatas/contorno_baloes_30nov"; OUT = A.IF / "folhas"
FN = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"; F = ImageFont.truetype(FN, 20); FB = ImageFont.truetype(FN.replace("Regular", "Bold"), 26)


def chk(a, k):
    h, w = a.shape[:2]; y, x = np.mgrid[0:h * k, 0:w * k]; c = np.where(((x // (4 * k)) + (y // (4 * k))) % 2 == 0, 150, 110).astype(np.uint8)
    bg = Image.fromarray(np.stack([c, c, c, np.full_like(c, 255)], -1), "RGBA")
    bg.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA").resize((w * k, h * k), Image.NEAREST)); return bg.convert("RGB")


def mapa(a, m, k):
    g = (0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]) * (a[..., 3] / 255) * 0.45 + 120
    rgb = np.stack([g, g, g], -1); rgb[m] = (255, 0, 0)
    return Image.fromarray(rgb.astype(np.uint8), "RGB").resize((a.shape[1] * k, a.shape[0] * k), Image.NEAREST)


def jp(d, n):
    q = next(q / f"image_tukkomi__{n}.gim.png" for q in A.JP[d] if (q / f"image_tukkomi__{n}.gim.png").exists())
    return np.array(Image.open(q).convert("RGBA")).astype(int)


def grade(titulo, notas, linhas, cols):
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
    out = OUT / nome; assert not out.exists(), out; can.save(out); out.chmod(0o444); print(out, can.size)


NOTAS = ["Falha (D1 e D2, mesma causa): onde o texto PT sai do balão, o branco do contorno do texto encostava direto na sombra cinza do",
         "espinho (ou na transparência), sem o anel colorido — o compositor preservava a sombra (α ≥ 128) por cima do anel. No JP é sempre",
         "branco → anel → sombra. Correção: só esses pixels (+ o anel escurecido pela sombra contíguo) recebem a cor do anel adjacente do",
         "mesmo balão (cor, opacidade e espessura de 1 px cheio). Nenhuma cor nova; texto, fonte, sombras e forma byte a byte (mapa)."]


def kifk(med):
    v = med["2/KIFK_0028TD"]; a = np.array(Image.open(v["base"]).convert("RGBA")).astype(int)
    b = np.array(Image.open(v["saida"]).convert("RGBA")).astype(int); m = np.load(C / "d2/mapa_KIFK_0028TD.npy"); J = jp("2", "KIFK_0028TD")
    ys, xs = np.where(b[..., 3] > 0); bal = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    ass = (slice(50, 84), slice(240, 400)); un = (slice(66, 82), slice(334, 362))
    linhas = [("1× — textura inteira 512×128", [chk(J, 1), chk(a, 1), chk(b, 1), mapa(b, m, 1)]),
              (f"6× — balão (x {xs.min()}–{xs.max()}, y {ys.min()}–{ys.max()})", [chk(J[bal], 6), chk(a[bal], 6), chk(b[bal], 6), mapa(b[bal], m[bal], 6)]),
              ("12× — 'assunto' (x 240–399, y 50–83)", [chk(J[ass], 12), chk(a[ass], 12), chk(b[ass], 12), mapa(b[ass], m[ass], 12)]),
              ("24× — abaixo do 'un' (x 334–361, y 66–81)", [chk(J[un], 24), chk(a[un], 24), chk(b[un], 24), mapa(b[un], m[un], 24)])]
    outros = [((slice(40, 60), slice(140, 172)), "24× — quina superior esquerda (x 140–171, y 40–59)"),
              ((slice(44, 60), slice(322, 346)), "24× — quina superior direita (x 322–345, y 44–59)")]
    for sl, rot in outros:
        linhas.append((rot, [chk(J[sl], 24), chk(a[sl], 24), chk(b[sl], 24), mapa(b[sl], m[sl], 24)]))
    n = [f"KIFK_0028TD: {v['px_alterados']} px alterados ({v['px_interrupcao']} da interrupção + {v['px_anel_escurecido']} de anel escurecido).",
         "Abaixo do 'un' (y 74, x 345–354): 10 px de cinza 6b6b6b/sombra → laranja e5a302 α 254 (= anel adjacente à direita);",
         "o pixel de transição d09301 (x 355) é o mesmo tom do JP. Também havia (e foram fechadas) 3 falhas menores nas quinas dos espinhos."] + NOTAS
    can = grade("KIFK_0028TD — contorno laranja: antes × depois", n, linhas, ["JP original", "antes (22NOV_u)", "depois", "mapa (vermelho = alterado)"])
    salvar(can, "KIFK_0028TD_contorno_antes_depois_30nov.png")


def trechos(m):
    lab, n = ndi.label(ndi.binary_dilation(m, iterations=6))
    for i in range(1, n + 1):
        ys, xs = np.where((lab == i) & m); cy, cx = (ys.min() + ys.max()) // 2, (xs.min() + xs.max()) // 2
        h = max(16, ys.max() - ys.min() + 9); w = max(30, xs.max() - xs.min() + 13)
        yield slice(max(cy - h // 2, 0), cy - h // 2 + h), slice(max(cx - w // 2, 0), cx - w // 2 + w), ys.min(), xs.min()


def localizadas(med):
    for d in ("1", "2"):
        linhas = []
        for k, v in med.items():
            dd, n = k.split("/")
            if dd != d or n == "KIFK_0028TD": continue
            a = np.array(Image.open(v["base"]).convert("RGBA")).astype(int); b = np.array(Image.open(v["saida"]).convert("RGBA")).astype(int)
            m = np.load(C / f"d{d}/mapa_{n}.npy"); J = jp(d, n)
            for sy, sx, y0, x0 in trechos(m):
                linhas.append((f"D{d} {n} ({v['origem']}) — y {sy.start}–{sy.stop - 1}, x {sx.start}–{sx.stop - 1} — {int(m[sy, sx].sum())} px",
                               [chk(J[sy, sx], 6), chk(a[sy, sx], 6), chk(b[sy, sx], 6), mapa(b[sy, sx], m[sy, sx], 6)]))
        por = 30; partes = [linhas[i:i + por] for i in range(0, len(linhas), por)]
        for i, p in enumerate(partes):
            can = grade(f"Disco {d} — contorno dos balões: trechos corrigidos ({i + 1}/{len(partes)}) — 6×", NOTAS, p,
                        ["JP (mesma posição)", "antes (22NOV_u)", "depois", "mapa"])
            salvar(can, f"CONTORNO_BALOES_D{d}_localizadas_30nov_{i + 1:02d}.png")


def main():
    med = json.loads((C / "medidas.json").read_text())
    kifk(med); localizadas(med)


if __name__ == "__main__":
    main()
