#!/usr/bin/env python3
"""G-7 (15/12/2026): folha de conferência do ORN126 — JP × EN × PT atual (aprovado, x 17) × candidata com o recuo do JP (8,7 px).
Linhas: 1:1 sobre cinza e xadrez; ampliação ×5 sem suavização com a medida do recuo (eixo inclinado de 14,9°: ciano = borda interna
da faixa verde, magenta = 1ª letra, vermelho = recuo) e, na candidata, o contorno tracejado laranja do "!" que fica fora da área
visível (desenhado na margem, fora da textura). Uso: build/venv/bin/python g7_folha_orn126_15dez.py CANDIDATA.png X_INICIO SAIDA.png"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
IF = Path(__file__).resolve().parents[2] / "IMAGENS_FINAIS_AUDITORIA_17NOV"
sys.path.insert(0, str(IF / "scripts"))
import records_126 as r  # noqa: E402
import medir_recuo_126 as m  # noqa: E402

K, MARG = 5, 14  # ampliação; margem à direita (px da textura) para mostrar o que sai da área visível
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FTB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)


def exclamacao_fora(x0):
    """cobertura do '!' numa tela 128+MARG de largura (mesma geometria do render_linha)"""
    def lin(t):
        f = ImageFont.truetype(r.FONTE, r.CORPO * r.K)
        yc = r.YC + np.tan(np.radians(r.ANG)) * (x0 - r.X0); P = 64
        im = Image.new("L", ((128 + 2 * P) * r.K, (128 + 2 * P) * r.K), 0); d = ImageDraw.Draw(im); x = (x0 + P) * r.K
        for ch in t:
            d.text((x, (yc + P) * r.K), ch, font=f, anchor="lm", fill=255); x += f.getlength(ch)
        im = im.rotate(-r.ANG, resample=Image.BICUBIC, center=((x0 + P) * r.K, (yc + P) * r.K))
        im = im.crop((P * r.K, P * r.K, (P + 128 + MARG) * r.K, (P + 128) * r.K))
        return np.array(im.resize((128 + MARG, 128), Image.BOX)).astype(float) / 255
    return np.clip(lin(r.FRASE) - lin(r.FRASE[:-1]), 0, 1)


def xadrez(w, h, n=4):
    yy, xx = np.mgrid[0:h, 0:w]; c = np.where(((yy // n + xx // n) % 2) == 0, 200, 150)
    return np.stack([c] * 3, -1).astype(float)


def comp(a, fundo):
    al = a[..., 3:4] / 255.0; return np.clip(a[..., :3] * al + fundo * (1 - al) + .5, 0, 255).astype(np.uint8)


def main(cand, x0, saida):
    x0 = float(x0)
    cols = [("1 JP original", r.JP), ("2 EN original", r.EN), ("3 PT atual (aprovado; x 17)", IF / "candidatas/d2/records/ORN126_ornament.png"),
            (f"4 CANDIDATA: recuo do JP (x {x0})", Path(cand))]
    W = (128 + MARG) * K; pad = 10
    folha = Image.new("RGB", (pad + 4 * (W + pad), 40 + 140 + 128 * K + 90), (32, 32, 32)); d = ImageDraw.Draw(folha)
    d.text((pad, 8), "G-7 · ORN126 (D2, image_ornament/ORN126.gim, 128×128) · 1:1 sobre cinza e xadrez · ×5 sem suavização · "
           "recuo medido ao longo do eixo inclinado de 14,9° (ciano = faixa verde, magenta = 1ª letra, vermelho = recuo)",
           font=FT, fill=(255, 220, 120))
    for i, (nome, p) in enumerate(cols):
        a = np.array(Image.open(p).convert("RGBA")).astype(float); x = pad + i * (W + pad)
        d.text((x, 30), nome, font=FTB, fill=(235, 235, 235))
        folha.paste(Image.fromarray(comp(a, np.array([128, 128, 128.]))), (x, 52))
        folha.paste(Image.fromarray(comp(a, xadrez(128, 128))), (x + 128 + 8, 52))
        # ampliação: textura + margem (fundo escuro = fora da textura)
        g = np.full((128, 128 + MARG, 3), 60, np.uint8); g[:, :128] = comp(a, np.array([128, 128, 128.]))  # margem cinza-escura = fora da textura
        z = Image.fromarray(np.kron(g, np.ones((K, K, 1), np.uint8))); dz = ImageDraw.Draw(z)
        dz.line([(128 * K, 0), (128 * K, 128 * K)], fill=(255, 255, 255), width=1)
        mr = m.recuo(np.array(Image.open(p).convert("RGBA")))
        U, N = m.U, m.N
        def P(s, t): return ((s * U[0] + t * N[0]) * K, (s * U[1] + t * N[1]) * K)
        for s, cor in ((mr["borda"], (0, 220, 255)), (mr["s0"], (255, 0, 220))):
            dz.line([P(s, mr["t"] - 5), P(s, mr["t"] + 5)], fill=cor, width=3)
        dz.line([P(mr["borda"], mr["t"]), P(mr["s0"], mr["t"])], fill=(255, 0, 0), width=3)
        extra = ""
        if i == 3:
            e = exclamacao_fora(x0)
            ys, xs = np.where(e > 0.1)
            for yy, xx in zip(ys, xs):  # "!" fantasma: laranja com a intensidade da cobertura; borda laranja forte
                v = float(e[yy, xx]); c = tuple(int(60 + (q - 60) * v) for q in (255, 150, 0))
                dz.rectangle([xx * K, yy * K, xx * K + K - 1, yy * K + K - 1], fill=c, outline=(255, 150, 0))
            a8 = np.array(Image.open(p).convert("RGBA")); vis = a8[..., 3] > 0
            visivel = (e[:, :128] * vis).sum() / max(e.sum(), 1e-9)
            extra = f" · '!' visível: {100 * visivel:.0f} % (laranja = onde ele cairia, fora da área visível)"
        y0 = 52 + 128 + 12
        folha.paste(z, (x, y0))
        d.text((x, y0 + 128 * K + 6), f"recuo faixa verde → 1ª letra: {mr['recuo']:.1f} px", font=FTB,
               fill=(255, 120, 120) if i < 3 else (255, 200, 80))
        d.text((x, y0 + 128 * K + 26), f"último pixel de texto: x {mr['ultimo_px'][0]} (área visível até x 126; linha branca = fim da textura)",
               font=FT, fill=(210, 210, 210))
        if extra:
            d.text((x, y0 + 128 * K + 44), extra.strip(" ·"), font=FT, fill=(255, 170, 60))
    folha.save(saida, optimize=True); print(folha.size)


if __name__ == "__main__":
    main(*sys.argv[1:4])
