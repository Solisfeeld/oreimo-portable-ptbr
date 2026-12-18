#!/usr/bin/env python3
"""ANÁLISE (nada é alterado) — first.dat › logo/tt_cesa.gim, tela de aviso da tradução (pedido do Mike, 18/11): JP × EN × PT.
  * ritmo vertical medido no JP (faixas de tinta por linha, margens, área do conteúdo);
  * tipografia medida no EN (D2; o D1 EN = JP): título e corpo ajustados SEPARADAMENTE com a Saira (OFL, a mesma família
    usada no PIC1) por mínimos quadrados contra a cobertura do texto EN (a ilustração é excluída pela cor), com a largura
    de cada linha EN igual à medida;
  * comparação visual: o próprio texto EN renderizado com a Saira ajustada e com a fonte atual da PT (M PLUS Rounded 1c).
Saídas: folhas/tt_cesa_analise_JP_EN_PT.png e candidatas/_testes_TTCESA/medidas_analise.json
  build/venv/bin/python analise_tt_cesa.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
SAIRA = ROOT / "ferramentas/fontes/saira/Saira[wdth,wght].ttf"; MR = ROOT / "ferramentas/fontes/mplusrounded1c"
JP, EN, PT = OUT / "dados/d1_jp_tt_cesa.png", OUT / "dados/d2_en_tt_cesa.png", OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png"
SAI = OUT / "candidatas/_testes_TTCESA"
K = 6
# ajuste (medido): título Saira peso 600 / largura 100 / 20,5 px; corpo Saira peso 500 / largura 112 / 16,5 px;
# espaçamento entre letras e entre palavras (px) ajustados aos vãos medidos no EN (letras ~1,0–1,45 px, palavras ~6–7 px)
TITULO = dict(corpo=20.5, peso=600, largura=100, track=-0.5, palavra=1.3, cor=(205, 63, 31))
CORPO = dict(corpo=16.5, peso=500, largura=112, track=-0.6, palavra=1.4, cor=(103, 103, 103))
LINHAS_EN = [("This is a free fan-translation patch", 33, 51, 126, 447, TITULO), ("made by Rinjinbu Translations", 53, 72, 153, 422, TITULO),
             ("If you haven't already done so,", 86, 101, 170, 400, CORPO), ("please consider supporting the", 103, 118, 166, 405, CORPO),
             ("original creators by buying a", 120, 135, 174, 391, CORPO), ("a digital version via Japanese PSN", 153, 168, 154, 417, CORPO)]


def cobertura(a, y0, y1, x0, x1, cor):
    sub = a[y0:y1 + 1, x0:x1 + 1, :3]; lum = sub.mean(-1)
    bg = np.array([np.median(sub[i][lum[i] > 215], 0) for i in range(len(sub))])
    den = bg - np.array(cor, float)
    t = ((bg[:, None] - sub) * den[:, None]).sum(-1) / np.maximum((den * den).sum(-1), 1)[:, None]
    res = np.linalg.norm(bg[:, None] - t[..., None] * den[:, None] - sub, axis=-1)
    t[res > 30] = 0                                           # ilustração (cor fora do segmento fundo–texto)
    return np.clip(t, 0, 1)


def fonte_saira(p):
    f = ImageFont.truetype(str(SAIRA), int(round(p["corpo"] * K))); f.set_variation_by_axes([p["peso"], p["largura"]]); return f


def render(txt, f, track, palavra, base, x0, H, W):
    im = Image.new("L", (W * K + 600, H * K), 0); d = ImageDraw.Draw(im); x = 40 * K
    for ch in txt:
        d.text((x, base * K), ch, font=f, anchor="ls", fill=255); x += f.getlength(ch) + track * K + (palavra * K if ch == " " else 0)
    a = np.array(im); cols = np.where(a.max(0) > 0)[0]; s = int(round(x0 * K)) - cols.min()
    out = np.zeros((H * K, W * K)); src = a[:, max(0, -s):]
    w = min(W * K - max(s, 0), src.shape[1]); out[:, max(s, 0):max(s, 0) + w] = src[:, :w]
    return out.reshape(H, K, W, K).mean((1, 3)) / 255


def faixas(a, x0, x1, y0, y1):
    lum = a[..., :3].mean(-1); cov = np.zeros(lum.shape)
    for y in range(y0, y1 + 1):
        l = lum[y, x0:x1 + 1]; bg = np.median(l[l > 200]); cov[y, x0:x1 + 1] = np.clip((bg - l) / (bg - 70), 0, 1)
    r = (cov > 0.25).any(1); out = []; y = 0
    while y < len(r):
        if r[y]:
            s = y
            while y < len(r) and r[y]:
                y += 1
            cs = np.where((cov[s:y] > 0.25).any(0))[0]; out.append(dict(y=[s, y - 1], altura=y - s, x=[int(cs.min()), int(cs.max())]))
        else:
            y += 1
    return out


def main():
    SAI.mkdir(parents=True, exist_ok=True)
    j = np.array(Image.open(JP).convert("RGBA")).astype(float); e = np.array(Image.open(EN).convert("RGBA")).astype(float)
    p = np.array(Image.open(PT).convert("RGBA")).astype(float)
    med = dict(jp=faixas(j, 64, 415, 11, 260), pt_atual=faixas(p, 64, 415, 11, 260))
    for k in ("jp", "pt_atual"):
        L = med[k]; corpo = L[1:]
        med[k + "_resumo"] = dict(titulo_y=L[0]["y"], titulo_altura=L[0]["altura"], titulo_x=L[0]["x"],
                                  vao_titulo_1a_linha=corpo[0]["y"][0] - L[0]["y"][1] - 1,
                                  passo_linhas=[corpo[i + 1]["y"][0] - corpo[i]["y"][0] for i in range(len(corpo) - 1)],
                                  altura_tinta_linhas=sorted({c["altura"] for c in corpo}), margem_esq=min(c["x"][0] for c in corpo) - 61,
                                  margem_dir=418 - max(c["x"][1] for c in corpo), ultima_linha_ate_y=corpo[-1]["y"][1], fundo_painel_y=263)
    # comparação tipográfica: texto EN | Saira ajustada | fonte atual da PT (mesmo texto, mesma largura de linha)
    blocos = []; erros = []
    mr = {id(TITULO): ImageFont.truetype(str(MR / "MPLUSRounded1c-ExtraBold.ttf"), int(round(17.5 * K))),
          id(CORPO): ImageFont.truetype(str(MR / "MPLUSRounded1c-Medium.ttf"), int(round(13.2 * K)))}
    for txt, y0, y1, xl, xr, prm in LINHAS_EN:
        c = cobertura(e, y0 - 3, y1 + 3, xl - 3, xr + 30, prm["cor"]); H, W = c.shape
        f = fonte_saira(prm); melhor = None
        for b in np.arange(y1 - y0 - 6, y1 - y0 + 3.01, 0.25):
            r = render(txt, f, prm["track"], prm["palavra"], b + 3, 3, H, W); er = float(np.abs(r - c).mean())
            if melhor is None or er < melhor[0]:
                melhor = (er, r, b)
        rm = render(txt, mr[id(prm)], 0, 0, melhor[2] + 3, 3, H, W)
        erros.append(dict(linha=txt, erro_saira=round(melhor[0], 3), tinta_saira_sobre_en=round(float(melhor[1].sum() / c.sum()), 3),
                          tinta_fonte_pt_atual_sobre_en=round(float(rm.sum() / c.sum()), 3)))
        blocos.append((c, melhor[1], rm))
    med["ajuste_fonte"] = dict(titulo={k: v for k, v in TITULO.items()}, corpo={k: v for k, v in CORPO.items()}, linhas=erros)
    json.dump(med, open(SAI / "medidas_analise.json", "w"), indent=1, ensure_ascii=False)
    # folha
    FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)

    def rot(t, w, fo=FT, h=24):
        im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im

    def sobre_escuro(arr):
        im = Image.fromarray(arr.astype(np.uint8), "RGBA"); bg = Image.new("RGBA", im.size, (40, 40, 40, 255)); bg.alpha_composite(im)
        return bg.convert("RGB").resize((im.size[0] * 2, im.size[1] * 2), Image.NEAREST)
    tres = [("JP original", j), ("EN original (D2)", e), ("PT atual", p)]
    topo = Image.new("RGB", (3 * 1024 + 40, 544 + 24), "white")
    for i, (n, arr) in enumerate(tres):
        im = sobre_escuro(arr); d = ImageDraw.Draw(im)
        if n != "EN original (D2)":
            for fx in med["jp" if n.startswith("JP") else "pt_atual"]:
                d.rectangle([fx["x"][0] * 2, fx["y"][0] * 2, fx["x"][1] * 2 + 1, fx["y"][1] * 2 + 1], outline=(0, 140, 255))
        topo.paste(rot(n + " (2×) — azul = faixas de tinta medidas", 1024), (i * 1044, 0)); topo.paste(im, (i * 1044, 24))
    R = lambda jr, jp_: med[jr]
    rj, rp = med["jp_resumo"], med["pt_atual_resumo"]
    txt = [f"JP: título y {rj['titulo_y'][0]}–{rj['titulo_y'][1]} ({rj['titulo_altura']} px) · vão título→1ª linha {rj['vao_titulo_1a_linha']} px · "
           f"8 linhas, tinta {rj['altura_tinta_linhas']} px, passo {sorted(set(rj['passo_linhas']))} px (sem espaço extra entre parágrafos) · "
           f"margens esq. {rj['margem_esq']} / dir. {rj['margem_dir']} px · conteúdo até y {rj['ultima_linha_ate_y']} (painel até 263)",
           f"PT atual: título y {rp['titulo_y'][0]}–{rp['titulo_y'][1]} ({rp['titulo_altura']} px) · vão título→1ª linha {rp['vao_titulo_1a_linha']} px · "
           f"tinta {rp['altura_tinta_linhas']} px, passo {sorted(set(rp['passo_linhas']))} px · margens esq. {rp['margem_esq']} / dir. {rp['margem_dir']} px "
           f"· fonte M PLUS Rounded 1c (ExtraBold 17,5 / Medium 13,2) — NÃO é a do EN",
           f"EN: título Saira peso {TITULO['peso']} larg. {TITULO['largura']} {TITULO['corpo']} px · corpo Saira peso {CORPO['peso']} larg. {CORPO['largura']} "
           f"{CORPO['corpo']} px · sem inclinação · texto centralizado ao lado da ilustração · títulos passo 20 px, corpo passo 17 px"]
    linhas_txt = [rot(t, 3 * 1044, FT, 22) for t in txt]
    S = 3; comp = []
    for (c, r, rm), er in zip(blocos, erros):
        W = c.shape[1]
        def z(x, cor):
            a = 255 - x[..., None] * (255 - np.array(cor)); return Image.fromarray(a.clip(0, 255).astype(np.uint8)).resize((W * S, x.shape[0] * S), Image.NEAREST)
        cor = (205, 63, 31) if c is blocos[0][0] or c is blocos[1][0] else (103, 103, 103)
        lin = Image.new("RGB", (3 * (W * S + 20), c.shape[0] * S + 22), "white")
        for i, (nm, x) in enumerate((("EN original", c), (f"Saira ajustada (tinta {er['tinta_saira_sobre_en']:.2f}× EN)", r),
                                     (f"fonte da PT atual (tinta {er['tinta_fonte_pt_atual_sobre_en']:.2f}× EN)", rm))):
            lin.paste(rot(nm, W * S, FT, 20), (i * (W * S + 20), 0)); lin.paste(z(x, cor), (i * (W * S + 20), 22))
        comp.append(lin)
    Wm = max([topo.size[0]] + [c.size[0] for c in comp])
    partes = [rot("tt_cesa — ANÁLISE JP × EN × PT (nada alterado)", Wm, FB, 28), topo] + linhas_txt + \
             [rot("Tipografia (3×): cada linha do EN × o mesmo texto com a Saira ajustada × o mesmo texto com a fonte atual da PT", Wm, FB, 28)] + comp
    H = sum(x.size[1] + 6 for x in partes); folha = Image.new("RGB", (Wm, H), "white"); y = 0
    for x in partes:
        folha.paste(x, (0, y)); y += x.size[1] + 6
    folha.save(OUT / "folhas/tt_cesa_analise_JP_EN_PT.png")
    print(json.dumps({k: v for k, v in med.items() if k.endswith("resumo") or k == "ajuste_fonte"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
