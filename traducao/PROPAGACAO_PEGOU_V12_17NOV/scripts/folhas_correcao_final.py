#!/usr/bin/env python3
"""Folhas da correção final 17/11 (só leitura):
  A_love_*.png         — EN original | candidata rejeitada (inclinação JP) | restaurada (= EN): ícone, ícone pequeno, cut-in;
                         eixos/ângulos de cada palavra; identidade de pixels
  B_pegou_1x.png       — "Get!" JP | "Pegou!" v12 atual | amostra (g × 0,6, só eixo vertical), verde (D1 05, 10) e laranja (D2 113, 117), 1×
  B_pegou_4x.png       — o mesmo a 4× com as guias do Mike (ciano = faixa do "Get!"), base das letras (vermelho), limites laterais
  B_pegou_preench_4x.png — só o PREENCHIMENTO (sem contorno/sombra), com as medidas: topo, base, altura, largura, hastes, traços
  build/venv/bin/python folhas_correcao_final.py
"""
import contextlib, io, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); PG = Path(__file__).resolve().parent.parent
AF = PG / "ajuste_final"; R1 = PG / "candidatas"; AM = PG / "proporcoes/amostra_g060_T44"
T2 = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/_trabalho/png/d2"
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
OUT = PG / "proporcoes/folhas"


def sobre(p, esc=1, crop=None):
    im = p if isinstance(p, Image.Image) else Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, (96, 96, 96, 255)); bg.alpha_composite(im.convert("RGBA")); bg = bg.convert("RGB")
    if crop:
        bg = bg.crop(crop)
    return bg.resize((bg.size[0] * esc, bg.size[1] * esc), Image.NEAREST)


# ------------------------------------------------------------------ A. LOVE
def mascaras(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = (r > 180) & (g < 110) & (b < 110); zr = np.zeros(red.shape, bool); zr[38:66, 78:122] = True
    pink = (r > 180) & (b > 160) & (g < 160) & (r - g > 60); zp = np.zeros(red.shape, bool); zp[54:92, 10:56] = True
    return red & zr, pink & zp


def eixo(m):
    ys, xs = np.where(m); w, v = np.linalg.eigh(np.cov(np.vstack([xs, ys])))
    ang = np.degrees(np.arctan2(v[1, 1], v[0, 1])) % 180
    return (ang if ang < 90 else ang - 180), xs.mean(), ys.mean()


def folha_love():
    rej = AF / "orn118/_REJEITADA_inclinacao_jp"
    col = [("EN original (aprovado)", T2 / "en/image_ornament__ORN118.gim.png", T2 / "en/image_main__ORN118.gim.png", T2 / "en/image_cutin__CUT_ORN118.gim.png"),
           ("candidata anterior (REJEITADA: inclinação JP)", rej / "d2_ORN118_ornament_love.png", rej / "d2_ORN118_main_love.png", rej / "CUT_ORN118_love_inclinacao_jp.png"),
           ("RESTAURADA (= EN original)", AF / "orn118/d2_ORN118_ornament_EN_original.png", AF / "orn118/d2_ORN118_main_EN_original.png", AF / "candidatas/D2/CUT_ORN118.png")]
    en = np.array(Image.open(col[0][1]).convert("RGBA"))
    W = 128 * 3
    folha = Image.new("RGB", (3 * (W + 14) + 20, 3 * W + 270), (240, 240, 240)); d = ImageDraw.Draw(folha)
    d.text((10, 8), "A — Emblema dos dois abraçados: versão INGLESA ORIGINAL restaurada (sem ajuste de inclinação, posição ou lettering)", fill=(0, 0, 0), font=FB)
    for j, (tit, orn, peq, cut) in enumerate(col):
        x = 10 + j * (W + 14)
        d.text((x, 36), tit, fill=(170, 0, 0) if j == 1 else ((0, 110, 0) if j == 2 else (0, 0, 0)), font=F)
        a = np.array(Image.open(orn).convert("RGBA"))
        ang = [eixo(m) for m in mascaras(a.astype(int))]
        im = sobre(orn, 3); dd = ImageDraw.Draw(im)
        for (t, cx, cy), cor in zip(ang, ((255, 255, 0), (0, 255, 255))):
            tt = np.radians(t); L = 66
            px, py = (cx + .5) * 3, (cy + .5) * 3
            dd.line([(px - L * np.cos(tt), py - L * np.sin(tt)), (px + L * np.cos(tt), py + L * np.sin(tt))], fill=cor, width=2)
        folha.paste(im, (x, 58))
        ident = int((a != en).any(2).sum())
        d.text((x, 58 + W + 4), f"ícone 128×128 · 'Love' {ang[0][0]:.1f}°  'LOVE' {ang[1][0]:.1f}°", fill=(0, 0, 0), font=F)
        d.text((x, 58 + W + 22), f"pixels ≠ EN original: {ident}", fill=(0, 110, 0) if ident == 0 else (170, 0, 0), font=F)
        p = Image.open(peq).convert("RGBA"); pe = np.array(Image.open(col[0][2]).convert("RGBA"))
        folha.paste(sobre(peq, 4), (x, 58 + W + 50))
        d.text((x, 58 + W + 50 + p.size[1] * 4 + 4), f"ícone pequeno {p.size[0]}×{p.size[1]} · pixels ≠ EN: {int((np.array(p) != pe).any(2).sum())}",
               fill=(0, 0, 0), font=F)
        folha.paste(sobre(cut, 3), (x, 58 + W + 260))
        lab = "cut-in EN original ('Get!')" if j == 0 else ("cut-in v12 sobre o ícone rejeitado" if j == 1 else "cut-in v12 sobre o ícone EN original")
        d.text((x, 58 + 2 * W + 264), lab, fill=(0, 0, 0), font=F)
    folha = folha.crop((0, 0, folha.size[0], 58 + 2 * W + 290))
    folha.save(OUT / "A_love_EN_restaurado.png")


# ------------------------------------------------------------------ B. Pegou!
def preench(disco, k, cand, mestre):
    m = json.load(open(cand / f"medidas_d{disco}.json"))[str(k)]; M = np.load(mestre)
    cl = np.zeros((128, 128), np.float32); h, w = M.shape; cl[m["Y"]:m["Y"] + h, m["X"]:m["X"] + w] = M
    return cl >= 0.5


def corridas(lin):
    d = np.diff(np.r_[0, lin.astype(np.int8), 0]); return list(np.where(d == -1)[0] - np.where(d == 1)[0])


def medidas(mm, desc=None):
    n, lab, st, _ = cv2.connectedComponentsWithStats(mm.astype(np.uint8), 8)
    comp = sorted([i for i in range(1, n) if st[i, 4] >= 4], key=lambda i: st[i, 0])
    hs, vs, bases = [], [], []
    for idx, i in enumerate(comp):
        L = lab == i; ys, xs = np.where(L); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; h, w = y1 - y0, x1 - x0
        if h < 12:
            continue                                      # ponto do "!"
        hr = [r for y in range(y0 + int(.3 * h), y0 + int(.7 * h)) for r in corridas(L[y, x0:x1])]; hr = [r for r in hr if r < .6 * w] or hr
        vr = [r for x in range(x0 + int(.3 * w), x0 + max(int(.7 * w), int(.3 * w) + 1)) for r in corridas(L[y0:y1, x])]; vr = [r for r in vr if r < .6 * h] or vr
        hs.append(np.median(hr)); vs.append(np.median(vr))
        if idx != desc:
            bases.append(y1 - 1)
    ys, xs = np.where(mm)
    return dict(topo=int(ys.min()), fundo=int(ys.max()), alt=int(ys.max() - ys.min() + 1), x0=int(xs.min()), x1=int(xs.max()),
                larg=int(xs.max() - xs.min() + 1), base=int(max(bases)), hastes=sorted(set(int(v) for v in hs)), horiz=sorted(set(float(v) for v in vs if v <= 12)))   # > 12 = comprimento do "!"/haste do "t", não traço


def folha_pegou():
    casos = [("1", 5, "verde"), ("1", 10, "verde"), ("2", 113, "laranja"), ("2", 117, "laranja")]
    with contextlib.redirect_stdout(io.StringIO()):
        sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts"))
    linhas = []
    for disco, k, cor in casos:
        nome = f"CUT_ORN{k:02d}" if disco == "1" else f"CUT_ORN{k}"
        jpp = ROOT / ("build/imagens/jp" if disco == "1" else "build/imagens/disco2/jp") / f"image_cutin__{nome}.gim.png"
        linhas.append((disco, k, cor, nome, [jpp, R1 / f"D{disco}/{nome}.png", AM / f"D{disco}/{nome}.png"]))
    tit = ["'Get!' JP", "'Pegou!' v12 atual", "AMOSTRA (g × 0,6; só eixo vertical)"]
    # 1×
    f1 = Image.new("RGB", (3 * 150 + 170, len(linhas) * 150 + 60), (240, 240, 240)); d = ImageDraw.Draw(f1)
    d.text((10, 8), "B — 1×", fill=(0, 0, 0), font=FB)
    for j, t in enumerate(tit):
        d.text((170 + j * 150, 34), t[:22], fill=(170, 0, 0) if j == 2 else (0, 0, 0), font=F)
    for i, (disco, k, cor, nome, ps) in enumerate(linhas):
        d.text((10, 60 + i * 150 + 56), f"D{disco} {nome}\n({cor})", fill=(0, 0, 0), font=F)
        for j, p in enumerate(ps):
            f1.paste(sobre(p, 1), (170 + j * 150, 60 + i * 150))
    f1.save(OUT / "B_pegou_1x.png")
    # medidas (preenchimento): Get! = est["miolo"]; Pegou! = camada do mestre (atual / amostra)
    with contextlib.redirect_stdout(io.StringIO()):
        import ornamentos as o
    med = {}
    for disco, k, cor, nome, ps in linhas:
        if disco == "2":
            with contextlib.redirect_stdout(io.StringIO()):
                import disco2_imagens  # noqa: F401  (a partir daqui, ornamentos lê o Disco 2)
        get = o.estilo_get(113 if (disco, k) == ("2", 117) else k)["miolo"].astype(bool)   # 117: máscara contaminada pela arte → caixa padrão do D2 (= 113)
        atu = preench(disco, k, R1, R1 / "mestre_1x.npy"); ams = preench(disco, k, AM, AM / "mestre_1x_proporcao.npy")
        med[(disco, k)] = [(get, medidas(get)), (atu, medidas(atu, desc=2)), (ams, medidas(ams, desc=2))]
    E = 4; crop = (0, 66, 128, 128); W, H = 128 * E, (crop[3] - crop[1]) * E
    for modo in ("img", "pre"):
        f4 = Image.new("RGB", (3 * (W + 12) + 150, len(linhas) * (H + 70) + 70), (240, 240, 240)); d = ImageDraw.Draw(f4)
        d.text((10, 8), "B — 4×: " + ("imagem final" if modo == "img" else "só o PREENCHIMENTO das letras (sem contorno e sombra)") +
               " · ciano = guias do Mike (faixa do 'Get!') · vermelho = base das letras · verde = limites laterais", fill=(0, 0, 0), font=FB)
        for j, t in enumerate(tit):
            d.text((150 + j * (W + 12), 38), t, fill=(170, 0, 0) if j == 2 else (0, 0, 0), font=F)
        for i, (disco, k, cor, nome, ps) in enumerate(linhas):
            y = 60 + i * (H + 70)
            d.text((10, y + H // 2 - 10), f"D{disco} {nome}\n({cor})", fill=(0, 0, 0), font=F)
            g = med[(disco, k)][0][1]
            for j, p in enumerate(ps):
                x = 150 + j * (W + 12)
                mm, md = med[(disco, k)][j]
                if modo == "img":
                    im = sobre(p, E, crop)
                else:
                    a = np.full((128, 128, 3), 235, np.uint8); a[mm] = (60, 170, 60) if cor == "verde" else (240, 150, 40)
                    im = Image.fromarray(a).crop(crop).resize((W, H), Image.NEAREST)
                dd = ImageDraw.Draw(im)
                for gy in (g["topo"], g["fundo"] + 1):
                    dd.line([(0, (gy - crop[1]) * E), (W, (gy - crop[1]) * E)], fill=(0, 200, 230), width=2)
                dd.line([(0, (md["base"] + 1 - crop[1]) * E), (W, (md["base"] + 1 - crop[1]) * E)], fill=(230, 0, 0), width=2)
                for gx in (md["x0"], md["x1"] + 1):
                    dd.line([(gx * E, 0), (gx * E, H)], fill=(0, 160, 0), width=1)
                f4.paste(im, (x, y))
                d.text((x, y + H + 4), f"topo {md['topo']} · base das letras {md['base']} · fundo {md['fundo']} · altura {md['alt']} · largura {md['larg']}",
                       fill=(0, 0, 0), font=F)
                d.text((x, y + H + 22), f"hastes verticais {md['hastes']} · traços horizontais {md['horiz']}", fill=(0, 0, 0), font=F)
                if j:
                    d.text((x, y + H + 40), f"base − base do Get! = {md['base'] - g['base']:+d} px", fill=(170, 0, 0) if j == 1 else (0, 110, 0), font=F)
        f4.save(OUT / ("B_pegou_4x.png" if modo == "img" else "B_pegou_preench_4x.png"))
    js = {f"D{d_}_{k}": {n: v[1] for n, v in zip(("get", "v12_atual", "amostra"), vv)} for (d_, k), vv in med.items()}
    json.dump(js, open(OUT / "medidas_B.json", "w"), indent=1)
    for kk, v in js.items():
        print(kk, {n: (x["topo"], x["base"], x["fundo"], x["alt"], x["larg"], x["hastes"], x["horiz"]) for n, x in v.items()})


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    folha_love(); folha_pegou()
    print(sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
