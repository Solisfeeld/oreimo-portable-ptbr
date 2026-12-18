#!/usr/bin/env python3
"""first.dat › logo/tt_cesa.gim (D1 = D2) — tela de aviso da tradução, corrigida (pedido do Mike, 18/11):
  * tipografia do EN (D2), medida e ajustada em analise_tt_cesa.py: Saira (OFL) — título peso 600 / largura 100,
    corpo peso 500 / largura 112, sem inclinação, espaçamento entre letras e entre palavras do EN;
  * ALTURA = CORPO DA LETRA, sem diacríticos: maiúsculas sem acento (altura das versais) e minúsculas sem haste, sem
    descendente e sem acento (altura-x). Til, cedilha, acentos, hastes e descendentes NÃO entram na medida principal (a
    "altura total" com eles é medida à parte, só para informação). Medida em cada letra nas suas colunas centrais:
    altura = Σ das linhas da maior cobertura (conta o antisserrilhado como fração de pixel);
  * o corpo da fonte do título e o do texto são os MENORES em que versais E altura-x ficam ≥ as do EN (nunca menores);
  * ritmo vertical do JP: título centrado na faixa do título JP (y 23–43); vão livre título → corpo da 1ª linha = 16 px
    (JP); vão livre entre o corpo de uma linha e o da seguinte = 8 px (JP: kanji de 16 px em passo de 24 px) → passo =
    versal + 8; sem espaço extra entre parágrafos (o JP não tem); margem esquerda x 71 (JP), linhas até x 409 (JP);
  * texto: o mesmo da PT anterior, com a grafia do grupo corrigida (Solisfeeld); o link quebra em duas linhas no "/"
    (inteiro passa da largura útil); última linha sem palavra solta;
  * painel, moldura, fundo: pixels do JP; só o interior do texto é limpo (mesma limpeza da PT anterior) e o texto é
    composto por cima; cores da PT anterior (cinza 103, vermelho 209,75,45); paleta = a do JP (P8).
O anterior (M PLUS Rounded 1c) fica em candidatas/_HISTORICO_TTCESA/.
  build/venv/bin/python tt_cesa_pt.py
"""
import json, shutil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
D = OUT / "dados"; HIST = OUT / "candidatas/_HISTORICO_TTCESA"
SAIRA = ROOT / "ferramentas/fontes/saira/Saira[wdth,wght].ttf"; MR = ROOT / "ferramentas/fontes/mplusrounded1c"
K = 8
PX_TITULO_APROVADO, PX_CORPO_APROVADO = 22.5, 16.75          # corpos aprovados (Mike, 18/11)
CINZA, VERMELHO = (103, 103, 103), (209, 75, 45)
TITULO_TXT = "Tradução em português brasileiro"
# (trechos (texto, vermelho?)) por linha — quebra fixa (ver docstring)
CORPO_TXT = [[("Esta é uma tradução de fã, gratuita e sem", False)],
             [("fins lucrativos, para o português brasileiro,", False)],
             # "realizada pela equipe" (Mike, 20/11): Solisfeeld é a EQUIPE de tradução, não o nome do projeto
             [("realizada pela equipe ", False), ("Solisfeeld", True), (".", False)],
             [("A referência oficial do projeto é o site:", False)],
             # endereço exibido SEM "https://" (Mike, 18/11) → cabe inteiro numa linha no corpo aprovado (x 71–390,7).
             # Só o texto da imagem; a URL real do projeto (configuração, documentação, links) não muda.
             [("solisfeeld.github.io/oreimo-portable-ptbr/", True)],
             [("Se recebeu esta tradução por outro meio,", False)],
             [("confira lá a versão oficial. E, se ainda não", False)],
             [("tem o jogo, apoie os criadores comprando", False)],
             [("o original.", False)]]
TIT = dict(peso=600, largura=100, track=-0.7, palavra=1.3)   # −0,7: dentro da faixa medida no EN (−0,07 a −0,9) e o título cabe nas margens do JP
COR = dict(peso=500, largura=112, track=-0.6, palavra=1.4)
X_ESQ, X_DIR, CENTRO = 71, 409, (61 + 418) / 2
JP_TITULO_Y = (23, 43); VAO_TITULO, VAO_LINHAS = 16, 8
VERSAIS = set("ABCDEFGHIKLMNOPRSTUVWXYZ")              # sem J/Q (descendem em algumas fontes)
XALT = set("acemnorsuvwxz")                              # sem haste, sem descendente, sem acento
# EN medido (mesmo método) — preenchido por medir_en()


def fonte_saira(px, p):
    f = ImageFont.truetype(str(SAIRA), int(round(px * K))); f.set_variation_by_axes([p["peso"], p["largura"]]); return f


ACIMA, ABAIXO = 26, 8                                     # faixa de cada linha (px acima / abaixo da linha de base)


def compor_linha(trechos, f, p, x0, base, W=512, alinhar_centro=None):
    """desenha a linha letra a letra (alta-res) numa faixa própria [base−ACIMA, base+ABAIXO). Devolve (cobertura alta-res da
    faixa, máscara 'vermelho', caixas por letra [(char, x0_px, x1_px)], largura, y0 da faixa). base inteira ou fracionária."""
    txt = "".join(t for t, _ in trechos)
    adv = [f.getlength(c) + p["track"] * K + (p["palavra"] * K if c == " " else 0) for c in txt]
    larg = (sum(adv) - p["track"] * K) / K
    if alinhar_centro is not None:
        x0 = alinhar_centro - larg / 2
    yf = int(np.floor(base)) - ACIMA; Hf = ACIMA + ABAIXO + 1
    faixa = np.zeros((Hf * K, W * K), np.float32); verm = np.zeros_like(faixa, dtype=bool)
    x = x0 * K; caixas = []; i = 0
    for t, vm in trechos:
        for c in t:
            im = Image.new("L", (int(f.size * 2.5), Hf * K), 0)
            ImageDraw.Draw(im).text((int(f.size * 0.5), (base - yf) * K), c, font=f, anchor="ls", fill=255)
            g = np.array(im).astype(np.float32) / 255; xi = int(round(x)) - int(f.size * 0.5)
            xa, xb = max(0, xi), min(W * K, xi + g.shape[1]); src = g[:, xa - xi:xb - xi]
            faixa[:, xa:xb] = np.maximum(faixa[:, xa:xb], src)
            if vm:
                verm[:, xa:xb] |= src > 0
            caixas.append((c, x / K, (x + f.getlength(c)) / K)); x += adv[i]; i += 1
    return faixa, verm, caixas, larg, yf


def alturas(cov, caixas, y0, y1, nucleo=None):
    """altura do corpo da letra (versais e altura-x) e altura total, numa linha. cov em px da textura.
    y0–y1: linhas da linha de texto (total); nucleo=(a, b): linhas onde se mede o corpo (até a linha de base), se diferente"""
    n0, n1 = nucleo if nucleo else (y0, y1)
    def h(c0, c1):
        # extensão vertical da tinta (≥ 0,5) nas colunas internas da letra (a caixa menos 15 % de cada lado, para não pegar o
        # antisserrilhado das vizinhas) + a fração de antisserrilhado da linha logo acima e logo abaixo
        w = c1 - c0; a, b = c0 + 0.15 * w, c1 - 0.15 * w
        cols = [x for x in range(int(np.floor(a)), int(np.ceil(b))) if a <= x + 0.5 <= b] or [int((c0 + c1) / 2)]
        prof = cov[n0:n1 + 1, cols].max(1); idx = np.where(prof >= 0.5)[0]
        if not len(idx):
            return None
        t, bm = idx.min(), idx.max()
        return float(bm - t + 1 + (prof[t - 1] if t > 0 else 0) + (prof[bm + 1] if bm + 1 < len(prof) else 0))
    v = [q for q in (h(a, b) for c, a, b in caixas if c in VERSAIS) if q]; x = [q for q in (h(a, b) for c, a, b in caixas if c in XALT) if q]
    tot = float(cov[y0:y1 + 1].max(1).sum())
    linhas_tinta = np.where(cov[y0:y1 + 1].max(1) >= 0.5)[0]
    return dict(versal=round(float(np.median(v)), 2) if v else None, n_versais=len(v),
                altura_x=round(float(np.median(x)), 2) if x else None, n_x=len(x),
                total_com_diacriticos=round(tot, 2), total_linhas_tinta=[int(y0 + linhas_tinta.min()), int(y0 + linhas_tinta.max())] if len(linhas_tinta) else None)


def reduz(t, H, W):
    return t.reshape(H, K, W, K).mean((1, 3))


def medir_en():
    """mede o EN com a mesma régua: posições das letras do texto EN obtidas com a Saira ajustada (erro de ajuste ~0,14)"""
    e = np.array(Image.open(D / "d2_en_tt_cesa.png").convert("RGB")).astype(float)
    import analise_tt_cesa as A
    out = {}
    for nome, (txt, y0, y1, xl, xr, prm) in zip(("titulo_1", "titulo_2", "corpo_1", "corpo_2", "corpo_3", "corpo_5"), A.LINHAS_EN):
        c = A.cobertura(e, y0 - 3, y1 + 3, xl - 3, xr + 30, prm["cor"]); H, W = c.shape
        f = A.fonte_saira(prm); melhor = None
        larg_en = xr - xl + 1; lo, hi = -3.0, 3.0                       # espaçamento desta linha: o que dá a largura medida
        for _ in range(14):
            tr = (lo + hi) / 2; rr = A.render(txt, f, tr, prm["palavra"], 30, 3, 60, W)
            cs = np.where(rr.max(0) > 0.3)[0]; lo, hi = (tr, hi) if cs.max() - cs.min() + 1 < larg_en else (lo, tr)
        prm = dict(prm, track=lo)
        for b in np.arange(y1 - y0 - 6, y1 - y0 + 3.01, 0.25):
            r = A.render(txt, f, prm["track"], prm["palavra"], b + 3, 3, H, W); er = float(np.abs(r - c).mean())
            if melhor is None or er < melhor[0]:
                melhor = (er, b + 3)
        # caixas das letras: mesma composição de A.render (tinta começa em x 3 do recorte)
        fk = f
        im = Image.new("L", (W * K + 600, H * K), 0); dd = ImageDraw.Draw(im); x = 40 * A.K; xs = []
        for ch in txt:
            dd.text((x, melhor[1] * A.K), ch, font=fk, anchor="ls", fill=255); xs.append(x); x += fk.getlength(ch) + prm["track"] * A.K + (prm["palavra"] * A.K if ch == " " else 0)
        cols = np.where(np.array(im).max(0) > 0)[0]; s = 3 * A.K - cols.min()
        caixas = [(ch, (xx + s) / A.K, (xx + s + fk.getlength(ch)) / A.K) for ch, xx in zip(txt, xs)]
        bl = int(np.floor(melhor[1]))
        out[nome] = alturas(c, caixas, 3, H - 4, nucleo=(3, bl))
    return out


def medir_jp():
    j = np.array(Image.open(D / "d1_jp_tt_cesa.png").convert("RGB")).astype(float)
    lum = j.mean(-1)
    def cov(y0, y1, x0, x1):
        sub = lum[y0:y1 + 1, x0:x1 + 1]; bg = np.median(sub[sub > 200]); return np.clip((bg - sub) / (bg - 104), 0, 1)
    tit_kanji = cov(18, 48, 229, 272); tit_tudo = cov(18, 48, 206, 272)
    corpo = cov(56, 80, 71, 316)                                   # 1ª linha 「ゲームソフトを権利者の許諾なく、」
    return dict(titulo_kanji_注意=round(float(tit_kanji.max(1).sum()), 2), titulo_total_com_dakuten=round(float(tit_tudo.max(1).sum()), 2),
                corpo_linha1_altura_do_quadro=round(float(corpo.max(1).sum()), 2), passo_linhas=24, vao_livre_entre_linhas=8,
                vao_titulo_1a_linha=16, observacao="kanji/kana ocupam o quadro inteiro; não há versal/altura-x — referência de ritmo, não de altura de letra latina")


def medir_pt_atual():
    """a PT anterior (M PLUS Rounded 1c, creditos.py): mesmas posições de creditos.painel()"""
    import creditos as C
    p = np.array(Image.open(HIST / "tt_cesa_PT_anterior_mplus.png").convert("RGB")).astype(float) if (HIST / "tt_cesa_PT_anterior_mplus.png").exists() \
        else np.array(Image.open(OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png").convert("RGB")).astype(float)
    lum = p.mean(-1)
    def cov(y0, y1, x0, x1, alvo):
        sub = lum[y0:y1 + 1, x0:x1 + 1]; bg = np.median(sub[sub > 200]); return np.clip((bg - sub) / (bg - alvo), 0, 1)
    ft = ImageFont.truetype(str(MR / "MPLUSRounded1c-ExtraBold.ttf"), int(round(17.5 * C.K)))
    fb = ImageFont.truetype(str(MR / "MPLUSRounded1c-Medium.ttf"), int(round(13.2 * C.K)))
    w = ft.getlength(C.TITULO) / C.K; x0 = (61 + 418) / 2 - w / 2
    cx = lambda f, t, x0: [(ch, x0 + f.getlength(t[:i]) / C.K, x0 + f.getlength(t[:i + 1]) / C.K) for i, ch in enumerate(t)]
    out = {}
    ct = cov(18, 50, 64, 416, 110); cxs = [(ch, a - 64, b - 64) for ch, a, b in cx(ft, C.TITULO, x0)]
    out["titulo"] = alturas(ct, cxs, 0, ct.shape[0] - 1, nucleo=(0, 39 - 18))
    for i, (trechos, yb) in enumerate(zip(C.CORPO, [73, 97, 121, 145, 169, 193, 217, 241])):
        t = "".join(s for s, _ in trechos); y0 = yb - 14; cc = cov(y0, yb + 6, 64, 416, 104)
        out[f"corpo_{i + 1}"] = alturas(cc, [(ch, a - 64, b - 64) for ch, a, b in cx(fb, t, 71)], 0, cc.shape[0] - 1, nucleo=(0, 14))
    return out


def montar(px_t, px_c):
    """compõe a PT corrigida; devolve (cobertura, fração vermelha, medidas, geometria)"""
    H, W = 272, 512
    tela = np.zeros((H * K, W * K), np.float32); vtela = np.zeros((H * K, W * K), np.float32)
    ft = fonte_saira(px_t, TIT); fc = fonte_saira(px_c, COR)
    def versal(f):
        b = f.getbbox("H", anchor="ls"); return -b[1] / K
    vt, vc = versal(ft), versal(fc)
    base_t = round(((JP_TITULO_Y[0] + JP_TITULO_Y[1] + 1) / 2 + vt / 2) * 4) / 4   # versais centradas na faixa do título JP
    passo = vc + VAO_LINHAS
    base0 = base_t + VAO_TITULO + vc
    bases = [int(round(base0 + i * passo)) for i in range(len(CORPO_TXT))]
    med = {}; largs = []; geo_t = None
    linhas = [("titulo", [(TITULO_TXT, True)], ft, TIT, base_t, CENTRO)] + \
             [(f"corpo_{i + 1}", tr, fc, COR, b, None) for i, (tr, b) in enumerate(zip(CORPO_TXT, bases))]
    for nome, trechos, f, p, b, centro in linhas:
        faixa, verm, cx_, l, yf = compor_linha(trechos, f, p, X_ESQ, b, W, alinhar_centro=centro)
        tela[yf * K:yf * K + faixa.shape[0]] = np.maximum(tela[yf * K:yf * K + faixa.shape[0]], faixa)
        vtela[yf * K:yf * K + faixa.shape[0]] = np.maximum(vtela[yf * K:yf * K + faixa.shape[0]], faixa * verm)
        cf = reduz(faixa, faixa.shape[0] // K, W)
        v = vt if nome == "titulo" else vc; bl = int(np.floor(b)) - yf               # linha de base dentro da faixa
        m = alturas(cf, cx_, 0, cf.shape[0] - 1, nucleo=(bl - int(np.ceil(v)) - 2, bl))
        if m["total_linhas_tinta"]:
            m["total_linhas_tinta"] = [m["total_linhas_tinta"][0] + yf, m["total_linhas_tinta"][1] + yf]
        med[nome] = m
        if nome == "titulo":
            geo_t = (l, cx_)
        else:
            largs.append(l)
    cov = reduz(tela, H, W); verm = reduz(vtela, H, W) / np.maximum(cov, 1e-6)
    lt = geo_t[0]
    geo = dict(corpo_titulo_px=px_t, corpo_texto_px=px_c, base_titulo=base_t, bases_corpo=bases, passo=round(passo, 2),
               versal_fonte_titulo=round(vt, 2), versal_fonte_corpo=round(vc, 2),
               largura_titulo=round(lt, 1), titulo_x=[round(CENTRO - lt / 2, 1), round(CENTRO + lt / 2, 1)],
               maior_linha=round(max(largs), 1), linha_mais_a_direita_x=round(X_ESQ + max(largs), 1))
    return cov, np.clip(verm, 0, 1), med, geo


def resumo(med, chave):
    vs = [m["versal"] for k, m in med.items() if k.startswith(chave) and m["versal"]]
    xs = [m["altura_x"] for k, m in med.items() if k.startswith(chave) and m["altura_x"]]
    return dict(versal=round(float(np.median(vs)), 2) if vs else None, altura_x=round(float(np.median(xs)), 2) if xs else None)


def main():
    import sys; sys.path.insert(0, str(Path(__file__).parent))
    import creditos as C
    HIST.mkdir(parents=True, exist_ok=True)
    atual = OUT / "candidatas/d1/first_dat__logo__tt_cesa.gim.png"
    if atual.exists() and not (HIST / "tt_cesa_PT_anterior_mplus.png").exists():
        shutil.copy2(atual, HIST / "tt_cesa_PT_anterior_mplus.png")
    en = medir_en(); jp = medir_jp(); pa = medir_pt_atual()
    alvo_t, alvo_c = resumo(en, "titulo"), resumo(en, "corpo")
    # corpos APROVADOS pelo Mike (18/11) — fixos: título 22,5 px, texto 16,75 px. Foram escolhidos como os menores (passo ¼ px)
    # em que versais E altura-x ficam ≥ EN; aqui só se CONFERE que continuam ≥ EN (a mudança de texto não refaz a escolha)
    escolha = {"t": PX_TITULO_APROVADO, "c": PX_CORPO_APROVADO}
    cov, verm, med, geo = montar(escolha["t"], escolha["c"])
    for chave, alvo in (("titulo", alvo_t), ("corpo", alvo_c)):
        r = resumo(med, chave); assert r["versal"] >= alvo["versal"] and r["altura_x"] >= alvo["altura_x"], (chave, r, alvo)
    assert geo["linha_mais_a_direita_x"] <= X_DIR + 0.5 and geo["titulo_x"][0] >= X_ESQ - 0.5 and geo["titulo_x"][1] <= X_DIR + 0.5, geo
    # composição: painel do JP com o interior limpo (limpeza da PT anterior) + texto
    jp_im = Image.open(D / "d1_jp_tt_cesa.png").convert("RGBA")
    a = np.array(jp_im).astype(float)
    x0, x1, y0, y1 = 64, 416, 12, 259
    for y in range(y0, y1):
        lin = a[y, x0:x1, :3]; claros = lin[lin.min(-1) > 200]
        a[y, x0:x1, :3] = np.median(claros, 0) if len(claros) else lin.mean(0)
    cor = np.array(CINZA, float)[None, None] * (1 - verm[..., None]) + np.array(VERMELHO, float)[None, None] * verm[..., None]
    a[..., :3] = a[..., :3] * (1 - cov[..., None]) + cor * cov[..., None]
    im = C.na_paleta_jp(Image.fromarray(np.clip(np.round(a), 0, 255).astype(np.uint8), "RGBA"), jp_im)
    for d in ("1", "2"):
        im.save(OUT / f"candidatas/d{d}/first_dat__logo__tt_cesa.gim.png")
    (OUT / "candidatas/_testes_TTCESA").mkdir(exist_ok=True)
    np.save(OUT / "candidatas/_testes_TTCESA/cobertura_tt_cesa_corrigida.npy", cov)
    r = np.array(im).astype(int); j = np.array(jp_im).astype(int)
    fora = (np.abs(r - j).max(-1) > 0); fora[y0:y1, x0:x1] = False
    info = dict(regra="altura = corpo da letra: versais sem acento e altura-x (minúsculas sem haste/descendente/acento); til, cedilha, "
                      "acentos, hastes e descendentes NÃO entram; 'total_com_diacriticos' é só informativo",
                en=en, en_resumo=dict(titulo=alvo_t, corpo=alvo_c), jp=jp,
                pt_atual=pa, pt_atual_resumo=dict(titulo=resumo(pa, "titulo"), corpo=resumo(pa, "corpo")),
                pt_corrigida=med, pt_corrigida_resumo=dict(titulo=resumo(med, "titulo"), corpo=resumo(med, "corpo")),
                geometria=geo, fonte=dict(titulo=dict(arquivo="Saira", **TIT), corpo=dict(arquivo="Saira", **COR)),
                px_alterados_fora_do_interior=int(fora.sum()), cores=int(len(np.unique(r.reshape(-1, 4), axis=0))))
    (OUT / "candidatas/_testes_TTCESA").mkdir(exist_ok=True)
    json.dump(info, open(OUT / "candidatas/_testes_TTCESA/medidas_tt_cesa_corrigida.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(dict(en=info["en_resumo"], pt_atual=info["pt_atual_resumo"], pt_corrigida=info["pt_corrigida_resumo"], geometria=geo,
                          fora=info["px_alterados_fora_do_interior"], cores=info["cores"]), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
