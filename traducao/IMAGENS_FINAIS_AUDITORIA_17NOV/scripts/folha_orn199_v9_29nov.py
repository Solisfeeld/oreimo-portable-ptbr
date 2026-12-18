#!/usr/bin/env python3
"""Folha (29/11): ORN199 D2 — WARNING! (JP) × V4 × v9. 1×, 6×, 12× (claro/escuro) + mapa 20× com grade: glifo (preto), contorno opaco
(verde), brilho translúcido (verde-claro), contorno compartilhado entre letras (ciano), alturas e larguras medidas."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[3]; IF = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
F = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15); FB = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 18)
FP = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 12)
V = [("WARNING! (JP D2)", R / "build/imagens/disco2/jp/image_main__ORN199.gim.png"),
     ("V4", IF / "candidatas/d2/ORN199_main_CUIDADO_v4_retoque_29nov.png"),
     ("v9 — NOVA", IF / "candidatas/d2/ORN199_main_CUIDADO_v9_espaco_compartilhado_29nov.png")]
ims = [Image.open(p).convert("RGBA") for _, p in V]


def info(im):
    A = np.array(im).astype(float)[:, :48]; L = 0.299 * A[..., 0] + 0.587 * A[..., 1] + 0.114 * A[..., 2]; a = A[..., 3]
    gl = (a >= 200) & (L < 85); gl[:40] = False; gl[46:] = False
    nuc = (a >= 200) & (L < 55); nuc[:40] = False; nuc[46:] = False
    cont = (a >= 128) & ~gl; cont[:39] = False; glow = (a > 0) & (a < 128); glow[:39] = False
    linhas = lambda m: [y for y in range(39, 48) if m[y].any()]
    cols = np.where(gl.any(0))[0]
    # contorno compartilhado: colunas sem glifo entre duas letras, nas linhas 40–45; largura de cada vão
    occ = gl[40:46].any(0); vaos = []; x = cols.min()
    while x <= cols.max():
        if not occ[x]:
            x2 = x
            while not occ[x2 + 1]: x2 += 1
            vaos.append((x, x2)); x = x2 + 1
        x += 1
    return dict(gl=gl, cont=cont, glow=glow, nuc_l40=int(nuc[40].sum()), alt_traco=linhas(gl), alt_aa=linhas((a >= 200) & (L < 120) & (np.arange(48)[None, :] >= 0)),
                alt_cont=linhas(a >= 128), x0=int(cols.min()), x1=int(cols.max()), vaos=vaos, n_gl=int(gl.sum()), n_cont=int(cont.sum()), n_glow=int(glow.sum()))


def comp(im, e, box=None, bg=(235, 235, 235)):
    c = im.crop(box) if box else im; c = c.resize((c.width * e, c.height * e), Image.NEAREST)
    b = Image.new("RGBA", c.size, bg + (255,)); b.alpha_composite(c); return b.convert("RGB")


def mapa(im, e=20):
    I = info(im); o = Image.new("RGB", (48 * e, 9 * e), "white"); d = ImageDraw.Draw(o)
    for y in range(39, 48):
        for x in range(48):
            c = (20, 20, 20) if I["gl"][y, x] else (60, 170, 20) if I["cont"][y, x] else (190, 235, 160) if I["glow"][y, x] else (255, 255, 255)
            d.rectangle([x * e, (y - 39) * e, x * e + e - 1, (y - 39) * e + e - 1], fill=c)
    for a, b in I["vaos"]:
        d.rectangle([a * e + 1, 1 * e + 1, (b + 1) * e - 2, 7 * e - 2], outline=(0, 200, 255), width=3)
    for x in range(0, 48 * e + 1, e): d.line([(x, 0), (x, 9 * e)], fill=(150, 150, 150) if (x // e) % 5 else (255, 0, 0))
    for y in range(0, 9 * e + 1, e): d.line([(0, y), (48 * e, y)], fill=(150, 150, 150))
    return o, I


CW = 48 * 12 + 30; W = 3 * CW + 20; can = Image.new("RGB", (W, 2400), "white"); d = ImageDraw.Draw(can)
d.text((10, 6), "ORN199 (D2) — 'CUIDADO!' v9: letras da V4 intactas + 1 coluna de contorno compartilhada entre letras (acabamento da V7) — 29/11", font=FB, fill="black")
d.text((10, 32), "Cada letra = colunas da V4/V7 com sua borda; letras encostadas pela borda (1 coluna compartilhada = média, nunca soma); nenhum pixel de letra alterado; "
       "altura = V4 (sem pixels acrescentados). Fora do texto = JP.", font=F, fill="black")
y0 = 64
for i, (rot, _) in enumerate(V):
    x = 10 + i * CW; d.text((x, y0), rot, font=FB if i == 3 else F, fill="black")
    can.paste(comp(ims[i], 1), (x, y0 + 28)); can.paste(comp(ims[i], 1, bg=(25, 25, 25)), (x, y0 + 84)); can.paste(comp(ims[i], 6), (x + 76, y0 + 28))
y1 = y0 + 28 + 48 * 6 + 16; d.text((10, y1), "12× — área do texto (linhas 37–47), fundo claro e escuro", font=F, fill="black")
for k, bg in enumerate(((235, 235, 235), (25, 25, 25))):
    for i in range(3):
        can.paste(comp(ims[i], 12, (0, 37, 48, 48), bg), (10 + i * CW, y1 + 26 + k * (11 * 12 + 10)))
y2 = y1 + 26 + 2 * (11 * 12 + 10) + 10
d.text((10, y2), "20× com grade (linhas 39–47 × colunas 0–47; vermelho a cada 5 colunas): preto = pixel de glifo (traço) · verde = contorno opaco · "
       "verde-claro = brilho translúcido · ciano = vão de contorno entre letras (deve ter 1 px)", font=F, fill="black")
yy = y2 + 26
for i in (0, 1, 2):
    m, I = mapa(ims[i]); d.text((10, yy), V[i][0], font=FB, fill="black"); can.paste(m, (10, yy + 26))
    vs = ", ".join(f"{b - a + 1}" for a, b in I["vaos"])
    t = [f"altura do traço: linhas {I['alt_traco'][0]}–{I['alt_traco'][-1]} ({len(I['alt_traco'])} px); núcleo escuro na linha do topo (40): {I['nuc_l40']} px",
         f"altura c/ antisserrilhado: linhas {I['alt_aa'][0]}–{I['alt_aa'][-1]} · altura c/ contorno: linhas {I['alt_cont'][0]}–{I['alt_cont'][-1]} ({len(I['alt_cont'])} px) · linha de base 45",
         f"largura da palavra (traço): x {I['x0']}–{I['x1']} = {I['x1'] - I['x0'] + 1} px · px de glifo {I['n_gl']} · contorno opaco {I['n_cont']} · brilho {I['n_glow']}",
         f"vãos entre letras (px): {vs}"]
    for k, s in enumerate(t): d.text((48 * 20 + 30, yy + 30 + k * 24), s, font=F, fill="black")
    yy += 26 + 9 * 20 + 16

def espessura(im):
    A = np.array(im).astype(float)[:, :48]; L = 0.299 * A[..., 0] + 0.587 * A[..., 1] + 0.114 * A[..., 2]; m = (A[..., 3] >= 200) & (L < 85)
    rh = [len(r) for row in m[40:46] for r in "".join("1" if v else "0" for v in row).split("0") if r]
    rv = [len(r) for col in m[40:46].T for r in "".join("1" if v else "0" for v in col).split("0") if r]
    return np.mean(rh), np.mean(rv)
yt = yy + 4; d.text((10, yt), "Tabela", font=FB, fill="black"); yt += 28
cab = ["", "altura dos glifos", "núcleo linha 40", "c/ antisserrilhado", "largura total", "vãos entre letras", "espessura do traço (h/v)", "contorno entre letras"]
lin = [cab]
for i in range(3):
    I = info(ims[i]); eh, ev = espessura(ims[i])
    lin.append([V[i][0], f"linhas {I['alt_traco'][0]}–{I['alt_traco'][-1]} ({len(I['alt_traco'])} px)", str(I['nuc_l40']), f"linhas {I['alt_aa'][0]}–{I['alt_aa'][-1]}",
                f"{I['x1'] - I['x0'] + 1} px (x {I['x0']}–{I['x1']})", ", ".join(str(b - a + 1) for a, b in I['vaos']) + f" ({len(I['vaos'])} vãos)", f"{eh:.2f} / {ev:.2f} px",
                str(sum((b - a + 1) * 6 for a, b in I['vaos']))])
cw = [180, 200, 150, 180, 190, 260, 230, 200]
for r, row in enumerate(lin):
    x = 10
    for c, t in enumerate(row):
        d.text((x, yt), t, font=FB if r == 0 or c == 0 else F, fill="black"); x += cw[c]
    yt += 26
d.text((10, yt + 4), "Linha de base 45 e posição vertical (linhas 40–45) iguais nos três. 'Núcleo na linha 40' = px escuros (L<55) no topo: a V4/v9 têm o topo em meio-tom "
       "(desenho da V4 preservado); igualar exigiria acrescentar pixels escuros no topo (o que estragou a v8b).", font=F, fill="black")
yy = yt + 34
out = IF / "folhas/ORN199_CUIDADO_v9_espaco_compartilhado_29nov.png"; can.crop((0, 0, W, yy + 6)).save(out); print(out)
for i in range(3):
    I = info(ims[i]); print(V[i][0], "| traço", I["alt_traco"][0], "-", I["alt_traco"][-1], "| núcleo l40", I["nuc_l40"], "| largura", I["x1"] - I["x0"] + 1, "| vãos", [b - a + 1 for a, b in I["vaos"]])
