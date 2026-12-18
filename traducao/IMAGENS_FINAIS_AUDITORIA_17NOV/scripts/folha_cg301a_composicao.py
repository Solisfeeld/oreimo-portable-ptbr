#!/usr/bin/env python3
"""CG301A — FOLHA DE ESTUDO (21/11): glifos de partes autênticas × letras-fonte inglesas; pares PT × par original de referência;
testes de composição de "História alternativa" (texto aprovado) e "História Alternativa" (imagem de referência) NA FAIXA REAL
(verde liso, ícone e faixas intactos; só os pixels do texto original voltam ao verde e o texto PT é pintado com as cores da paleta da faixa).
Nada é candidata nem registro: só estudo para avaliação do Mike.
  build/venv/bin/python cg301a_glifos_autenticos.py && build/venv/bin/python cg301a_composicao_teste.py && build/venv/bin/python folha_cg301a_composicao.py
"""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402
import cg301a_metricas as M  # noqa: E402
import folha_cg301a_a as FA  # noqa: E402
import cg301a_composicao_teste as K  # noqa: E402
from folha_cg301a_etapaA import mapa  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
LARG = 2700
REF_IMG = Path("/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/images/1.webp")
FONTES = {  # glifo PT → (letras inglesas de onde saíram as partes, descrição)
    "H": (["h", "t"], "2 hastes do h (x 158–164) + barra com o perfil vertical exato da barra do t"),
    "i": (["i"], "i de “if”, cópia exata"),
    "s": (["S", "o"], "S de “Story” por cirurgia: −6 linhas, −2 colunas (sem redimensionar); o “o” = largura-alvo"),
    "t": (["t"], "t de “Another”, cópia exata (col. de resíduo do o zerada)"),
    "ó": (["o", "i"], "o de “Another” exato + agudo = 5 linhas do pingo do i, 1 px de deslocamento por linha"),
    "r": (["r"], "r de “route”, cópia exata"),
    "a": (["e", "n", "o"], "arco sup. esq. = e · ombro + haste = n · bojo = o · 3 px manuais (variante A)"),
    "l": (["h"], "haste do h; 6 px de antisserrilhado no lugar do ombro = 0,44 (valor da própria haste)"),
    "e": (["e"], "e de “Another”, cópia exata"),
    "n": (["n"], "n de “Another”, cópia exata"),
    "v": (["y"], "braços do y (y 123–136) exatos + vértice desenhado à mão (y 137–138, 13 px)"),
    "A": (["A"], "A de “Another”, cópia exata (só no teste com maiúscula)"),
}
ORIG_POS = {}  # 1ª ocorrência de cada letra no original (núcleo)
for c, x0, x1 in M.ORIG:
    ORIG_POS.setdefault(c, []).append((x0, x1))
# par de referência → letras na textura (núcleos)
PAR_ORIG = {"if": ((329, 333), (336, 346)), "he": ((159, 174), (176, 191)), "St": ((210, 226), (228, 238)), "to": ((228, 238), (240, 255)),
            "or": ((240, 255), (258, 268)), "ro": ((353, 363), (365, 380)), "no": ((112, 127), (130, 144)), "ut": ((383, 397), (400, 410)),
            "te": ((400, 410), (412, 426)), "er": ((176, 191), (194, 204)), "th": ((147, 157), (159, 174)), "ry": ((258, 268), (270, 286)),
            "An": ((89, 109), (112, 127)), "r S": ((194, 204), (210, 226))}


def banner():
    return np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB"))


def faixa_pt(W, pal):
    """texto original → verde (só onde havia texto: w > 0); texto PT pintado com a paleta da faixa; ícone/faixas/fundo intactos"""
    a = banner().copy(); W0 = G.original_w(); y0 = 115
    txt = np.zeros(a.shape[:2], bool); txt[112:144, 86:480] = W0[112:144, 86:480] > 0          # faixa inteira (a cauda do y desce até y 143)
    a[txt] = G.VERDE.astype(np.uint8)
    reg = a[y0:y0 + 26, :W.shape[1]]; m = W[:, :reg.shape[1]] > 0.004
    reg[m] = FG.para_cor(W[:, :reg.shape[1]], pal)[m]
    return a


def recorte(a, x0, x1, y0, y1, esc):
    im = Image.fromarray(a[y0:y1, x0:x1]); return im.resize(((x1 - x0) * esc, (y1 - y0) * esc), Image.NEAREST) if esc > 1 else im


def referencia(alt_px):
    """imagem de referência do Mike, escalada para que a faixa verde (y 112–151 = 40 linhas) tenha alt_px/40 por linha"""
    r = Image.open(REF_IMG).convert("RGB"); a = np.array(r).astype(int)
    col = a[:, 1000]; verde = (col[:, 1] > 150) & (col[:, 0] < 200) & (col[:, 2] < 160); ys = np.where(verde)[0]
    h = ys.max() - ys.min() + 1; esc = alt_px / h
    return r.resize((int(r.size[0] * esc), int(r.size[1] * esc)), Image.LANCZOS), 1 / (r.size[1] and (h / 40))


def medidas_ref():
    a = np.array(Image.open(REF_IMG).convert("RGB")).astype(int); col = a[:, 1000]
    verde = (col[:, 1] > 150) & (col[:, 0] < 200) & (col[:, 2] < 160); ys = np.where(verde)[0]; s = (ys.max() - ys.min() + 1) / 40
    y_txt0, y_txt1 = int(ys.min() + 5 * s), int(ys.min() + 31 * s)
    branco = (a[y_txt0:y_txt1, :, :3].min(-1) > 235); xs = np.where(branco.any(0))[0]
    gaps = np.where(np.diff(xs) > 4 * s)[0]
    blocos = np.split(xs, gaps + 1)
    return s, [(round(b.min() / s, 1), round(b.max() / s, 1)) for b in blocos]


def cmp_glifo(c, gpt, gen, pal, esc):
    itens = [(f"PT {c}", gpt[c])] + [(f"EN {e}", gen[e]) for e in FONTES[c][0]]
    return lado([pilha([rot(t, max(70, m.shape[1] * esc)), FA.com_guias(m, pal, esc)], 0) for t, m in itens], 8)


def linha_medida(nome, m):
    d = M.medir(m, nome); tinta = float(m[2:25].sum())
    return (f"{nome}: núcleo {d['largura_nucleo']} (tinta {d['largura_tinta']}) · y {d['topo']}–{d['base']} · y131 {d['hastes_y131']} · "
            f"col. central {d['espessura_coluna_central']} · miolo {d['contraforma']['area']} px · antisserr. {d['px_intermediarios']} "
            f"({d['razao_intermediarios_nucleo']}/px núcleo) · tinta {tinta:.0f}")


def main():
    gpt = K.glifos(); gen = FG.glifos(); pal = FG.paleta(); W0 = G.original_w(); orig = banner()
    kj = json.load(open(G.DEST / "kerning_teste.json"))
    comp = {"História alternativa": np.load(G.DEST / "composicao_minuscula.npy"), "História Alternativa": np.load(G.DEST / "composicao_maiuscula.npy")}
    s_ref, blocos_ref = medidas_ref()
    tinta_en = float(W0[115:141, 86:430].sum()); larg_en = 426 - 89 + 1
    P = [rot("CG301A — ESTUDO (não é candidata): glifos de PARTES AUTÊNTICAS do inglês · kerning par a par pelo par original · composição na faixa real", LARG, FL.FB, 30),
         rot("Nada foi registrado nem integrado. Faixa, ícone, linhas e fundo = pixels originais; só os pixels do texto inglês voltam ao verde liso (139,213,38); "
             "texto PT pintado só com as 36 cores que já existem na faixa. Texto começa em x 89 (como “Another”).", LARG)]
    # ---------------- 1. faixa real
    P.append(rot("1. NA FAIXA REAL — 1× e 2× (largura inteira 0–480; y 104–156)", LARG, FL.FB, 22))
    faixas = [("EN original “Another Story if route”", orig)] + [(f"PT teste “{t}”", faixa_pt(W, pal)) for t, W in comp.items()]
    for esc in (1, 2):
        P.append(lado([pilha([rot(t, 480 * esc), recorte(a, 0, 480, 104, 157, esc)], 0) for t, a in faixas], 20))
    ref1, _ = referencia(40 * 2)
    P.append(pilha([rot(f"imagem de referência enviada (reduzida à mesma escala 2× pela altura da faixa; é uma ampliação ~{s_ref:.2f}×, por isso borrada)", LARG), ref1], 0))
    P.append(rot("4× sem interpolação (x 40–440)", LARG, FL.FB, 22))
    for t, a in faixas:
        P.append(pilha([rot(t, 1600), recorte(a, 40, 440, 108, 153, 4)], 0))
    ref4, _ = referencia(40 * 4)
    P.append(pilha([rot("referência na mesma escala 4× (alinhada pela altura da faixa)", LARG), ref4], 0))
    # ---------------- 2. métricas globais
    P.append(rot("2. MÉTRICAS GLOBAIS × INGLÊS", LARG, FL.FB, 22))
    P.append(rot(f"EN: x 89–426 = {larg_en} px (2 palavras + 2 espaços de ~42/7,6) · tinta {tinta_en:.0f} · margem direita 53 px · altura-x y 123–138 (16) · maiúsc./ascend. y 117/118–138 · hastes 5 px", LARG))
    for t, d in kj.items():
        W = comp[t]; tinta = float(W.sum())
        P.append(rot(f"PT “{t}”: x {d['x_inicio']}–{d['x_fim']} = {d['largura']} px ({d['largura'] / larg_en:.0%} do EN) · margem direita {479 - d['x_fim']} px · "
                     f"espaço {d['espaco']['par']} núcleo {d['espaco']['vao_nucleo']} → efetivo {d['espaco']['efetivo']} (EN r␣S 7,62) · tinta {tinta:.0f} · "
                     f"tinta por px de comprimento {tinta / d['largura']:.2f} (EN, só letras: {tinta_en / (larg_en - 42 - 8):.2f})", LARG))
    P.append(rot("referência enviada (medida em px da textura): blocos de branco " + " · ".join(f"{a}–{b}" for a, b in blocos_ref)
                 + " (ícone, “História”, “Alternativa”) — escala diferente da original: ícone e letras não batem 1:1 com a textura", LARG))
    # ---------------- 3. palavras a 12×
    P.append(rot("3. 12× — palavras PT × palavras EN (mesma escala, sem interpolação; guias: azul y 118, verde y 123, magenta base)", LARG, FL.FB, 22))
    posm = kj["História alternativa"]["posicoes"]; posM = kj["História Alternativa"]["posicoes"]
    x_hist = (posm[0][1] - 2, posm[7][2] + 3); x_alt = (posm[8][1] - 2, posm[-1][2] + 3); x_Alt = (posM[8][1] - 2, posM[-1][2] + 3)
    for nome, W, (x0, x1) in (("PT História", comp["História alternativa"], x_hist), ("EN Another", W0, (87, 194)),
                              ("PT alternativa", comp["História alternativa"], x_alt), ("PT Alternativa", comp["História Alternativa"], x_Alt),
                              ("EN Story", W0, (207, 289)), ("EN if route", W0, (326, 429))):
        P.append(pilha([rot(nome, LARG), FA.com_guias(W[:, x0:x1] if W.shape[0] == 26 else W[115:141, x0:x1], pal, 12)], 0))
    # ---------------- 4. glifo a glifo
    P.append(rot("4. GLIFO A GLIFO — PT (partes autênticas) × letra(s) inglesa(s) de origem · 4× e 12× · medidas", LARG, FL.FB, 22))
    for c in "HisótralenvA":
        P.append(rot(f"“{c}” ← {FONTES[c][1]}", LARG, FL.FB, 18))
        P.append(rot("   " + linha_medida(f"PT {c}", gpt[c]) + "   |   " + " | ".join(linha_medida(f"EN {e}", gen[e]) for e in FONTES[c][0]), LARG))
        P.append(lado([cmp_glifo(c, gpt, gen, pal, 4), cmp_glifo(c, gpt, gen, pal, 12)], 40))
    # ---------------- 5. a, s, ó a 24× com mapa de valores
    P.append(rot("5. ATENÇÃO MÁXIMA — a, s, ó a 24× ao lado do o/S/e originais + mapa de cobertura (0–9)", LARG, FL.FB, 22))
    for c, refs in (("a", ["o", "e"]), ("s", ["S", "o"]), ("ó", ["o"])):
        P.append(lado([pilha([rot(f"PT {c} 24×", gpt[c].shape[1] * 24), FA.com_guias(gpt[c], pal, 24)], 0)]
                      + [pilha([rot(f"EN {e} 24×", gen[e].shape[1] * 24), FA.com_guias(gen[e], pal, 24)], 0) for e in refs]
                      + [pilha([rot(f"mapa PT {c}", 300), mapa(gpt[c])], 0)], 14))
    # ---------------- 6. pares
    P.append(rot("6. KERNING PAR A PAR — par PT (8×) ao lado do par original de mesma geometria (8×, recortado da textura); vão de núcleo → vão efetivo", LARG, FL.FB, 22))
    linhas = []
    for d in kj["História alternativa"]["pares"] + [p for p in kj["História Alternativa"]["pares"] if p["par"] == "Al"]:
        a, b = d["par"]; Wp = M.par(gpt[a], gpt[b], d["vao_nucleo"]); (xa0, _), (_, xb1) = PAR_ORIG[d["ref"]]
        en = W0[115:141, xa0 - 2:xb1 + 3]
        ext = f" · {d['motivo']}" if d.get("motivo", "").startswith("com 0") else ""
        linhas.append(pilha([rot(f"{d['par']} {d['vao_nucleo']}→{d['efetivo']}  |  {d['ref']} {d['ref_efetivo']}", 330),
                             lado([FG.img(Wp, pal, 8), FG.img(en, pal, 8)], 10)], 0))
        if ext:
            P.append(rot(f"   {d['par']}: decisão manual — {d['motivo']}", LARG))
    for i in range(0, len(linhas), 6):
        P.append(lado(linhas[i:i + 6], 24))
    out = FL.F / "CG301A_estudo_glifos_composicao.png"; pilha(P, 10).save(out); print(out, Image.open(out).size)
    for t, W in comp.items():  # faixas de teste isoladas (só estudo)
        nome = "minuscula" if "alt" in t else "maiuscula"
        Image.fromarray(faixa_pt(W, pal)[:, :480]).save(G.DEST / f"faixa_teste_{nome}.png")
    print("referência:", s_ref, blocos_ref)


if __name__ == "__main__":
    main()
