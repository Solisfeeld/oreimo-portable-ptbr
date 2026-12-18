#!/usr/bin/env python3
"""Folha e tabela da CANDIDATA CORRIGIDA de bd_thelp01 (Block Kuzushi) — 20/11. Só leitura das candidatas; nada é integrado.
Colunas: JP ORIGINAL | EN ORIGINAL (D2) | PT-BR ATUAL (ISO) | PT-BR CORRIGIDA (candidata). Vizinho mais próximo, sem suavização.
Saídas (folhas/): BLOCO_CORRIGIDA_1_regiao.png (textura 1:1 + região de instruções 2×), BLOCO_CORRIGIDA_2_comandos_8x.png,
BLOCO_CORRIGIDA_3_itens_8x.png, BLOCO_CORRIGIDA_4_glifos_12x.png; tabela AUDITORIA_BLOCO_KUZUSHI_CORRIGIDA.tsv (antes × depois, mesmas
medidas da auditoria: auditoria_bd_thelp01.medir) + validação do ciclo GIM (formato da textura JP, como o construtor).
  build/venv/bin/python folhas_bloco_pt_fonte_en.py
"""
import csv, hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
import auditoria_bd_thelp01 as A  # noqa: E402
import glifos_bd_thelp01 as GL  # noqa: E402
import bloco_pt_fonte_en as B  # noqa: E402
import imagens_pt  # noqa: E402  (ferramentas/ já está no sys.path via auditoria_bd_thelp01)
from oreimo_core.scene_images import encode_to_gim  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402

OUT = A.OUT; T = A.SAI; F = OUT / "folhas"; ROOT = A.ROOT
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
CAND = {"1": OUT / "candidatas/d1/bd_thelp01.gim.png", "2": OUT / "candidatas/d2/bd_thelp01.gim.png"}
V = [("JP ORIGINAL", T / "D1_JP.png"), ("EN ORIGINAL (D2)", T / "D2_EN.png"), ("PT-BR ATUAL (na ISO, Noto Sans)", T / "D1_PT.png"),
     ("PT-BR CORRIGIDA (candidata, fonte do EN)", CAND["1"])]


def img(p, fundo=(0, 0, 0)):
    im = Image.open(p).convert("RGBA"); bg = Image.new("RGBA", im.size, fundo + (255,)); bg.alpha_composite(im); return bg.convert("RGB")


def rot(t, w, fo=FT, h=24):
    im = Image.new("RGB", (w, h), "white"); ImageDraw.Draw(im).text((4, 3), t, fill="black", font=fo); return im


def pilha(ims, gap=6):
    W = max(i.size[0] for i in ims); H = sum(i.size[1] for i in ims) + gap * (len(ims) - 1)
    o = Image.new("RGB", (W, H), "white"); y = 0
    for i in ims:
        o.paste(i, (0, y)); y += i.size[1] + gap
    return o


def lado(ims, gap=14):
    W = sum(i.size[0] for i in ims) + gap * (len(ims) - 1); H = max(i.size[1] for i in ims)
    o = Image.new("RGB", (W, H), "white"); x = 0
    for i in ims:
        o.paste(i, (x, 0)); x += i.size[0] + gap
    return o


def z(im, caixa, s):
    x0, y0, x1, y1 = caixa; return im.crop(caixa).resize(((x1 - x0) * s, (y1 - y0) * s), Image.NEAREST)


def medir_todas():
    res = {}
    for nome, p in (("EN", T / "D2_EN.png"), ("PT_ATUAL", T / "D1_PT.png"), ("PT_CORRIGIDA", CAND["1"])):
        a = np.array(Image.open(p).convert("RGBA")).astype(float); lum = a[..., :3].mean(-1) * a[..., 3] / 255
        cs = A.campos(lum); textos = A.CAMPOS_EN if nome == "EN" else A.CAMPOS_PT
        res[nome] = [dict(texto=t, **A.medir(lum, a[..., :3], *c, pular_simbolo=t.startswith("○"))) for t, c in zip(textos, cs)]
    return res


def alturas(p, textos_campos):
    """altura (tinta > 128) por caractere na candidata, pelo mesmo método da auditoria por glifo"""
    a = np.array(Image.open(p).convert("RGBA")).astype(float); lum = a[..., :3].mean(-1) * a[..., 3] / 255
    por = {}
    for r in textos_campos:
        g, ns, nc = GL.glifos(lum, r["caixa"], r["texto"])
        if g is None:
            continue
        for x in g:
            por.setdefault(x["c"], []).append((x["altura"], x["topo"] - r["base"], x["base"] - r["base"], x["largura"]))
    return por


def main():
    m = medir_todas()
    # ---------- 1. região
    nat = lado([pilha([rot(n, 512), img(p)], 0) for n, p in V])
    reg = lado([pilha([rot(n + " — 2×", 660), z(img(p), (150, 10, 480, 262), 2)], 0) for n, p in V])
    pilha([rot("BLOCK KUZUSHI — image_block/title/bd_thelp01.gim — textura inteira 1:1 e região de instruções 2× (x 150–479, y 10–261), vizinho mais próximo",
               2700, FB, 30), nat, reg], 12).save(F / "BLOCO_CORRIGIDA_1_regiao.png")
    # ---------- 2. comandos 8×
    pilha([rot("BLOCK KUZUSHI — os 3 comandos, 8× (x 150–479, y 12–61), vizinho mais próximo", 2640, FB, 30)] +
          [pilha([rot(n, 2640), z(img(p), (150, 12, 480, 62), 8)], 0) for n, p in V], 8).save(F / "BLOCO_CORRIGIDA_2_comandos_8x.png")
    # ---------- 3. itens 8×
    tiras = []
    for k in range(8):
        b = 85 + 24 * k; caixa = (150, b - 11, 470, b + 5)
        for n, p in V:
            tiras.append(pilha([rot(f"item {k + 1} — {n}", 2560, FT, 22), z(img(p), caixa, 8)], 0))
    pilha([rot("BLOCK KUZUSHI — as 8 descrições, 8× (x 150–469; linha de base + 5 a −11), vizinho mais próximo", 2560, FB, 30)] + tiras, 4).save(F / "BLOCO_CORRIGIDA_3_itens_8x.png")
    # ---------- 4. glifos 12×: EN (exemplar de origem) × PT corrigida (1ª ocorrência na candidata)
    en = img(T / "D2_EN.png"); pt = img(CAND["1"]); info = json.load(open(T / "medidas_bloco_pt_fonte_en.json"))
    ordem = []; onde = {}
    for t, P in info["posicoes"].items():
        base = None
        for (e_, d_), bb in zip(B.COMANDOS, B.BASES_CMD):
            if t in (e_, d_):
                base = bb
        if base is None:
            base = B.BASE_ITEM + B.PASSO_ITEM * B.ITENS.index(t)
        for tk, x0, x1 in P:
            if tk not in onde:
                onde[tk] = (base, x0, x1); ordem.append(tk)
    ORIGEM_NOVO = {"b": "haste do h + corpo do p", "q": "corpo do d + haste do d", "f": "gancho/barra/haste do t", "j": "pingo e haste do i + cauda do g",
                   "x": "linhas do v + espelho", "z": "barras do e + diagonal (tons do v)", "?": "arco do 3 + haste e ponto do !",
                   "á": "a do EN + acento", "ã": "a do EN + til", "ç": "c do EN + cedilha"}
    S = 12; cel = []
    for tk in ordem:
        base, x0, x1 = onde[tk]; caixa_pt = (x0 - 2, base - 10, x1 + 3, base + 4)
        ipt = z(pt, caixa_pt, S)
        if tk in B.ATLAS:
            b0, e0, e1, _ = B.ATLAS[tk]; g = B.extrair(np.array(Image.open(T / "D2_EN.png").convert("RGBA")).astype(int))[tk]
            ex0 = e0 + g.caixa[0]; ex1 = e0 + g.caixa[1]
            ien = z(en, (ex0 - 2, b0 - 10, ex1 + 3, b0 + 4), S); tit = f"'{tk}'  EN (y {b0}, x {e0}–{e1})"
        else:
            ien = Image.new("RGB", ipt.size, (235, 235, 235)); ImageDraw.Draw(ien).text((6, 6), "não existe\nno EN", fill="black", font=FT)
            tit = f"'{tk}'  NOVO: {ORIGEM_NOVO[tk]}"
        w = max(ien.size[0] + ipt.size[0] + 10, 330)
        c = Image.new("RGB", (w, ien.size[1] + 52), "white"); d = ImageDraw.Draw(c)
        d.text((2, 2), tit, fill="black", font=FT); c.paste(ien, (0, 24)); c.paste(ipt, (ien.size[0] + 10, 24))
        d.text((2, ien.size[1] + 28), "EN (origem)  |  PT corrigida (na candidata)", fill=(90, 90, 90), font=FT)
        cel.append(c)
    linhas = []; L = []; wl = 0
    for c in cel:
        if wl + c.size[0] > 2700 and L:
            linhas.append(lado(L, 24)); L = []; wl = 0
        L.append(c); wl += c.size[0] + 24
    linhas.append(lado(L, 24))
    pilha([rot("Glifos 12× (vizinho mais próximo): exemplar do EN (D2) usado × o mesmo caractere na PT-BR corrigida. "
               "Recorte: linha de base +3 a −10.", 2700, FB, 30)] + linhas, 18).save(F / "BLOCO_CORRIGIDA_4_glifos_12x.png")
    # ---------- alturas por caractere na candidata
    alt = alturas(CAND["1"], m["PT_CORRIGIDA"])
    resumo_alt = {c: sorted(set((a, t, b) for a, t, b, _ in v)) for c, v in alt.items()}
    # ---------- ciclo GIM (formato da textura JP)
    res = (ROOT / "build/extraido/disco1_jp/RES.DAT").read_bytes()
    fmt = imagens_pt._formatos(res, {"image_block/bd_thelp01.gim"})
    ciclo = {}
    for d, p in CAND.items():
        b = p.read_bytes(); f = fmt.get("image_block/bd_thelp01.gim")
        gim, aviso = encode_to_gim(b, f)
        with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
            dd = np.array(dec.convert("RGBA")).astype(int)
        a = np.array(Image.open(p).convert("RGBA")).astype(int)
        ciclo[d] = dict(formato=f, px_diferentes=int((dd != a).any(-1).sum()), aviso=bool(aviso), md5_png=hashlib.md5(b).hexdigest(),
                        md5_gim=hashlib.md5(gim).hexdigest(), cores=int(len(np.unique(a.reshape(-1, 4), axis=0))), tamanho=list(a.shape[:2]))
    jp = np.array(Image.open(T / "D1_JP.png").convert("RGBA")).astype(int); c1 = np.array(Image.open(CAND["1"]).convert("RGBA")).astype(int)
    fora = np.ones(jp.shape[:2], bool); fora[12:62, 150:480] = False; fora[66:262, 150:480] = False
    arte = dict(px_fora_do_texto_iguais_ao_JP=int(((c1 == jp).all(-1) & fora).sum()), px_fora_do_texto=int(fora.sum()),
                dif_max_fora=int(np.abs(c1 - jp).max(-1)[fora].max()), alfa_igual_JP=bool((c1[..., 3] == jp[..., 3]).all()))
    # ---------- tabela antes × depois
    with open(OUT / "AUDITORIA_BLOCO_KUZUSHI_CORRIGIDA.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["campo", "EN (D2)", "PT-BR", "x inicial EN | atual | corrigida", "linha de base EN | atual | corrigida", "maiúscula (px) EN | atual | corrigida",
                    "altura-x EN | atual | corrigida", "haste EN | atual | corrigida", "vão letras EN | atual | corrigida", "vão palavras EN | atual | corrigida",
                    "largura EN | atual | corrigida", "branco do núcleo EN | atual | corrigida", "meio-tom EN | atual | corrigida", "sobra até x 479 (corrigida)"])
        for i, (e, p, c) in enumerate(zip(m["EN"], m["PT_ATUAL"], m["PT_CORRIGIDA"])):
            f3 = lambda k: f"{e[k]} | {p[k]} | {c[k]}"
            w.writerow([("comando " if i < 6 else "item ") + str(i // 2 + 1 if i < 6 else i - 5) + (" (esq.)" if i < 6 and i % 2 == 0 else " (dir.)" if i < 6 else ""),
                        e["texto"], c["texto"], f"{e['caixa'][0]} | {p['caixa'][0]} | {c['caixa'][0]}", f3("base"), f3("altura_maiuscula"), f3("altura_x"), f3("haste"),
                        f3("vao_letras"), f3("vao_palavras"), f3("largura"),
                        f"{e['cor_nucleo'][0]} | {p['cor_nucleo'][0]} | {c['cor_nucleo'][0]}", f3("meio_tom"), 479 - c["caixa"][2]])
    json.dump(dict(medidas=m, alturas_por_caractere_corrigida=resumo_alt, ciclo_gim=ciclo, arte=arte), open(T / "medidas_folhas_bloco_corrigida.json", "w"),
              indent=1, ensure_ascii=False, default=int)
    print("ciclo GIM:", json.dumps(ciclo, ensure_ascii=False)); print("arte:", arte)
    for c in sorted(resumo_alt, key=lambda c: (not c.isupper(), c)):
        print(f"  {c!r}: (altura, topo, base) rel. à linha de base = {resumo_alt[c]}")
    for e, p, c in zip(m["EN"], m["PT_ATUAL"], m["PT_CORRIGIDA"]):
        print(f"  {c['texto'][:30]:30s} x {e['caixa'][0]}|{p['caixa'][0]}|{c['caixa'][0]}  base {e['base']}|{p['base']}|{c['base']}  MAI {e['altura_maiuscula']}|{p['altura_maiuscula']}|{c['altura_maiuscula']}"
              f"  x-h {e['altura_x']}|{p['altura_x']}|{c['altura_x']}  vão {e['vao_letras']}|{p['vao_letras']}|{c['vao_letras']}  pal {e['vao_palavras']}|{p['vao_palavras']}|{c['vao_palavras']}"
              f"  cor {e['cor_nucleo'][0]}|{p['cor_nucleo'][0]}|{c['cor_nucleo'][0]}")


if __name__ == "__main__":
    main()
