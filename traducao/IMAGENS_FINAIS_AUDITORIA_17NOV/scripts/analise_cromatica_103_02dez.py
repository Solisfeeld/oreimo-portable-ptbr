#!/usr/bin/env python3
"""ORN103 — ANÁLISE cromática (02/12, pedido do Mike; só leitura, nenhuma candidata): JP × PT atual (orn103_centro_02dez) compostos sobre o
MESMO fundo de visualização (#282828). Por zona (centro r < 20, intermediária 20–40, externa 40–60; r = distância ao centro da luz) e por
classe (fundo visível / marca / sombra do texto): tons fraco (p10), médio (p50) e intenso (p90) da luminância, com HEX, HSL, alfa e
coordenadas. Mapas de faixa tonal (fraco < 55, médio 55–70, intenso > 70 de luminância sobre #282828) e amostras numeradas.
Saída: folhas/ORN103_analise_cromatica_02dez.png + candidatas/.../orn103_analise_cromatica_02dez/amostras.tsv
  build/venv/bin/python analise_cromatica_103_02dez.py"""
import colorsys, json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
sys.path.insert(0, str(Path(__file__).resolve().parent))
import aluna_en as M  # noqa: E402
import aluna_fundo_jp_01dez as FJ  # noqa: E402

N = M.SAI; B = M.ROOT / "build/imagens/disco2"; IF = Path(__file__).resolve().parents[1]; OUT = N / "orn103_analise_cromatica_02dez"
BG = np.array([40, 40, 40.]); LW = np.array([.299, .587, .114])
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15); FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 13)


def main():
    OUT.mkdir(exist_ok=False)
    jp = np.array(Image.open(B / "jp/image_ornament__ORN103.gim.png").convert("RGBA")).astype(float)
    pt = np.array(Image.open(N / "orn103_centro_02dez/ORN103_ornament_centro.png").convert("RGBA")).astype(float)
    comp = lambda a: a[..., :3] * a[..., 3:] / 255 + BG * (1 - a[..., 3:] / 255)
    cj, cp = comp(jp), comp(pt)
    F, info = FJ.fundo_jp(103); tc = np.load(N / "camada_texto_103.npy"); mw = np.load(N / "fundo_jp_r2_01dez/camada_marca_103_ENSINO_MEDIO.npy")
    s = json.load(open(N / "fundo_jp_r2_cor_01dez/medidas.json"))["103"]["sombra"]["parametros_corrigida"]
    ag = np.clip(s["ganho"] * M.brilho(tc, s["r"], s["sigma"]), 0, 1)
    yy, xx = np.mgrid[0:128, 0:128]; r = np.hypot(xx - 63.5, yy - 63.4)
    bj = (jp[..., :3].min(-1) > 200) & (jp[..., 3] > 200); bp = tc > 0.5; dj = ndi.distance_transform_edt(~bj)
    cor_pura = np.abs(jp[..., :3] - np.array([237, 105, 65])).max(-1) <= 2
    kanji = (info["marca"] | (cor_pura & (jp[..., 3] / 255 < 0.62 * F))) & ~bj & (dj > 3)
    regJ = {"fundo visível": ~kanji & (dj > 6) & ~bj & (jp[..., 3] > 0), "marca (kanji grande)": kanji & (dj > 6), "sombra do texto": (dj <= 6) & ~bj & ~kanji}
    regP = {"fundo visível": (mw < 0.05) & (ag < 0.03) & ~bp & (pt[..., 3] > 0), "marca (ENSINO MÉDIO)": (mw >= 0.5) & (ag < 0.03), "sombra do texto": (ag >= 0.03) & (tc < 0.5) & (mw < 0.5)}
    hx = lambda c: "#%02X%02X%02X" % tuple(np.round(c).astype(int))
    def hsl(c):
        h, l, s_ = colorsys.rgb_to_hls(*(c / 255)); return f"H{h * 360:.0f} S{s_:.2f} L{l * 255:.0f}"
    linhas = []; tab = ["zona\tclasse\timagem\ttom\tHEX\tHSL\talfa\tx\ty\tarea_%"]
    for zona, (r0, r1) in (("centro r<20", (0, 20)), ("intermediária r20–40", (20, 40)), ("externa r40–60", (40, 60))):
        z = (r >= r0) & (r < r1)
        for (nJ, mJ), (nP, mP) in zip(regJ.items(), regP.items()):
            par = []
            for img, c, a, m, nome in (("JP", cj, jp, mJ & z, nJ), ("PT", cp, pt, mP & z, nP)):
                am = []
                if m.sum():
                    L = c @ LW; ys, xs = np.where(m); Lm = L[m]
                    for tom, q in (("fraco", 10), ("médio", 50), ("intenso", 90)):
                        i = int(np.argmin(np.abs(Lm - np.percentile(Lm, q)))); y, x = int(ys[i]), int(xs[i]); v = c[y, x]
                        am.append((tom, v, x, y, a[y, x, 3])); tab.append(f"{zona}\t{nome}\t{img}\t{tom}\t{hx(v)}\t{hsl(v)}\t{a[y, x, 3]:.0f}\t{x}\t{y}\t{100 * m.sum() / z.sum():.1f}")
                par.append((img, nome, am, 100 * m.sum() / z.sum()))
            linhas.append((zona, par))
    (OUT / "amostras.tsv").write_text("\n".join(tab) + "\n", encoding="utf-8")
    # ---- folha
    E = 4; W = 1500; img_h = 128 * E
    def mapa(c, a, branco):
        L = c @ LW; o = np.zeros((128, 128, 3), np.uint8); o[:] = (40, 40, 40)
        vis = a[..., 3] > 0
        o[vis & (L < 55)] = (60, 80, 160); o[vis & (L >= 55) & (L < 70)] = (220, 160, 40); o[vis & (L >= 70)] = (230, 60, 40); o[branco] = (255, 255, 255)
        return Image.fromarray(o).resize((128 * E, 128 * E), Image.NEAREST)
    H = 40 + img_h + 30 + img_h + 40 + len(linhas) * 3 * 26 + 60
    out = Image.new("RGB", (W, H), (70, 70, 70)); d = ImageDraw.Draw(out)
    d.text((12, 10), "ORN103 — análise cromática sobre o mesmo fundo de visualização (#282828): JP × PT atual (só leitura)", font=FT, fill=(255, 255, 255))
    y0 = 40
    for i, (nome, c) in enumerate((("JP", cj), ("PT atual", cp))):
        x0 = 12 + i * (img_h + 30); out.paste(Image.fromarray(np.round(c).astype(np.uint8)).resize((img_h, img_h), Image.NEAREST), (x0, y0 + 18))
        d.text((x0, y0), f"{nome} (4×)", font=FT, fill=(255, 230, 120))
    xl = 12 + 2 * (img_h + 30)
    d.text((xl, y0 + 18), "Mapas de faixa tonal (abaixo):", font=FS, fill=(230, 230, 230))
    for j, (cc, t) in enumerate((((60, 80, 160), "fraco: lum < 55 (ex. #4E352D = 56)"), ((220, 160, 40), "médio: 55–70"), ((230, 60, 40), "intenso: > 70"), ((255, 255, 255), "texto branco"))):
        d.rectangle([xl, y0 + 44 + j * 22, xl + 16, y0 + 58 + j * 22], fill=cc); d.text((xl + 24, y0 + 44 + j * 22), t, font=FS, fill=(230, 230, 230))
    d.rectangle([xl, y0 + 150, xl + 40, y0 + 190], fill=(78, 53, 45)); d.text((xl + 48, y0 + 160), "#4E352D (referência do Mike)", font=FS, fill=(230, 230, 230))
    y1 = y0 + 18 + img_h + 12
    for i, (nome, c, a, br) in enumerate((("JP", cj, jp, bj), ("PT atual", cp, pt, bp))):
        x0 = 12 + i * (img_h + 30); out.paste(mapa(c, a, br), (x0, y1 + 18)); d.text((x0, y1), f"{nome}: faixas tonais", font=FT, fill=(255, 230, 120))
    y = y1 + 18 + img_h + 20
    d.text((12, y), "zona / classe            área   tons JP (fraco · médio · intenso) [x,y alfa]                        tons PT (fraco · médio · intenso) [x,y alfa]", font=FM, fill=(255, 230, 120)); y += 24
    for zona, par in linhas:
        (iJ, nJ, aJ, pJ), (iP, nP, aP, pP) = par
        d.text((12, y + 4), f"{zona[:13]:13s} {nJ[:16]:16s}", font=FM, fill=(220, 220, 220)); d.text((12, y + 4 + 13), f"{'':13s} JP {pJ:4.1f}% PT {pP:4.1f}%", font=FS, fill=(200, 200, 200))
        for k, am in enumerate((aJ, aP)):
            x = 330 + k * 580
            if not am:
                d.text((x, y + 6), "— (não ocorre)", font=FS, fill=(200, 200, 200)); continue
            for t, (tom, v, px, py, al) in enumerate(am):
                xs_ = x + t * 190; d.rectangle([xs_, y, xs_ + 34, y + 34], fill=tuple(np.round(v).astype(int).tolist()))
                d.text((xs_ + 40, y + 2), hx(v), font=FM, fill=(255, 255, 255)); d.text((xs_ + 40, y + 18), f"[{px},{py} α{al:.0f}]", font=FS, fill=(210, 210, 210))
        y += 42
    out = out.crop((0, 0, W, y + 10)); p = IF / "folhas/ORN103_analise_cromatica_02dez.png"; out.save(p); p.chmod(0o444); print(p, out.size)
    print("\n".join(tab))


if __name__ == "__main__":
    main()
