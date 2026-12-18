#!/usr/bin/env python3
"""Lote 8: letreiros de missão do Disco 1 — só a formatação (estilo do Disco 1 preservado).
N1: JP × PT atual × PT reformatado (3×) com a guia da margem esquerda e as caixas de tinta/brilho;
N2: medidas; N3: 480×272 (1×), SIMULAÇÃO (o minijogo do Disco 1 não abre pelo jogo)."""
import glob
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
L = E / "PREVIAS_PARA_AVALIACAO/LOTE_08"; R = E / "RECURSOS_CORRIGIDOS/imagens"
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
FN = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15)
NOMES = (("bd_mstart", "Missão Iniciada!"), ("bd_mclear", "Missão Cumprida!"), ("bd_mlost", "Missão Fracassada!"), ("bd_mcomp", "Missão Completa!"))
MARGEM, Wt, Ht = 11, 256, 88
def ld(p): return np.array(Image.open(p).convert("RGBA"))
def sobre(a, cor=(36, 36, 44)):
    b = Image.new("RGBA", (a.shape[1], a.shape[0]), cor + (255,)); b.alpha_composite(Image.fromarray(a, "RGBA")); return b.convert("RGB")
def caixas(a):
    a = a.astype(int); let = (a[..., :3].min(-1) > 235) & (a[..., 3] > 230); vis = a[..., 3] > 8
    prof = let.sum(1); ys = np.where(prof > 0)[0]; lo, hi = ys.min() + 10, ys.max() - 8
    meio = lo + int(np.argmin(prof[lo:hi]))
    def bb(m):
        y, x = np.where(m); return (x.min(), y.min(), x.max(), y.max())
    t = let.copy(); t[meio:] = False; b = let.copy(); b[:meio] = False
    return bb(t), bb(b), bb(let), bb(vis)
def versoes(n):
    return [("JP original (Disco 1)", ld(glob.glob(str(E / f"_trabalho/png/d1/jp/*__{n}.gim.png"))[0])),
            ("PT atual (entrega)", ld(glob.glob(str(E / f"_trabalho/png/d1/pt/*__{n}.gim.png"))[0])),
            ("PT reformatado (v1): mesmo estilo, nova composição", ld(R / f"d1_{n}_v1.png"))]
Z = 3
im = Image.new("RGB", (40 + 3 * (Wt * Z + 14), 116 + 4 * (Ht * Z + 56)), "white"); d = ImageDraw.Draw(im)
d.text((20, 10), "Letreiros de missão do Disco 1 — só a formatação (3×, fundo escuro)", fill="black", font=FT)
d.text((20, 44), "Fonte (Anton), branco, brilho e cores: os do PT atual, sem mudança. Muda a composição: “Missão” maior, palavra de baixo menor (mesmo corpo nas 4), margem esquerda comum.", fill=(60, 60, 60), font=FN)
d.text((20, 64), f"Verde: guia da margem esquerda (x = {MARGEM}). Amarelo: caixa da tinta de cada linha. Ciano: limite do brilho.", fill=(60, 60, 60), font=FN)
tab = []
for r, (n, t) in enumerate(NOMES):
    for c, (rot, a) in enumerate(versoes(n)):
        x0, y0 = 20 + c * (Wt * Z + 14), 112 + r * (Ht * Z + 56)
        if r == 0: d.text((x0, 88), rot, fill=(20, 20, 20), font=FN)
        im.paste(sobre(a).resize((Wt * Z, Ht * Z), Image.NEAREST), (x0, y0))
        cx = caixas(a)
        for q, cor in ((cx[0], (255, 220, 0)), (cx[1], (255, 220, 0)), (cx[3], (0, 220, 255))):
            d.rectangle((x0 + q[0] * Z, y0 + q[1] * Z, x0 + (q[2] + 1) * Z - 1, y0 + (q[3] + 1) * Z - 1), outline=cor)
        d.line((x0 + MARGEM * Z, y0, x0 + MARGEM * Z, y0 + Ht * Z), fill=(0, 255, 90))
        f = lambda q: f"{q[2] - q[0] + 1}×{q[3] - q[1] + 1}"
        d.text((x0, y0 + Ht * Z + 2), f"LETRAS  cima: início x {cx[0][0]}, {f(cx[0])}  ·  baixo: início x {cx[1][0]}, {f(cx[1])}  ·  conjunto {f(cx[2])}", fill=(60, 60, 60), font=FN)
        d.text((x0, y0 + Ht * Z + 22), f"BRILHO  x {cx[3][0]}–{cx[3][2]}, y {cx[3][1]}–{cx[3][3]} ({f(cx[3])})", fill=(60, 60, 60), font=FN)
        tab.append((t, rot, str(cx[0][0]), f(cx[0]), str(cx[1][0]), f(cx[1]), f(cx[2]), str(cx[2][2]), f"x {cx[3][0]}–{cx[3][2]} y {cx[3][1]}–{cx[3][3]}"))
im.save(L / "N1_missao_D1_JP_atual_reformatado.png"); print("N1", im.size)
with open(L / "N2_missao_D1_medidas.tsv", "w", encoding="utf-8") as fo:
    fo.write("letreiro\tversao\tcima_inicio_x\tcima_tinta_LxA\tbaixo_inicio_x\tbaixo_tinta_LxA\tconjunto_tinta_LxA\tfim_direito_x\tbrilho_limites\n")
    for l in tab: fo.write("\t".join(l) + "\n")
im = Image.new("RGB", (40 + 4 * (480 + 10), 100 + 3 * (272 + 30)), "white"); d = ImageDraw.Draw(im)
d.text((20, 10), "Letreiros de missão do Disco 1 na resolução nativa do PSP (480×272, 1×) — SIMULAÇÃO", fill="black", font=FT)
d.text((20, 44), "Linhas: JP, PT atual, PT reformatado. O minijogo do Disco 1 não abre pelo jogo: fundo escuro neutro e faixa na posição usada pelo jogo no Disco 2 (teste L8c).", fill=(60, 60, 60), font=FN)
for c, (n, t) in enumerate(NOMES):
    for r, (_, a) in enumerate(versoes(n)):
        q = Image.new("RGBA", (480, 272), (36, 36, 44, 255)); q.alpha_composite(Image.fromarray(a, "RGBA"), (68, 42))
        im.paste(q.convert("RGB"), (20 + c * 490, 96 + r * 302))
    d.text((20 + c * 490, 76), t, fill=(20, 20, 20), font=FN)
im.save(L / "N3_missao_D1_480x272_simulacao.png"); print("N3", im.size)
