#!/usr/bin/env python3
"""Lote 8: prévias dos 4 letreiros de missão do Disco 2 — v5 (correção de orientação do Mike, 15/11): composição da
v3 ("Missão" grande e igual nos quatro), palavras de baixo menores e todas no MESMO corpo, margem esquerda comum = a
do JP. M1: JP × PT v3 × PT v5 (2×) com a guia da margem esquerda e as caixas de tinta e de brilho; M2: medidas
(letras separadas de contorno/brilho); M3: resolução nativa (1×) sobre um quadro real do minijogo."""
import glob
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
L = E / "PREVIAS_PARA_AVALIACAO/LOTE_08"; R = E / "RECURSOS_CORRIGIDOS/imagens"
FT = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 22)
FN = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 15)
NOMES = (("bd_mstart", "Missão Iniciada!"), ("bd_mclear", "Missão Cumprida!"), ("bd_mlost", "Missão Fracassada!"), ("bd_mcomp", "Missão Completa!"))
MARGEM = 11
def ld(p): return np.array(Image.open(p).convert("RGBA"))
def sobre(a, cor=(36, 36, 44)):
    b = Image.new("RGBA", (a.shape[1], a.shape[0]), cor + (255,)); b.alpha_composite(Image.fromarray(a, "RGBA")); return b.convert("RGB")
def caixas(a):
    a = a.astype(int); let = (a[..., :3].min(-1) > 235) & (a[..., 3] > 230); vis = a[..., 3] > 8
    prof = let.sum(1); meio = 45 + int(np.argmin(prof[45:66]))
    def bb(m):
        y, x = np.where(m); return (x.min(), y.min(), x.max(), y.max())
    t = let.copy(); t[meio:] = False; b = let.copy(); b[:meio] = False
    return bb(t), bb(b), bb(let), bb(vis)
def versoes(n):
    return [("JP original", ld(glob.glob(str(E / f"_trabalho/png/d2/jp/*__{n}.gim.png"))[0])),
            ("PT v3 (referência do Mike)", ld(R / f"d2_{n}_v3.png")),
            ("PT v5 (corrigido: baixo uniforme, margem comum)", ld(R / f"d2_{n}_v5.png"))]
Z = 3
im = Image.new("RGB", (40 + 3 * (256 * Z + 14), 116 + 4 * (104 * Z + 56)), "white"); d = ImageDraw.Draw(im)
d.text((20, 10), "Letreiros de missão do Disco 2 — JP × PT v3 × PT v5 (3×, fundo escuro)", fill="black", font=FT)
d.text((20, 44), f"Verde: guia vertical da margem esquerda (x = {MARGEM}, onde começa a tinta do JP). Amarelo: caixa da TINTA de cada linha. Ciano: limite do contorno/brilho.", fill=(60, 60, 60), font=FN)
d.text((20, 64), "Embaixo de cada imagem: medidas das letras (tinta) e, separadas, as do brilho.", fill=(60, 60, 60), font=FN)
tab = []
for r, (n, t) in enumerate(NOMES):
    for c, (rot, a) in enumerate(versoes(n)):
        x0, y0 = 20 + c * (256 * Z + 14), 112 + r * (104 * Z + 56)
        if r == 0: d.text((x0, 88), rot, fill=(20, 20, 20), font=FN)
        im.paste(sobre(a).resize((256 * Z, 104 * Z), Image.NEAREST), (x0, y0))
        cx = caixas(a)
        for q, cor in ((cx[0], (255, 220, 0)), (cx[1], (255, 220, 0)), (cx[3], (0, 220, 255))):
            d.rectangle((x0 + q[0] * Z, y0 + q[1] * Z, x0 + (q[2] + 1) * Z - 1, y0 + (q[3] + 1) * Z - 1), outline=cor)
        d.line((x0 + MARGEM * Z, y0, x0 + MARGEM * Z, y0 + 104 * Z), fill=(0, 255, 90))
        f = lambda q: f"{q[2] - q[0] + 1}×{q[3] - q[1] + 1}"
        d.text((x0, y0 + 104 * Z + 2), f"LETRAS  cima: início x {cx[0][0]}, {f(cx[0])}  ·  baixo: início x {cx[1][0]}, {f(cx[1])}  ·  conjunto {f(cx[2])}", fill=(60, 60, 60), font=FN)
        d.text((x0, y0 + 104 * Z + 22), f"BRILHO  x {cx[3][0]}–{cx[3][2]}, y {cx[3][1]}–{cx[3][3]} ({f(cx[3])})", fill=(60, 60, 60), font=FN)
        tab.append((t, rot, str(cx[0][0]), f(cx[0]), str(cx[1][0]), f(cx[1]), f(cx[2]), str(cx[2][2]), f"x {cx[3][0]}–{cx[3][2]} y {cx[3][1]}–{cx[3][3]}", f(cx[3])))
for f_ in glob.glob(str(L / "M1_missao_D2_*.png")): Path(f_).unlink()
im.save(L / "M1_missao_D2_JP_v3_v5_margem_e_medidas.png"); print("M1", im.size)
with open(L / "M2_missao_D2_medidas.tsv", "w", encoding="utf-8") as fo:
    fo.write("letreiro\tversao\tcima_inicio_x\tcima_tinta_LxA\tbaixo_inicio_x\tbaixo_tinta_LxA\tconjunto_tinta_LxA\tfim_direito_x\tbrilho_limites\tbrilho_LxA\n")
    for l in tab: fo.write("\t".join(l) + "\n")
qd = sorted(glob.glob("/home/mike/Documentos/Oreimo/testes/inspecao_grafica/execucoes/L8c_minijogo_depois/f/*partida*.png"))[5]
fundo = Image.open(qd).convert("RGBA")
im = Image.new("RGB", (40 + 4 * (480 + 10), 100 + 2 * (272 + 30)), "white"); d = ImageDraw.Draw(im)
d.text((20, 10), "Letreiros de missão na resolução nativa do PSP (480×272, 1×) — SIMULAÇÃO sobre um quadro real do minijogo", fill="black", font=FT)
d.text((20, 44), "Em cima: JP. Embaixo: PT v5. Posição da faixa: a que o jogo usou para 'Missão Fracassada!' no teste L8c.", fill=(60, 60, 60), font=FN)
for c, (n, t) in enumerate(NOMES):
    vs = versoes(n)
    for r, a in enumerate((vs[0][1], vs[2][1])):
        q = fundo.copy(); q.alpha_composite(Image.fromarray(a, "RGBA"), (68, 42))
        im.paste(q.convert("RGB"), (20 + c * 490, 96 + r * 302))
    d.text((20 + c * 490, 76), t, fill=(20, 20, 20), font=FN)
im.save(L / "M3_missao_D2_480x272_simulacao.png"); print("M3", im.size)
