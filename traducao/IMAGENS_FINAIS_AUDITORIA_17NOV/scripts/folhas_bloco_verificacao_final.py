#!/usr/bin/env python3
"""VERIFICAÇÃO FINAL (20/11) da candidata corrigida de bd_thelp01 (Block Kuzushi). Só leitura das candidatas; nada é integrado.
  5. folhas/BLOCO_CORRIGIDA_5_paleta_icones.png — os pixels FORA das áreas de texto que a redução de paleta alterou: mapa (textura
     inteira, pixels alterados em vermelho — folha de diagnóstico, marcações só aqui) + cada ícone 8× JP | candidata | diferença ×20;
     tabela candidatas/_testes_BLOCO/paleta_px_alterados.tsv (x, y, RGBA JP, RGBA candidata, dif). Análise do orçamento de cores.
  6. folhas/BLOCO_CORRIGIDA_6_glifos_novos_12x.png — os 11 glifos montados (b f j q x z ? á ã ç + I da variante) 12× ao lado das letras
     do EN de origem, e em contexto (palavras da candidata) 8×; verificações automáticas em glifos_novos_verificacao.json.
  7. folhas/BLOCO_CORRIGIDA_7_START_variante.png — comandos: EN | PT corrigida ("Pausar o jogo") | variante ("Interromper o jogo"),
     1:1 e 8×. + ciclo GIM da variante.
  build/venv/bin/python folhas_bloco_verificacao_final.py
"""
import csv, json, sys
from collections import Counter
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import bloco_pt_fonte_en as B  # noqa: E402

OUT = FL.OUT; T = FL.T; F = FL.F; ROOT = FL.ROOT
CAND = OUT / "candidatas/d1/bd_thelp01.gim.png"; VAR = OUT / "candidatas/_variantes_BLOCO/bd_thelp01_START_Interromper_o_jogo.png"
rot, pilha, lado, z, img = FL.rot, FL.pilha, FL.lado, FL.z, FL.img


def rgba(p):
    return np.array(Image.open(p).convert("RGBA")).astype(int)


def fora_texto(shape):
    m = np.ones(shape[:2], bool); m[12:62, 150:480] = False; m[66:262, 150:480] = False; return m


def folha_paleta():
    jp, c = rgba(T / "D1_JP.png"), rgba(CAND); fora = fora_texto(jp.shape)
    dif = np.abs(c - jp).max(-1) * fora; ys, xs = np.where(dif > 0)
    with open(T / "paleta_px_alterados.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(["x", "y", "RGBA JP", "RGBA candidata", "dif máx (níveis)"])
        for y, x in zip(ys, xs):
            w.writerow([x, y, tuple(jp[y, x]), tuple(c[y, x]), dif[y, x]])
    art = Counter(map(tuple, jp[fora])); txt = Counter(map(tuple, c[~fora]))
    orc = dict(cores_da_arte_JP=len(art), cores_do_texto_EN=len(txt), cores_do_texto_ja_na_arte=len(set(txt) & set(art)),
               total_necessario=len(set(art) | set(txt)), limite_P8=256, cores_JP_usadas_so_no_texto_JP=len(set(map(tuple, jp[~fora].reshape(-1, 4))) - set(art)),
               px_alterados=int(len(ys)), dif_max=int(dif.max()), hist_dif={int(k): int(v) for k, v in enumerate(np.bincount(dif[dif > 0])) if v},
               cores_da_arte_fundidas=len(set(art) - set(map(tuple, c[fora]))))
    # mapa (diagnóstico)
    mapa = img(CAND).copy(); d = ImageDraw.Draw(mapa)
    for y, x in zip(ys, xs):
        d.point((int(x), int(y)), fill=(255, 0, 0))
    mapa = mapa.resize((1024, 544), Image.NEAREST)
    # ícones afetados: agrupa por faixas de y
    grupos = []
    for y in sorted(set(ys)):
        if grupos and y - grupos[-1][1] <= 6:
            grupos[-1][1] = y
        else:
            grupos.append([y, y])
    tiras = []
    for y0, y1 in grupos:
        sel = (ys >= y0) & (ys <= y1); x0, x1 = xs[sel].min(), xs[sel].max()
        cx = (max(0, x0 - 6), max(0, y0 - 6), min(512, x1 + 7), min(272, y1 + 7))
        dd = np.clip(np.abs(c - jp).max(-1) * 20, 0, 255).astype(np.uint8); dd[~fora] = 0
        dimg = Image.fromarray(np.dstack([dd, dd, dd])).crop(cx).resize(((cx[2] - cx[0]) * 8, (cx[3] - cx[1]) * 8), Image.NEAREST)
        n = int(sel.sum()); mx = int(dif[y0:y1 + 1].max())
        tiras.append(pilha([rot(f"x {cx[0]}–{cx[2] - 1}, y {cx[1]}–{cx[3] - 1}: {n} px alterados, dif máx {mx}", 1200),
                            lado([pilha([rot("JP ORIGINAL 8×", 380), z(img(T / "D1_JP.png"), cx, 8)], 0),
                                  pilha([rot("PT-BR CORRIGIDA 8×", 380), z(img(CAND), cx, 8)], 0),
                                  pilha([rot("|diferença| × 20 (preto = igual)", 380), dimg], 0)], 20)], 0))
    txt_orc = (f"Orçamento P8: arte do JP {orc['cores_da_arte_JP']} cores + texto EN {orc['cores_do_texto_EN']} cores ({orc['cores_do_texto_ja_na_arte']} já na arte) "
               f"= {orc['total_necessario']} > 256. A paleta do JP só tem {orc['cores_JP_usadas_so_no_texto_JP']} cores exclusivas do texto JP para liberar.")
    pilha([rot("BLOCK KUZUSHI — pixels FORA do texto alterados pela paleta de 256 cores (folha de diagnóstico)", 2100, FL.FB, 30),
           rot(txt_orc, 2100), rot(f"{orc['px_alterados']} px alterados, diferença máxima {orc['dif_max']} níveis (histograma {orc['hist_dif']}); "
                                   "todos dentro da bola/ícones (x 101–123). Mapa: vermelho = pixel alterado.", 2100),
           lado([mapa] + [pilha(tiras[:len(tiras) // 2 + 1], 10)], 20), pilha(tiras[len(tiras) // 2 + 1:], 10)], 12).save(F / "BLOCO_CORRIGIDA_5_paleta_icones.png")
    return orc


def verificar_glifos():
    en = rgba(T / "D2_EN.png"); G = B.extrair(en); tom, _ = B.tons(en, G); N = B.novos(G, tom)
    corpo = {"á": ("a", range(-6, 1)), "ã": ("a", range(-6, 1)), "ç": ("c", range(-6, 1)), "b": ("p", range(-6, 1)), "q": ("d", range(-6, 1))}
    res = {}
    for c, g in N.items():
        m = g.m; L = B.lum_de(g.pix) * m
        # pixels soltos: com tinta e sem vizinho (8-conexo) com tinta
        pad = np.pad(m, 1); viz = sum(np.roll(np.roll(pad, dy, 0), dx, 1) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dy or dx)[1:-1, 1:-1]
        soltos = [(int(k - B.CIMA), int(x)) for k, x in zip(*np.where(m & (viz == 0)))]
        linhas = np.where(m.any(1))[0]; topo, base = int(linhas[0] - B.CIMA), int(linhas[-1] - B.CIMA)
        forte = L > 128; fr = np.where(forte.any(1))[0]
        r = dict(linhas_com_tinta=[topo, base], altura_forte=int(fr[-1] - fr[0] + 1), largura_nucleo=int(g.caixa[1] - g.caixa[0] + 1), pixels_soltos=soltos)
        if c in corpo:
            o, rows = corpo[c]; go = G[o]; w = min(go.pix.shape[1], g.pix.shape[1])
            r["corpo_igual_ao_EN_" + o] = bool(all((g.pix[rr + B.CIMA, :w][g.m[rr + B.CIMA, :w]] == go.pix[rr + B.CIMA, :w][go.m[rr + B.CIMA, :w]]).all()
                                                     and (g.m[rr + B.CIMA, :w] == go.m[rr + B.CIMA, :w]).all() for rr in rows))
            sinal = [k for k in range(m.shape[0]) if k - B.CIMA not in rows and m[k].any()]
            r["sinal_linhas"] = [k - B.CIMA for k in sinal]; r["sinal_px"] = int(m[sinal].sum()) if sinal else 0
        # haste: corridas de tinta forte por linha
        r["corridas_fortes_por_linha"] = {int(k - B.CIMA): [int(v) for v in np.diff(np.flatnonzero(np.diff(np.r_[0, forte[k].astype(int), 0])))[::2]]
                                         for k in range(m.shape[0]) if forte[k].any()}
        res[c] = r
    json.dump(res, open(T / "glifos_novos_verificacao.json", "w"), indent=1, ensure_ascii=False)
    # folha 12×: glifo novo + letras de origem, sobre preto
    ORIG = {"b": "hp", "q": "d", "f": "t", "j": "ig", "x": "v", "z": "ev", "?": "3!", "á": "a", "ã": "a", "ç": "c", "I": "L"}
    def g_img(g, s=12):
        p = g.pix.copy(); p[~g.m] = B.FUNDO
        im = Image.fromarray(p.astype(np.uint8), "RGBA"); bg = Image.new("RGBA", im.size, (0, 0, 0, 255)); bg.alpha_composite(im)
        return bg.convert("RGB").resize((im.size[0] * s, im.size[1] * s), Image.NEAREST)
    cel = []
    for c in "áãçbfjqxz?I":
        ims = [pilha([rot(f"NOVO '{c}'", max(110, N[c].pix.shape[1] * 12)), g_img(N[c])], 0)]
        for o in ORIG[c]:
            ims.append(pilha([rot(f"EN '{o}'", max(80, G[o].pix.shape[1] * 12)), g_img(G[o])], 0))
        r = res[c]; nota = f"linhas {r['linhas_com_tinta'][0]}…{r['linhas_com_tinta'][1]}, soltos: {len(r['pixels_soltos'])}"
        if any(k.startswith("corpo_igual") for k in r):
            k = next(k for k in r if k.startswith("corpo_igual")); nota += f", corpo = EN: {'SIM' if r[k] else 'NÃO'}"
        cel.append(pilha([lado(ims, 10), rot(nota, 420, h=22)], 0))
    linhas = [lado(cel[i:i + 4], 40) for i in range(0, len(cel), 4)]
    # contexto 8× (palavras da candidata e da variante)
    info = json.load(open(T / "medidas_bloco_pt_fonte_en.json")); ctx = []
    PAL = [("Botão ○", 41, 160, 214), ("Lançar a bola", 41, 259, 346), ("Pausar o jogo", 57, 259, 348), ("A raquete fica mais rápida!?", 157, 159, 348),
           ("A raquete fica mais comprida!", 133, 159, 358), ("Ganha uma raquete extra!", 85, 159, 331), ("… a bola de cair 3 vezes!", 253, 340, 450)]
    for t, b, x0, x1 in PAL:
        ctx.append(pilha([rot(f"contexto 8× — \"{t}\" (candidata)", (x1 - x0) * 8), z(img(CAND), (x0, b - 11, x1, b + 5), 8)], 0))
    ctx.append(pilha([rot("contexto 8× — \"Interromper o jogo\" (variante)", 125 * 8), z(img(VAR), (259, 46, 384, 62), 8)], 0))
    pilha([rot("Glifos montados 12× (pixels do EN; fundo preto): cada novo ao lado das letras do EN de onde saiu; recorte linha de base −10…+3",
               2700, FL.FB, 30)] + linhas + [rot("Em contexto, 8×", 2700, FL.FB, 30)] + ctx, 16).save(F / "BLOCO_CORRIGIDA_6_glifos_novos_12x.png")
    return res


def folha_start():
    V = [("EN ORIGINAL (D2) — \"Quit Game\"", T / "D2_EN.png"), ("PT-BR CORRIGIDA (candidata) — \"Pausar o jogo\"", CAND),
         ("PT-BR VARIANTE EXPERIMENTAL — \"Interromper o jogo\"", VAR)]
    nat = lado([pilha([rot(n, 512), img(p)], 0) for n, p in V])
    cmd = [pilha([rot(n + " — comandos 8× (x 150–479, y 12–61)", 2640), z(img(p), (150, 12, 480, 62), 8)], 0) for n, p in V]
    pilha([rot("BLOCK KUZUSHI — comando START: EN × PT corrigida × variante (só a 3ª linha da coluna direita muda)", 2640, FL.FB, 30), nat] + cmd, 10) \
        .save(F / "BLOCO_CORRIGIDA_7_START_variante.png")
    # ciclo GIM da variante + diferença em relação à candidata
    from oreimo_core.scene_images import encode_to_gim
    from oreimo_core.vendor_gim.gim import gim2png
    fmt = FL.imagens_pt._formatos((ROOT / "build/extraido/disco1_jp/RES.DAT").read_bytes(), {"image_block/bd_thelp01.gim"})["image_block/bd_thelp01.gim"]
    gim, aviso = encode_to_gim(VAR.read_bytes(), fmt)
    with gim2png(gim, SimpleNamespace(verbose=False)) as dec:
        dd = np.array(dec.convert("RGBA")).astype(int)
    v, c = rgba(VAR), rgba(CAND); mud = (v != c).any(-1); ys, xs = np.where(mud)
    jp = rgba(T / "D1_JP.png"); fora = fora_texto(jp.shape)
    return dict(formato=fmt, ciclo_px_diferentes=int((dd != v).any(-1).sum()), aviso=bool(aviso), cores=len(np.unique(v.reshape(-1, 4), axis=0)),
                px_diferentes_da_candidata=int(mud.sum()), caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                arte_igual_a_candidata=bool((v[fora] == c[fora]).all()))


def main():
    orc = folha_paleta(); res = verificar_glifos(); st = folha_start()
    print("paleta:", json.dumps(orc, ensure_ascii=False)); print("variante START:", json.dumps(st, ensure_ascii=False))
    for c, r in res.items():
        print(f"  {c!r}: {json.dumps({k: v for k, v in r.items() if k != 'corridas_fortes_por_linha'}, ensure_ascii=False)}")
        print(f"        corridas fortes por linha: {r['corridas_fortes_por_linha']}")


if __name__ == "__main__":
    main()
