#!/usr/bin/env python3
"""CG301A — ESTUDOS DE DIAGRAMAÇÃO (21/11): original × opções A, B (e variantes) e C sobre o banner real (faixa refeita em verde liso exato,
ícone ⚠ e demais elementos intactos). Só estudo: nenhuma arte final.
Glifos: originais extraídos do CG301A (A n o t h e r S y i f u); NOVOS a/s (cg301a_glifos.py); PROVISÓRIOS só para medir a largura real
(H, l, v, ó, R, I, F, O — traçados com a mesma pena calibrada; serão refeitos à mão se a opção for escolhida). Vãos: os do original
quando o par existe; 2 px nos demais; espaço entre palavras 7 px entre núcleos (vão aparente igual ao de “Another Story”; com 5 px as minúsculas emendavam); vão entre blocos 42 px (como “Story”→“if”).
  build/venv/bin/python folha_cg301a_diagramacao.py
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import cg30x_fundos_todos as C  # noqa: E402
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
import cg301a_glifos as G  # noqa: E402
import folha_cg301a_glifos as FG  # noqa: E402

rot, pilha, lado = FL.rot, FL.pilha, FL.lado
WX, WY = G.WX, G.WY
ESPACO, VAO_BLOCOS, INICIO = 7, 42, 89      # 7 px entre núcleos = vão APARENTE igual ao do “r S” do original (5 px entre núcleos, mas o “r” e o “S” recuam)


def provisorios(g, W):
    t = G.tracar; cx = (0, 0, 17, 26)
    g["l"] = W[115:141, 158:166].copy()                                                       # haste do h (original), altura 22
    g["I"] = g["l"].copy()
    g["H"] = t([([(3.4, 2.6), (3.4, 25)], WX, WY), ([(13.6, 2.6), (13.6, 25)], WX, WY), ([(3.4, 13.4), (13.6, 13.4)], WX, 4.2)], (0, 0, 18, 26),
               [(0, 18, 0, 2.6), (0, 18, 24.0, 26)])
    g["v"] = t([([(3.2, 8.0), (8.3, 23.5)], WX, WY), ([(13.4, 8.0), (8.3, 23.5)], WX, WY)], cx, [(0, 17, 0, 8.75), (0, 17, 24.0, 26)])
    o = g["o"].copy(); ac = t([([(6.6, 6.4), (10.2, 2.6)], 3.6, 3.0)], (0, 0, o.shape[1], 26), [(0, 17, 7.0, 26)])
    g["ó"] = 1 - (1 - o) * (1 - ac[:, :o.shape[1]])
    g["R"] = t([([(3.4, 2.6), (3.4, 25)], WX, WY), ([(3.4, 4.6), (9.0, 4.6), (12.2, 6.8), (12.2, 9.6), (9.0, 12.0), (3.4, 12.0)], WX, 4.4),
                ([(8.6, 13.2), (13.4, 25)], WX, WY)], (0, 0, 18, 26), [(0, 18, 0, 2.6), (0, 18, 24.0, 26)])
    g["F"] = t([([(3.4, 2.6), (3.4, 25)], WX, WY), ([(3.4, 4.6), (13.0, 4.6)], WX, 4.4), ([(3.4, 13.2), (11.6, 13.2)], WX, 4.2)], (0, 0, 16, 26),
               [(0, 16, 0, 2.6), (0, 16, 24.0, 26)])
    tt = np.linspace(0, 2 * np.pi, 90); p = 2.2
    anel = list(zip(9.2 + 6.6 * np.sign(np.cos(tt)) * np.abs(np.cos(tt)) ** (2 / p), 13.3 + 8.4 * np.sign(np.sin(tt)) * np.abs(np.sin(tt)) ** (2 / p)))
    g["O"] = t([(anel, WX, WY)], (0, 0, 19, 26))
    return g


def nucleo(m):
    xs = np.where((m > 0.5).any(0))[0]; return int(xs.min()), int(xs.max())


def compor_blocos(blocos, g):
    """blocos: [(texto, x_inicio)] → W (altura 26, largura 480) e medidas (x0, x1 de tinta de cada bloco, espaços)"""
    W = np.zeros((26, 520)); med = []
    for texto, x_ini in blocos:
        x = x_ini; fim = None; prev = None; xs_bloco = []
        for c in texto:
            if c == " ":
                prev = None; x = fim + 1 + ESPACO; continue
            m = g[c]; n0, n1 = nucleo(m)
            xn = x if prev is None else fim + 1 + FG.VAOS.get(prev + c, 2)
            x0 = xn - n0; sl = W[:, x0:x0 + m.shape[1]]; W[:, x0:x0 + m.shape[1]] = 1 - (1 - sl) * (1 - m)
            fim = xn + (n1 - n0); prev = c; xs_bloco.append((xn, fim)); x = fim + 1
        tinta = np.where((W[:, :] > 0.15).any(0))[0]
        med.append(dict(texto=texto, x0=xs_bloco[0][0], x1=xs_bloco[-1][1], largura=xs_bloco[-1][1] - xs_bloco[0][0] + 1))
    return W, med


def banner(W, pal):
    a = np.array(Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")).astype(np.uint8).copy()
    a[112:144, 86:480] = G.VERDE.astype(np.uint8)                     # faixa sob o texto: verde liso EXATO (ícone ⚠ em x 55–82 intacto)
    cores = FG.para_cor(W[:, :480], pal); m = W[:, :480] > 0.002
    sub = a[115:141, :480]; sub[m] = cores[m]
    # pixels que saem da faixa (y < 112 ou > 143) não existem aqui: a caixa vai de y 115 a 140
    return Image.fromarray(a)


def regua(med, larg=480, esc=2):
    im = Image.new("RGB", (larg * esc, 30), "white"); d = ImageDraw.Draw(im)
    d.line([(55 * esc, 6), (82 * esc, 6)], fill=(0, 0, 0), width=3)
    for m in med:
        d.line([(m["x0"] * esc, 14), ((m["x1"] + 1) * esc, 14)], fill=(220, 0, 0) if m["x1"] > 479 else (0, 120, 220), width=4)
    d.line([(479 * esc, 0), (479 * esc, 30)], fill=(0, 0, 0), width=2)
    return im


def main():
    g = FG.glifos(); W0 = G.original_w(); g = provisorios(g, W0); pal = FG.paleta()
    orig = Image.open(C.JP2 / "image_event__CG301A.gim.png").convert("RGB")
    larg = lambda t: compor_blocos([(t, INICIO)], g)[1][0]["largura"]
    wA = larg("História alternativa"); wRota = larg("Rota IF"); wrota = larg("rota if"); wOutra = larg("Outra história")
    opcoes = [("ORIGINAL JP/EN", None, [dict(texto="Another Story", x0=89, x1=286, largura=198), dict(texto="if route", x0=329, x1=426, largura=98)])]
    def add(nome, blocos):
        Wb, med = compor_blocos(blocos, g); opcoes.append((nome, banner(Wb, pal), med))
    add("A — “⚠ História alternativa” (peça única, início x 89 como o original)", [("História alternativa", INICIO)])
    xB = INICIO + wA + VAO_BLOCOS
    add(f"B — “História alternativa” + “Rota IF” com o vão ORIGINAL de 42 px (não cabe: termina em x {xB + wRota - 1} > 479)", [("História alternativa", INICIO), ("Rota IF", xB)])
    vao_max = 479 - 10 - (INICIO + wA + wRota - 1)
    add(f"B′ — mesma coisa com o vão reduzido a {vao_max} px p/ caber com 10 px de margem (só para medir: compromete a composição)", [("História alternativa", INICIO), ("Rota IF", INICIO + wA + vao_max)])
    add("C (minha) — “Outra história” + “rota if”: 2 blocos com o vão original de 42 px e o mesmo início; “if” minúsculo como no original", [("Outra história", INICIO), ("rota if", INICIO + wOutra + VAO_BLOCOS)])
    P = [rot("CG301A — ESTUDOS DE DIAGRAMAÇÃO (provisórios; NÃO são arte final): mesma faixa, mesmo ícone, mesma área útil; vãos do original", 2900, FL.FB, 30),
         rot("glifos: originais (A n o t h e r S y i f u) + NOVOS a/s (estudo) + PROVISÓRIOS H, l, v, ó, R, I, F, O (só para medir a largura real; serão refeitos à mão) · espaço entre palavras 7 px (aparente = “r S” do original) · vão entre blocos 42 px (original) · faixa x 0–479, ícone x 55–82", 2900),
         rot(f"larguras de tinta: “História alternativa” {wA} px · “Rota IF” {wRota} · “rota if” {wrota} · “Outra história” {wOutra} · original: “Another Story” 198, “if route” 98, conjunto x 89–426 (338 px), margem direita 53 px", 2900)]
    for nome, im, med in opcoes:
        im = orig if im is None else im
        desc = " · ".join(f"“{m['texto']}”: x {m['x0']}–{m['x1']} ({m['largura']} px)" for m in med)
        if len(med) == 2:
            desc += f" · vão entre blocos {med[1]['x0'] - med[0]['x1'] - 1} px"
        desc += f" · do ícone (x 82) ao texto: {med[0]['x0'] - 83} px · do texto à ponta da faixa (x 479): {479 - med[-1]['x1']} px"
        P += [rot(nome, 2900, FL.FB, 22), rot(desc, 2900)]
        cx = (0, 104, 480, 158)
        P.append(lado([pilha([rot("1×", 480), im.crop(cx)], 0), pilha([rot("2×", 960), im.crop(cx).resize((960, 108), Image.NEAREST)], 0)], 20))
        P.append(pilha([rot("4× (faixa inteira) e régua: preto = ícone, azul = blocos de texto, vermelho = passa da faixa", 1920), im.crop(cx).resize((1920, 216), Image.NEAREST), regua(med, esc=4)], 2))
    out = FL.F / "CG301A_estudo_diagramacao.png"; pilha(P, 12).save(out); print(out, Image.open(out).size)
    print(dict(A=wA, Rota_IF=wRota, rota_if=wrota, Outra_historia=wOutra, fim_B=xB + wRota - 1, vao_max_B=vao_max, fim_C=INICIO + wOutra + VAO_BLOCOS + wrota - 1))


if __name__ == "__main__":
    main()
